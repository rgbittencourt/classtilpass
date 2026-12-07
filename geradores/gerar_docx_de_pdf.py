"""Reconstrói um PDF lido pelo ClassTilpass como DOCX textual e editável."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from docx import Document
from docx.enum.text import WD_BREAK
from docx.shared import Pt

from geradores.comum import ErroGeracao, conferir_antes, item_auditoria, preparar, relatorio
from modelo.leitor_pdf import ler_pdf


def _adicionar_bloco(documento, bloco, texto, pagina):
    tipo = bloco["tipo"]
    if tipo == "titulo":
        documento.add_heading(texto, level=1)
    elif tipo == "questao":
        paragrafo = documento.add_paragraph()
        paragrafo.add_run(texto).bold = True
    elif tipo in ("subitem", "opcao", "alternativa", "lista"):
        documento.add_paragraph(texto, style="List Bullet")
    elif tipo == "tabela":
        linhas = [[celula.strip() for celula in linha.split("|")] for linha in texto.splitlines() if linha.strip()]
        if linhas:
            colunas = max(len(linha) for linha in linhas)
            tabela = documento.add_table(rows=len(linhas), cols=colunas)
            tabela.style = "Table Grid"
            for i, linha in enumerate(linhas):
                for j, celula in enumerate(linha):
                    tabela.cell(i, j).text = celula
    elif tipo == "figura":
        paragrafo = documento.add_paragraph()
        trecho = paragrafo.add_run(f"[Figura da página {pagina} não incorporada automaticamente; consulte o PDF original.]")
        trecho.italic = True
    elif tipo == "linha_resposta":
        documento.add_paragraph("_" * 70)
    else:
        documento.add_paragraph(texto)


def gerar_docx_de_pdf(original, material, destino):
    blocos, mudancas = preparar(material, "pdf")
    relido = ler_pdf(original, material["tipo"], material["nivel_ensino"],
                     material["objetivo_aprendizagem"], material.get("disciplina"),
                     material.get("ano_ou_periodo"))
    atuais = {b["id"]: b for u in relido["unidades"] for b in u["blocos"]}
    por_bloco = {}
    aplicadas = []
    for mudanca in mudancas:
        por_bloco.setdefault(mudanca["bloco_id"], []).append(mudanca)
        if mudanca["operacao"] in ("reescrever", "remover"):
            atual = atuais.get(mudanca["bloco_id"])
            if atual is None:
                raise ErroGeracao(f"O bloco {mudanca['bloco_id']} não existe mais no PDF original.")
            conferir_antes(mudanca, atual.get("texto", ""))

    documento = Document()
    estilos = documento.styles
    estilos["Normal"].font.name = "Arial"
    estilos["Normal"].font.size = Pt(11)
    documento.add_heading("Versão editável reconstruída pelo ClassTilpass", level=0)
    documento.add_paragraph(
        "Este DOCX foi reconstruído a partir do texto selecionável do PDF. Confira figuras, fórmulas, "
        "tabelas, paginação e elementos visuais comparando com o original."
    )
    documento.add_paragraph(f"Arquivo de origem: {material['origem'].get('nome_arquivo', Path(original).name)}")

    for indice, unidade in enumerate(material["unidades"]):
        if indice:
            documento.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        documento.add_heading(f"Página {unidade['numero']}", level=2)
        for bloco in unidade["blocos"]:
            texto = bloco.get("texto", "")
            remover = False
            adicoes = []
            for mudanca in por_bloco.get(bloco["id"], []):
                if mudanca["operacao"] == "reescrever":
                    texto = mudanca["depois"]
                elif mudanca["operacao"] == "remover":
                    remover = True
                elif mudanca["operacao"] == "adicionar":
                    adicoes.append(mudanca["depois"])
                aplicadas.append(item_auditoria(mudanca))
            if not remover:
                _adicionar_bloco(documento, bloco, texto, unidade["numero"])
            for adicao in adicoes:
                documento.add_paragraph(adicao)

    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    documento.save(destino)
    resultado = relatorio(material, "docx", destino, aplicadas)
    resultado["formato_origem"] = "pdf"
    resultado["modo"] = "reconstrucao_editavel"
    resultado["avisos_de_reconstrucao"] = [
        "O layout do PDF não é preservado integralmente.",
        "Figuras não são incorporadas automaticamente.",
        "Confira fórmulas, tabelas, ordem de leitura e paginação com o PDF original.",
    ]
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
        resultado = gerar_docx_de_pdf(args.original, material, args.saida)
    except ErroGeracao as erro:
        print("erro:", erro, file=sys.stderr)
        return 1
    texto = json.dumps(resultado, ensure_ascii=False, indent=2) + "\n"
    Path(args.relatorio).write_text(texto, encoding="utf-8") if args.relatorio else print(texto, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
