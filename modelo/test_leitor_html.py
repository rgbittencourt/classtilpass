"""Testes sintéticos do leitor HTML."""
import tempfile
from pathlib import Path

from leitor_html import ler_html
from validar import erros

HTML = """<!doctype html><html><head><style>p{color:red}</style></head><body>
<main><h1 id="titulo">Aula de radar</h1><p>Como funciona um pulso.</p>
<ol><li>Observe o tempo.</li><li>Calcule a distância.</li></ol>
<img id="diagrama" src="radar.png" alt="Pulso indo ao alvo"></main>
<footer>Créditos institucionais</footer><script>segredo = 'ignorar';</script></body></html>"""


def material_sintetico():
    pasta = tempfile.TemporaryDirectory()
    caminho = Path(pasta.name) / "aula.html"
    caminho.write_text(HTML, encoding="utf-8")
    return pasta, ler_html(caminho, "aula", "superior", "Compreender radar", classatelier=True)


def test_html_valido_e_classatelier():
    pasta, material = material_sintetico()
    try:
        assert erros(material) == []
        assert material["origem"]["aplicativo_origem"] == "classatelier"
    finally: pasta.cleanup()


def test_texto_de_script_e_estilo_ignorado():
    pasta, material = material_sintetico()
    try:
        texto = " ".join(b.get("texto", "") for b in material["unidades"][0]["blocos"])
        assert "segredo" not in texto and "color:red" not in texto
    finally: pasta.cleanup()


def test_titulo_listas_e_figura():
    pasta, material = material_sintetico()
    try:
        blocos = material["unidades"][0]["blocos"]
        assert [b["tipo"] for b in blocos].count("lista") == 2
        assert next(b for b in blocos if b["tipo"] == "titulo")["origem"]["elemento_id"] == "titulo"
        assert next(b for b in blocos if b["tipo"] == "figura")["texto"] == "Pulso indo ao alvo"
    finally: pasta.cleanup()


def test_rodape_protegido():
    pasta, material = material_sintetico()
    try:
        rodape = next(b for b in material["unidades"][0]["blocos"] if b["tipo"] == "rodape")
        assert rodape["editavel"] is False
    finally: pasta.cleanup()


def test_objetivo_importado_do_html_classatelier():
    pasta = tempfile.TemporaryDirectory()
    try:
        caminho = Path(pasta.name) / "aula.html"
        caminho.write_text('<meta name="learning-objective" content="Analisar ecos de radar"><p>Conteúdo.</p>', encoding="utf-8")
        material = ler_html(caminho, "aula", "superior", "", classatelier=True)
        assert material["objetivo_aprendizagem"] == "Analisar ecos de radar"
    finally: pasta.cleanup()


def test_objetivo_em_branco_recebe_fallback_conservador():
    pasta = tempfile.TemporaryDirectory()
    try:
        caminho = Path(pasta.name) / "aula.html"
        caminho.write_text("<p>Conteúdo.</p>", encoding="utf-8")
        material = ler_html(caminho, "aula", "superior", "")
        assert "identificados no próprio material" in material["objetivo_aprendizagem"]
    finally: pasta.cleanup()


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
