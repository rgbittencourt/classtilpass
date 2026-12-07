"""Testes sintéticos do leitor DOCX."""
import tempfile
from pathlib import Path

from docx import Document

from leitor_docx import ler_docx
from validar import erros


def material_sintetico():
    pasta = tempfile.TemporaryDirectory()
    caminho = Path(pasta.name) / "exercicios.docx"
    doc = Document()
    doc.add_heading("Exercícios de frações", level=1)
    doc.add_paragraph("Leia e responda.")
    doc.add_paragraph("Questão 1 (2,0)")
    doc.add_paragraph("Calcule 1/2 + 1/4.")
    doc.add_paragraph("Primeiro passo", style="List Number")
    tabela = doc.add_table(rows=2, cols=2)
    tabela.cell(0, 0).text, tabela.cell(0, 1).text = "Fração", "Valor"
    tabela.cell(1, 0).text, tabela.cell(1, 1).text = "1/2", "0,5"
    doc.sections[0].footer.paragraphs[0].text = "Material docente"
    doc.save(caminho)
    return pasta, ler_docx(caminho, "exercicios", "fundamental", "Somar frações")


def test_docx_valido():
    pasta, material = material_sintetico()
    try: assert erros(material) == []
    finally: pasta.cleanup()


def test_preserva_ordem_e_tipos():
    pasta, material = material_sintetico()
    try:
        tipos = [b["tipo"] for b in material["unidades"][0]["blocos"]]
        assert tipos[:5] == ["titulo", "paragrafo", "questao", "paragrafo", "lista"]
    finally: pasta.cleanup()


def test_questao_preserva_numero_e_pontos():
    pasta, material = material_sintetico()
    try:
        questao = next(b for b in material["unidades"][0]["blocos"] if b["tipo"] == "questao")
        assert questao["numero"] == "1" and questao["pontos"] == 2.0
    finally: pasta.cleanup()


def test_tabela_e_rodape_protegidos():
    pasta, material = material_sintetico()
    try:
        protegidos = [b for b in material["unidades"][0]["blocos"] if b["tipo"] in ("tabela", "rodape")]
        assert len(protegidos) == 2 and all(not b["editavel"] for b in protegidos)
    finally: pasta.cleanup()


def test_elementos_tem_localizador():
    pasta, material = material_sintetico()
    try: assert all(b["origem"]["elemento_id"] for b in material["unidades"][0]["blocos"])
    finally: pasta.cleanup()


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
