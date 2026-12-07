"""Testes do gerador PDF com documento sintético."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pdfplumber
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from geradores.comum import ErroGeracao
from geradores.gerar_pdf import gerar_pdf
from modelo.leitor_pdf import ler_pdf


def cenario():
    pasta = tempfile.TemporaryDirectory()
    original = Path(pasta.name) / "original.pdf"
    saida = Path(pasta.name) / "adaptado.pdf"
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


def texto(caminho):
    with pdfplumber.open(caminho) as pdf:
        return "\n".join((pagina.extract_text() or "") for pagina in pdf.pages)


def test_reescreve_e_preserva_texto_nao_selecionado():
    pasta, original, saida, material = cenario()
    try:
        relatorio = gerar_pdf(original, material, saida)
        extraido = texto(saida)
        assert "Passo 1. Leia." in extraido
        assert "Este trecho deve permanecer igual." in extraido
        assert relatorio["total_aplicadas"] == 1 and relatorio["avisos_de_renderizacao"]
    finally:
        pasta.cleanup()


def test_original_permanece_inalterado():
    pasta, original, saida, material = cenario()
    try:
        antes = original.read_bytes()
        gerar_pdf(original, material, saida)
        assert original.read_bytes() == antes
    finally:
        pasta.cleanup()


def test_recusa_original_alterado_depois_da_revisao():
    pasta, original, saida, material = cenario()
    try:
        c = canvas.Canvas(str(original), pagesize=A4)
        c.drawString(50, 760, "O conteúdo original mudou.")
        c.save()
        try: gerar_pdf(original, material, saida); assert False
        except ErroGeracao: pass
        assert not saida.exists()
    finally:
        pasta.cleanup()


if __name__ == "__main__":
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
