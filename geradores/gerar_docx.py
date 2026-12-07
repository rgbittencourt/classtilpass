"""Aplica mudanças aprovadas a uma cópia do DOCX original."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from docx import Document
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

from geradores.comum import ErroGeracao, conferir_antes, item_auditoria, preparar, relatorio


def _mapear_paragrafos(documento):
    mapa = {}
    for indice, filho in enumerate(documento.element.body.iterchildren(), 1):
        if filho.tag.endswith("}p"):
            mapa[f"p:{indice}"] = Paragraph(filho, documento)
    return mapa


def _substituir_texto(paragrafo, texto):
    if paragrafo.runs:
        paragrafo.runs[0].text = texto
        for trecho in paragrafo.runs[1:]:
            trecho.text = ""
    else:
        paragrafo.add_run(texto)


def _adicionar_depois(paragrafo, texto):
    novo_xml = OxmlElement("w:p")
    paragrafo._p.addnext(novo_xml)
    novo = Paragraph(novo_xml, paragrafo._parent)
    if paragrafo.style:
        novo.style = paragrafo.style
    novo.add_run(texto)
    return novo


def gerar_docx(original, material, destino):
    blocos, mudancas = preparar(material, "docx")
    documento = Document(original)
    elementos = _mapear_paragrafos(documento)
    aplicadas = []
    for mudanca in mudancas:
        bloco = blocos[mudanca["bloco_id"]]
        localizador = bloco.get("origem", {}).get("elemento_id")
        alvo = elementos.get(localizador)
        if alvo is None:
            raise ErroGeracao(f"Elemento DOCX não encontrado para o bloco {bloco['id']}: {localizador}")
        if mudanca["operacao"] in ("remover", "reescrever"):
            conferir_antes(mudanca, alvo.text)
        if mudanca["operacao"] == "reescrever":
            _substituir_texto(alvo, mudanca["depois"])
        elif mudanca["operacao"] == "adicionar":
            _adicionar_depois(alvo, mudanca["depois"])
        elif mudanca["operacao"] == "remover":
            alvo._element.getparent().remove(alvo._element)
            elementos.pop(localizador, None)
        aplicadas.append(item_auditoria(mudanca))
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    documento.save(destino)
    return relatorio(material, "docx", destino, aplicadas)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original")
    parser.add_argument("material_json")
    parser.add_argument("saida")
    parser.add_argument("--relatorio")
    args = parser.parse_args(argv)
    material = json.loads(Path(args.material_json).read_text(encoding="utf-8"))
    try:
        resultado = gerar_docx(args.original, material, args.saida)
    except ErroGeracao as erro:
        print("erro:", erro, file=sys.stderr)
        return 1
    texto = json.dumps(resultado, ensure_ascii=False, indent=2) + "\n"
    Path(args.relatorio).write_text(texto, encoding="utf-8") if args.relatorio else print(texto, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
