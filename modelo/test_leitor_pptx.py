"""Testes sintéticos do leitor de PPTX. Executar: python modelo/test_leitor_pptx.py"""
import tempfile
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt

from leitor_pptx import diagnostico_do_arquivo, ler_pptx
from validar import erros


def criar_pptx():
    pasta = tempfile.TemporaryDirectory()
    raiz = Path(pasta.name)
    imagem = raiz / "diagrama.png"
    Image.new("RGB", (40, 30), "navy").save(imagem)

    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    titulo = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(8), Inches(0.8))
    titulo.text_frame.paragraphs[0].text = "Título principal"
    titulo.text_frame.paragraphs[0].runs[0].font.size = Pt(30)
    corpo = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(8), Inches(2))
    corpo.text_frame.paragraphs[0].text = "Conteúdo da aula"
    corpo.text_frame.paragraphs[0].runs[0].font.size = Pt(18)
    rodape = slide.shapes.add_textbox(Inches(0.8), Inches(6.9), Inches(8), Inches(0.3))
    rodape.text_frame.paragraphs[0].text = "Rodapé institucional"
    rodape.text_frame.paragraphs[0].runs[0].font.size = Pt(10)
    figura = slide.shapes.add_picture(str(imagem), Inches(8.5), Inches(2), Inches(1), Inches(0.8))
    figura._element.xpath(".//p:cNvPr")[0].set("descr", "Diagrama azul")

    caminho = raiz / "aula.pptx"
    prs.save(caminho)
    return pasta, caminho


def material_sintetico():
    pasta, caminho = criar_pptx()
    material = ler_pptx(caminho, "aula", "superior", "Compreender o conteúdo")
    return pasta, caminho, material


def blocos(material):
    return material["unidades"][0]["blocos"]


def test_material_lido_e_valido():
    pasta, _, material = material_sintetico()
    try:
        assert erros(material) == []
    finally:
        pasta.cleanup()


def test_origem_e_formato():
    pasta, _, material = material_sintetico()
    try:
        assert material["origem"]["tipo"] == "pptx"
        assert material["origem"]["nome_arquivo"] == "aula.pptx"
    finally:
        pasta.cleanup()


def test_um_slide_vira_uma_unidade():
    pasta, _, material = material_sintetico()
    try:
        assert len(material["unidades"]) == 1
        assert material["unidades"][0]["tipo"] == "slide"
    finally:
        pasta.cleanup()


def test_maior_texto_no_topo_vira_titulo():
    pasta, _, material = material_sintetico()
    try:
        assert next(b for b in blocos(material) if b.get("texto") == "Título principal")["tipo"] == "titulo"
    finally:
        pasta.cleanup()


def test_texto_comum_vira_paragrafo_editavel():
    pasta, _, material = material_sintetico()
    try:
        bloco = next(b for b in blocos(material) if b.get("texto") == "Conteúdo da aula")
        assert bloco["tipo"] == "paragrafo" and bloco["editavel"] is True
    finally:
        pasta.cleanup()


def test_rodape_nao_e_editavel():
    pasta, _, material = material_sintetico()
    try:
        bloco = next(b for b in blocos(material) if b.get("texto") == "Rodapé institucional")
        assert bloco["tipo"] == "rodape" and bloco["editavel"] is False
    finally:
        pasta.cleanup()


def test_figura_preserva_texto_alternativo():
    pasta, _, material = material_sintetico()
    try:
        bloco = next(b for b in blocos(material) if b["tipo"] == "figura")
        assert bloco["texto"] == "Diagrama azul" and bloco["editavel"] is False
    finally:
        pasta.cleanup()


def test_formas_preservam_identificador():
    pasta, _, material = material_sintetico()
    try:
        assert all(b.get("origem", {}).get("forma_id") for b in blocos(material))
    finally:
        pasta.cleanup()


def test_diagnostico_conta_slide_sem_marcador_de_titulo():
    pasta, caminho, _ = material_sintetico()
    try:
        assert diagnostico_do_arquivo(caminho)["slides_sem_marcador_de_titulo"] == 1
    finally:
        pasta.cleanup()


def test_diagnostico_reconhece_texto_alternativo_util():
    pasta, caminho, _ = material_sintetico()
    try:
        diagnostico = diagnostico_do_arquivo(caminho)
        assert diagnostico["figuras"] == 1
        assert diagnostico["figuras_sem_texto_alternativo_util"] == 0
    finally:
        pasta.cleanup()


if __name__ == "__main__":
    import sys

    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try:
                funcao()
                print("ok  ", nome)
            except Exception as erro:
                falhas += 1
                print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
