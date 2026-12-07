"""Testes da reconstrução editável PDF para DOCX."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from geradores.gerar_docx_de_pdf import gerar_docx_de_pdf
from modelo.leitor_pdf import ler_pdf


def cenario():
    pasta = tempfile.TemporaryDirectory()
    original = Path(pasta.name) / "original.pdf"
    saida = Path(pasta.name) / "adaptado.docx"
    c = canvas.Canvas(str(original), pagesize=A4)
    c.setFont("Helvetica", 12)
    c.drawString(50, 760, "Leia o enunciado. Depois resolva a atividade.")
    c.drawString(50, 700, "Este trecho deve permanecer igual.")
    c.save()
    material = ler_pdf(original, "atividade", "medio", "Compreender a sequência")
    alvo = next(b for b in material["unidades"][0]["blocos"] if b.get("texto", "").startswith("Leia"))
    material["mudancas"] = [{
        "id": "m1", "bloco_id": alvo["id"], "operacao": "reescrever", "antes": alvo["texto"],
        "depois": "Passo 1. Leia. Passo 2. Resolva.", "regra_id": "R-003", "versao_regras": "0.1",
        "decisao": "aceita", "validado_por": "Prof. Teste", "data": "2026-12-07",
    }]
    return pasta, original, saida, material


def test_reconstroi_docx_editavel_com_adaptacao():
    pasta, original, saida, material = cenario()
    try:
        relatorio = gerar_docx_de_pdf(original, material, saida)
        texto = "\n".join(p.text for p in Document(saida).paragraphs)
        assert "Passo 1. Leia." in texto
        assert "Este trecho deve permanecer igual." in texto
        assert "Leia o enunciado. Depois resolva" not in texto
        assert relatorio["formato_origem"] == "pdf" and relatorio["modo"] == "reconstrucao_editavel"
        assert relatorio["avisos_de_reconstrucao"]
    finally:
        pasta.cleanup()


def test_original_pdf_permanece_inalterado():
    pasta, original, saida, material = cenario()
    try:
        antes = original.read_bytes()
        gerar_docx_de_pdf(original, material, saida)
        assert original.read_bytes() == antes
    finally:
        pasta.cleanup()


if __name__ == "__main__":
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
