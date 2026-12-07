"""Aplica mudanças aprovadas a uma cópia de PDF com texto selecionável."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pdfplumber
import pymupdf

from geradores.comum import ErroGeracao, conferir_antes, item_auditoria, preparar, relatorio

MARGEM = 2
FONTE_MAX = 11
FONTE_MIN = 6


def _fonte_que_cabe(caixa, texto, negrito=False):
    retangulo = pymupdf.Rect(*caixa)
    fonte = "hebo" if negrito else "helv"
    for tamanho in range(FONTE_MAX, FONTE_MIN - 1, -1):
        teste = pymupdf.open()
        pagina = teste.new_page(width=max(retangulo.x1 + 10, 100), height=max(retangulo.y1 + 10, 100))
        restante = pagina.insert_textbox(retangulo, texto, fontsize=tamanho, fontname=fonte,
                                         lineheight=1.2, color=(0, 0, 0))
        teste.close()
        if restante >= 0:
            return fonte, tamanho
    raise ErroGeracao("O texto adaptado não cabe com segurança na área disponível do PDF.")


def _caixa_adicao(bloco, unidade, texto):
    x0, _, x1, fundo = bloco["origem"]["caixa"]
    proximos = [b["origem"]["caixa"][1] for b in unidade["blocos"]
               if b.get("origem", {}).get("caixa") and b["origem"]["caixa"][1] >= fundo]
    limite = min(proximos) if proximos else None
    if limite is None or limite - fundo < 18:
        raise ErroGeracao("Não há espaço livre suficiente para inserir o novo texto no PDF.")
    caixa = [x0, fundo + MARGEM, x1, limite - MARGEM]
    _fonte_que_cabe(caixa, texto)
    return caixa


def gerar_pdf(original, material, destino):
    blocos, mudancas = preparar(material, "pdf")
    unidades = {b["id"]: u for u in material["unidades"] for b in u["blocos"]}
    por_pagina = {}
    for mudanca in mudancas:
        unidade = unidades[mudanca["bloco_id"]]
        por_pagina.setdefault(unidade["numero"], []).append(mudanca)

    documento = pymupdf.open(original)
    aplicadas, avisos = [], []
    try:
        with pdfplumber.open(original) as leitura:
            if len(leitura.pages) != len(documento):
                raise ErroGeracao("A contagem de páginas do PDF mudou desde a leitura.")
            for numero, alteracoes in por_pagina.items():
                if numero < 1 or numero > len(documento):
                    raise ErroGeracao(f"Página inexistente no PDF original: {numero}")
                pagina = documento[numero - 1]
                preparados = []
                for mudanca in alteracoes:
                    bloco = blocos[mudanca["bloco_id"]]
                    caixa = bloco.get("origem", {}).get("caixa")
                    if not caixa:
                        raise ErroGeracao(f"O bloco {bloco['id']} não tem coordenadas no PDF.")
                    if mudanca["operacao"] in ("reescrever", "remover"):
                        atual = leitura.pages[numero - 1].crop(tuple(caixa)).extract_text() or ""
                        conferir_antes(mudanca, atual)
                    if mudanca["operacao"] == "reescrever":
                        fonte, tamanho = _fonte_que_cabe(caixa, mudanca["depois"],
                                                        bloco["tipo"] in ("titulo", "questao"))
                        pagina.add_redact_annot(pymupdf.Rect(*caixa), fill=(1, 1, 1))
                        preparados.append((mudanca, caixa, fonte, tamanho))
                    elif mudanca["operacao"] == "remover":
                        pagina.add_redact_annot(pymupdf.Rect(*caixa), fill=(1, 1, 1))
                        preparados.append((mudanca, None, None, None))
                    elif mudanca["operacao"] == "adicionar":
                        nova_caixa = _caixa_adicao(bloco, unidades[bloco["id"]], mudanca["depois"])
                        fonte, tamanho = _fonte_que_cabe(nova_caixa, mudanca["depois"])
                        preparados.append((mudanca, nova_caixa, fonte, tamanho))

                if any(item[0]["operacao"] in ("reescrever", "remover") for item in preparados):
                    pagina.apply_redactions(images=0, graphics=0)
                for mudanca, caixa, fonte, tamanho in preparados:
                    if mudanca["operacao"] != "remover":
                        restante = pagina.insert_textbox(pymupdf.Rect(*caixa), mudanca["depois"],
                                                         fontsize=tamanho, fontname=fonte,
                                                         lineheight=1.2, color=(0, 0, 0))
                        if restante < 0:
                            raise ErroGeracao("O texto não coube na área do PDF durante a exportação.")
                    if mudanca["operacao"] == "reescrever":
                        avisos.append(f"{mudanca['id']}: texto substituído; confira fundo, fonte e paginação.")
                    elif mudanca["operacao"] == "adicionar":
                        avisos.append(f"{mudanca['id']}: texto inserido em espaço livre detectado; confira a página.")
                    else:
                        avisos.append(f"{mudanca['id']}: área removida; confira o fundo da página.")
                    aplicadas.append(item_auditoria(mudanca))

        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)
        documento.save(destino, garbage=4, deflate=True)
    finally:
        documento.close()
    resultado = relatorio(material, "pdf", destino, aplicadas)
    resultado["avisos_de_renderizacao"] = avisos
    return resultado


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original")
    parser.add_argument("material_json")
    parser.add_argument("saida")
    parser.add_argument("--relatorio")
    args = parser.parse_args(argv)
    material = json.loads(Path(args.material_json).read_text(encoding="utf-8"))
    try:
        resultado = gerar_pdf(args.original, material, args.saida)
    except ErroGeracao as erro:
        print("erro:", erro, file=sys.stderr)
        return 1
    texto = json.dumps(resultado, ensure_ascii=False, indent=2) + "\n"
    Path(args.relatorio).write_text(texto, encoding="utf-8") if args.relatorio else print(texto, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
