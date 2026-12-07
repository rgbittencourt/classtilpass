"""Lê DOCX preservando referências aos elementos originais.

Uso: python modelo/leitor_docx.py arquivo.docx --tipo exercicios --nivel medio --objetivo "..."
"""
import argparse
import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

RE_QUESTAO = re.compile(r"^Quest[ãa]o\s+(\d+)(?:\s*\(([\d.,]+)\))?", re.IGNORECASE)
RE_LINHA = re.compile(r"^_{8,}$")


def _elementos(documento):
    for filho in documento.element.body.iterchildren():
        if filho.tag.endswith("}p"):
            yield "p", Paragraph(filho, documento)
        elif filho.tag.endswith("}tbl"):
            yield "t", Table(filho, documento)


def _tipo_paragrafo(paragrafo):
    texto = paragrafo.text.strip()
    estilo = (paragrafo.style.name or "").lower() if paragrafo.style else ""
    if RE_LINHA.match(texto):
        return "linha_resposta", False
    if estilo.startswith(("heading", "título", "titulo")):
        return "titulo", True
    if estilo.startswith(("list", "lista")) or (paragrafo._p.pPr is not None and paragrafo._p.pPr.numPr is not None):
        return "lista", True
    if RE_QUESTAO.match(texto):
        return "questao", True
    return "paragrafo", True


def ler_docx(caminho, tipo, nivel_ensino, objetivo, disciplina=None, ano_ou_periodo=None):
    documento = Document(caminho)
    blocos, contador = [], 0

    def adicionar(tipo_bloco, texto, editavel, elemento_id, **extras):
        nonlocal contador
        contador += 1
        bloco = {"id": f"b{contador}", "tipo": tipo_bloco, "ordem": len(blocos) + 1,
                 "leitura": "texto_nativo", "editavel": editavel,
                 "origem": {"elemento_id": elemento_id}}
        if texto:
            bloco["texto"] = texto
        bloco.update(extras)
        blocos.append(bloco)

    for indice, (classe, elemento) in enumerate(_elementos(documento), 1):
        if classe == "p":
            texto = elemento.text.strip()
            desenhos = elemento._p.xpath(".//w:drawing")
            if texto:
                tipo_bloco, editavel = _tipo_paragrafo(elemento)
                extras = {}
                if tipo_bloco == "questao":
                    encontrado = RE_QUESTAO.match(texto)
                    extras["numero"] = encontrado.group(1)
                    if encontrado.group(2):
                        extras["pontos"] = float(encontrado.group(2).replace(",", "."))
                adicionar(tipo_bloco, texto, editavel, f"p:{indice}", **extras)
            for numero, _ in enumerate(desenhos, 1):
                adicionar("figura", "", False, f"p:{indice}:figura:{numero}")
        else:
            linhas = [" | ".join(celula.text.replace("\n", " / ") for celula in linha.cells)
                      for linha in elemento.rows]
            adicionar("tabela", "\n".join(linhas), False, f"t:{indice}")

    for secao_indice, secao in enumerate(documento.sections, 1):
        texto = "\n".join(p.text.strip() for p in secao.footer.paragraphs if p.text.strip())
        if texto:
            adicionar("rodape", texto, False, f"rodape:{secao_indice}")

    material = {"versao_modelo": "0.2", "id": Path(caminho).stem,
                "origem": {"tipo": "docx", "nome_arquivo": Path(caminho).name},
                "tipo": tipo, "nivel_ensino": nivel_ensino, "objetivo_aprendizagem": objetivo,
                "unidades": [{"id": "u1", "tipo": "documento", "numero": 1, "blocos": blocos}]}
    if disciplina:
        material["disciplina"] = disciplina
    if ano_ou_periodo:
        material["ano_ou_periodo"] = ano_ou_periodo
    return material


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("docx")
    parser.add_argument("--tipo", required=True, choices=["aula", "atividade", "exercicios", "prova"])
    parser.add_argument("--nivel", required=True, choices=["fundamental", "medio", "superior", "pos_graduacao", "outro"])
    parser.add_argument("--objetivo", required=True)
    parser.add_argument("--disciplina")
    parser.add_argument("--ano")
    parser.add_argument("--saida")
    args = parser.parse_args(argv)
    material = ler_docx(args.docx, args.tipo, args.nivel, args.objetivo, args.disciplina, args.ano)
    texto = json.dumps(material, ensure_ascii=False, indent=2) + "\n"
    Path(args.saida).write_text(texto, encoding="utf-8") if args.saida else sys.stdout.write(texto)
    from validar import erros
    achados = erros(material)
    for erro in achados:
        print("erro:", erro, file=sys.stderr)
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
