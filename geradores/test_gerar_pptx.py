"""Testes do gerador PPTX com apresentação sintética."""
import tempfile
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pptx import Presentation
from pptx.util import Inches, Pt

from geradores.comum import ErroGeracao
from geradores.gerar_pptx import gerar_pptx
from modelo.leitor_pptx import ler_pptx


def cenario():
    pasta = tempfile.TemporaryDirectory()
    original = Path(pasta.name) / "original.pptx"
    saida = Path(pasta.name) / "adaptado.pptx"
    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    caixa = slide.shapes.add_textbox(Inches(0.8), Inches(1), Inches(7), Inches(1))
    caixa.text_frame.paragraphs[0].text = "Leia o enunciado. Depois resolva a atividade."
    caixa.text_frame.paragraphs[0].runs[0].font.size = Pt(18)
    intocada = slide.shapes.add_textbox(Inches(0.8), Inches(4), Inches(7), Inches(1))
    intocada.text = "Não alterar."
    prs.save(original)
    material = ler_pptx(original, "atividade", "medio", "Compreender a sequência")
    blocos = material["unidades"][0]["blocos"]
    alvo = next(b for b in blocos if b.get("texto", "").startswith("Leia"))
    material["mudancas"] = [
        {"id": "m1", "bloco_id": alvo["id"], "operacao": "reescrever", "antes": alvo["texto"],
         "depois": "Passo 1. Leia o enunciado. Passo 2. Resolva a atividade.", "regra_id": "R-003",
         "versao_regras": "0.1", "decisao": "aceita", "validado_por": "Prof. Teste", "data": "2026-12-07"},
        {"id": "m2", "bloco_id": alvo["id"], "operacao": "adicionar",
         "depois": "Ao terminar, confira cada passo.", "regra_id": "R-004", "versao_regras": "0.1",
         "decisao": "editada", "validado_por": "Prof. Teste", "data": "2026-12-07"},
    ]
    return pasta, original, saida, material


def textos(caminho):
    prs = Presentation(caminho)
    return [forma.text for forma in prs.slides[0].shapes if getattr(forma, "has_text_frame", False)]


def test_aplica_reescrita_e_adicao_sem_alterar_outras_formas():
    pasta, original, saida, material = cenario()
    try:
        relatorio = gerar_pptx(original, material, saida)
        saida_textos = textos(saida)
        assert any(t.startswith("Passo 1") for t in saida_textos)
        assert "Ao terminar, confira cada passo." in saida_textos
        assert "Não alterar." in saida_textos
        assert relatorio["total_aplicadas"] == 2
        assert len(relatorio["avisos_de_layout"]) == 2
    finally:
        pasta.cleanup()


def test_original_permanece_inalterado():
    pasta, original, saida, material = cenario()
    try:
        antes = original.read_bytes()
        gerar_pptx(original, material, saida)
        assert original.read_bytes() == antes
    finally:
        pasta.cleanup()


def test_recusa_pptx_alterado_depois_da_revisao():
    pasta, original, saida, material = cenario()
    try:
        prs = Presentation(original)
        next(s for s in prs.slides[0].shapes if getattr(s, "has_text_frame", False)).text = "Conteúdo mudou."
        prs.save(original)
        try:
            gerar_pptx(original, material, saida)
            assert False
        except ErroGeracao:
            pass
        assert not saida.exists()
    finally:
        pasta.cleanup()


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
