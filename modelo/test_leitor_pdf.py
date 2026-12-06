"""Testes do leitor com um PDF sintético (gerado na hora, sem dados reais). Requer: pip install reportlab pdfplumber jsonschema."""
import tempfile
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from leitor_pdf import ler_pdf
from validar import erros


def _pdf(caminho):
    c = canvas.Canvas(str(caminho), pagesize=A4)
    y = 800

    def linha(txt, x=40, fonte="Helvetica", tam=12):
        nonlocal y
        c.setFont(fonte, tam)
        c.drawString(x, y, txt)
        y -= 20

    linha("Texto de apoio curto para a prova.", x=90)
    linha("Segunda linha do mesmo paragrafo.", x=40)
    y -= 10
    linha("Questao 1 (0,5)", fonte="Helvetica-Bold")
    linha("Qual e o tema do texto?")
    linha("_" * 60)
    linha("_" * 60)
    y -= 10
    linha("Questao 2 (1,5)", fonte="Helvetica-Bold")
    linha("a) Copie uma frase.", x=60)
    linha("b) Marque a opcao correta.", x=60)
    linha("(   ) Primeira opcao", x=80)
    linha("(   ) Segunda opcao", x=80)
    c.save()


def _material():
    d = tempfile.mkdtemp()
    p = Path(d) / "sintetico.pdf"
    _pdf(p)
    return ler_pdf(str(p), "prova", "fundamental", "Objetivo de teste.")


def _blocos(m):
    return [b for u in m["unidades"] for b in u["blocos"]]


def test_material_lido_e_valido():
    assert erros(_material()) == []


def test_contagem_de_tipos():
    tipos = [b["tipo"] for b in _blocos(_material())]
    assert tipos.count("questao") == 2
    assert tipos.count("linha_resposta") == 2
    assert tipos.count("subitem") == 2
    assert tipos.count("opcao") == 2


def test_pontos_somam():
    m = _material()
    assert sum(b["pontos"] for b in _blocos(m) if b["tipo"] == "questao") == 2.0


def test_filhos_apontam_para_a_questao():
    blocos = _blocos(_material())
    q2 = [b for b in blocos if b["tipo"] == "questao"][1]
    filhos = [b for b in blocos if b.get("pai") == q2["id"]]
    assert {b["tipo"] for b in filhos} == {"subitem", "opcao"}


def test_paragrafo_de_apoio_nao_pertence_a_questao():
    blocos = _blocos(_material())
    assert blocos[0]["tipo"] == "paragrafo" and "pai" not in blocos[0]


def test_linhas_de_resposta_nao_sao_editaveis():
    assert all(not b["editavel"] for b in _blocos(_material()) if b["tipo"] == "linha_resposta")


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, f in list(globals().items()):
        if nome.startswith("test_"):
            try:
                f()
                print("ok  ", nome)
            except AssertionError:
                falhas += 1
                print("FALHA", nome)
    sys.exit(1 if falhas else 0)
