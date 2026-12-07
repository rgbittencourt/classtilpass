"""Testes do gerador HTML sobre arquivos sintéticos."""
import tempfile
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bs4 import BeautifulSoup

from geradores.comum import ErroGeracao
from geradores.gerar_html import gerar_html
from modelo.leitor_html import ler_html


def cenario():
    pasta = tempfile.TemporaryDirectory()
    original = Path(pasta.name) / "original.html"
    saida = Path(pasta.name) / "adaptado.html"
    original.write_text("""<!doctype html><html><head><style>.forte{font-weight:bold}</style></head>
<body><main><h1 id="titulo">Radar</h1><p id="instrucao">Observe o <strong>eco</strong>.</p>
<p id="intocado">Não alterar.</p></main><script>window.aula = {ativa:true};</script></body></html>""", encoding="utf-8")
    material = ler_html(original, "aula", "superior", "Compreender radar", classatelier=True)
    blocos = material["unidades"][0]["blocos"]
    alvo = next(b for b in blocos if b["origem"]["elemento_id"] == "instrucao")
    intocado = next(b for b in blocos if b["origem"]["elemento_id"] == "intocado")
    material["mudancas"] = [
        {"id": "m1", "bloco_id": alvo["id"], "operacao": "reescrever", "antes": alvo["texto"],
         "depois": "Observe o eco em três momentos.", "regra_id": "R-003", "versao_regras": "0.1",
         "decisao": "aceita", "validado_por": "Prof. Teste", "data": "2026-12-07"},
        {"id": "m2", "bloco_id": alvo["id"], "operacao": "adicionar",
         "depois": "Passo 1. Identifique a emissão.", "regra_id": "R-003", "versao_regras": "0.1",
         "decisao": "aceita", "validado_por": "Prof. Teste", "data": "2026-12-07"},
        {"id": "m3", "bloco_id": intocado["id"], "operacao": "remover", "antes": intocado["texto"],
         "regra_id": "R-003", "versao_regras": "0.1", "decisao": "pendente"},
    ]
    return pasta, original, saida, material


def test_aplica_e_preserva_codigo_da_aula():
    pasta, original, saida, material = cenario()
    try:
        relatorio = gerar_html(original, material, saida)
        texto = saida.read_text(encoding="utf-8")
        sopa = BeautifulSoup(texto, "html.parser")
        assert sopa.find(id="instrucao").get_text(" ", strip=True) == "Observe o eco em três momentos."
        assert sopa.find(attrs={"data-classtilpass-regra": "R-003"}).get_text(strip=True).startswith("Passo 1")
        assert sopa.find(id="intocado") is not None
        assert "window.aula = {ativa:true};" in texto and ".forte{font-weight:bold}" in texto
        assert relatorio["total_aplicadas"] == 2 and relatorio["mudancas_ignoradas"] == ["m3"]
    finally: pasta.cleanup()


def test_original_permanece_inalterado():
    pasta, original, saida, material = cenario()
    try:
        antes = original.read_text(encoding="utf-8")
        gerar_html(original, material, saida)
        assert original.read_text(encoding="utf-8") == antes
    finally: pasta.cleanup()


def test_recusa_html_alterado_depois_da_revisao():
    pasta, original, saida, material = cenario()
    try:
        original.write_text(original.read_text(encoding="utf-8").replace("Observe o", "Texto mudou:"), encoding="utf-8")
        try: gerar_html(original, material, saida); assert False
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
