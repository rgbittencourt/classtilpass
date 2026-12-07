"""Testes do gerador DOCX sobre arquivos sintéticos."""
import tempfile
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from docx import Document

from geradores.comum import ErroGeracao
from geradores.gerar_docx import gerar_docx
from modelo.leitor_docx import ler_docx


def cenario():
    pasta = tempfile.TemporaryDirectory()
    original = Path(pasta.name) / "original.docx"
    saida = Path(pasta.name) / "adaptado.docx"
    doc = Document()
    doc.add_heading("Atividade", 1)
    doc.add_paragraph("Leia o problema e responda.")
    doc.add_paragraph("Texto que não deve mudar.")
    doc.save(original)
    material = ler_docx(original, "atividade", "fundamental", "Resolver o problema")
    blocos = material["unidades"][0]["blocos"]
    alvo = next(b for b in blocos if b.get("texto") == "Leia o problema e responda.")
    intocado = next(b for b in blocos if b.get("texto") == "Texto que não deve mudar.")
    material["mudancas"] = [
        {"id": "m1", "bloco_id": alvo["id"], "operacao": "reescrever",
         "antes": alvo["texto"], "depois": "Leia o problema em três passos.", "regra_id": "R-003",
         "versao_regras": "0.1", "decisao": "aceita", "validado_por": "Prof. Teste", "data": "2026-12-07"},
        {"id": "m2", "bloco_id": alvo["id"], "operacao": "adicionar",
         "depois": "Passo 1. Identifique os dados.", "regra_id": "R-003",
         "versao_regras": "0.1", "decisao": "editada", "validado_por": "Prof. Teste", "data": "2026-12-07"},
        {"id": "m3", "bloco_id": intocado["id"], "operacao": "reescrever",
         "antes": intocado["texto"], "depois": "Não aplicar.", "regra_id": "R-003",
         "versao_regras": "0.1", "decisao": "rejeitada", "validado_por": "Prof. Teste", "data": "2026-12-07"},
    ]
    return pasta, original, saida, material


def test_aplica_apenas_decisoes_aprovadas():
    pasta, original, saida, material = cenario()
    try:
        relatorio = gerar_docx(original, material, saida)
        textos = [p.text for p in Document(saida).paragraphs]
        assert "Leia o problema em três passos." in textos
        assert "Passo 1. Identifique os dados." in textos
        assert "Texto que não deve mudar." in textos
        assert relatorio["total_aplicadas"] == 2 and relatorio["mudancas_ignoradas"] == ["m3"]
    finally: pasta.cleanup()


def test_original_permanece_inalterado():
    pasta, original, saida, material = cenario()
    try:
        gerar_docx(original, material, saida)
        assert "Leia o problema e responda." in [p.text for p in Document(original).paragraphs]
    finally: pasta.cleanup()


def test_recusa_material_original_alterado():
    pasta, original, saida, material = cenario()
    try:
        doc = Document(original)
        doc.paragraphs[1].text = "Alterado depois da revisão."
        doc.save(original)
        try: gerar_docx(original, material, saida); assert False
        except ErroGeracao: pass
        assert not saida.exists()
    finally: pasta.cleanup()


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
