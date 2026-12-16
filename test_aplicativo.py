"""Testes de integração do aplicativo com arquivos sintéticos e sem dados pessoais."""
import io
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import aplicativo
from bs4 import BeautifulSoup
from acesso_classclavis import AcessoNegado
from qualidade import carregar_rubrica
import pdfplumber
from docx import Document
from pptx import Presentation
from pptx.util import Inches, Pt
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


HTML = b"""<!doctype html><html><body><h1>Aula</h1><p>Leia o enunciado. Depois resolva a atividade.</p></body></html>"""
RUBRICA_OK = {f"qualidade_{item['id']}": "atende" for item in carregar_rubrica()["dimensoes"]}


def cliente_temporario():
    pasta = tempfile.TemporaryDirectory()
    aplicativo.TRABALHOS = Path(pasta.name) / "trabalhos"
    aplicativo.TRABALHOS.mkdir()
    aplicativo.app.config.update(TESTING=True)
    return pasta, aplicativo.app.test_client()


def test_capa_explica_saida_docx_para_pdf():
    pasta, cliente = cliente_temporario()
    try:
        resposta = cliente.get("/")
        assert resposta.status_code == 200
        assert b"PDFs tamb\xc3\xa9m podem gerar um DOCX edit\xc3\xa1vel reconstru\xc3\xaddo" in resposta.data
        assert b"v0.23.6" in resposta.data
    finally:
        pasta.cleanup()


def test_saude_informa_app_e_versao_sem_expor_segredos():
    pasta, cliente = cliente_temporario()
    try:
        resposta = cliente.get("/saude")
        assert resposta.status_code == 200
        assert resposta.json == {"status": "ok", "app": "classtilpass", "version": "0.23.6"}
        assert "key" not in resposta.get_data(as_text=True).lower()
    finally:
        pasta.cleanup()


def test_portaria_aparece_quando_classclavis_nao_confirma():
    pasta, cliente = cliente_temporario()
    try:
        with patch.dict("os.environ", {"CLASSCLAVIS_ENFORCE": "true"}), patch.object(aplicativo, "verificar_sessao", side_effect=AcessoNegado("missing")):
            resposta = cliente.get("/")
            assert resposta.status_code == 200
            assert b"Validando seu acesso" in resposta.data and b"ClassAtrium" in resposta.data
    finally:
        pasta.cleanup()


def test_troca_concessao_por_cookie_http_only():
    pasta, cliente = cliente_temporario()
    try:
        sessao = {"sessionToken": "sessao-assinada", "permanent": True}
        with patch.object(aplicativo, "trocar_concessao", return_value=sessao):
            resposta = cliente.post("/acesso/trocar", json={"apiBase": "http://localhost:8787/api/v1", "grant": "curta"})
        cookie = resposta.headers.get("Set-Cookie", "")
        assert resposta.status_code == 200 and resposta.json["permanent"] is True
        assert "classtilpass_classclavis_session=" in cookie and "HttpOnly" in cookie and "Max-Age=" in cookie
    finally:
        pasta.cleanup()


def enviar_html(cliente):
    resposta = cliente.post("/materiais", data={
        "arquivo": (io.BytesIO(HTML), "aula.html"), "tipo": "aula", "nivel": "superior",
        "objetivo": "Compreender a sequência", "disciplina": "Didática", "ano": "1º período",
        "familiaridade": "primeiro_contato", "classatelier": "sim",
    }, content_type="multipart/form-data")
    assert resposta.status_code == 302
    return resposta.headers["Location"].split("/")[2]


def test_fluxo_html_da_entrada_ao_download():
    pasta, cliente = cliente_temporario()
    try:
        trabalho_id = enviar_html(cliente)
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "barreiras": "dificuldade_de_sequenciar_etapas",
        })
        assert resposta.status_code == 302 and resposta.headers["Location"].endswith("/revisao")
        pagina = cliente.get(resposta.headers["Location"])
        assert b"Passo 1" in pagina.data and b"R-003" in pagina.data
        assert "CONTROLE DOCENTE DE QUALIDADE" not in pagina.get_data(as_text=True)
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/revisao", data={
            "decisao_m1": "aceita", "validado_por": "Prof. Teste",
        })
        assert resposta.status_code == 302 and resposta.headers["Location"].endswith("/resultado")
        download = cliente.get(f"/trabalhos/{trabalho_id}/baixar/arquivo")
        assert download.status_code == 200 and b"Passo 1" in download.data
        relatorio = cliente.get(f"/trabalhos/{trabalho_id}/baixar/relatorio")
        assert relatorio.status_code == 200 and b'"total_aplicadas": 1' in relatorio.data
        dados_relatorio = json.loads(relatorio.data)
        assert dados_relatorio["verificacao_saida"]["status"] == "confirmada"
        assert "avaliacao_qualidade" not in dados_relatorio
        assert len(dados_relatorio["verificacao_saida"]["hash_original_sha256"]) == 64
        resultado = cliente.get(f"/trabalhos/{trabalho_id}/resultado")
        assert "CONFER\u00caNCIA P\u00d3S-GERA\u00c7\u00c3O".encode() in resultado.data
        pagina_resultado = resultado.get_data(as_text=True)
        assert "data-server-download" in pagina_resultado
        assert "data-remove-server-copy" in pagina_resultado
        assert "Remover c\u00f3pia tempor\u00e1ria do servidor" in pagina_resultado
        finalizacao = cliente.post(f"/trabalhos/{trabalho_id}/finalizar")
        assert finalizacao.status_code == 200 and finalizacao.json["status"] == "removido"
        assert cliente.get(f"/trabalhos/{trabalho_id}/resultado").status_code == 404
    finally:
        pasta.cleanup()


def test_rubrica_so_bloqueia_quando_ligada_explicitamente():
    pasta, cliente = cliente_temporario()
    try:
        trabalho_id = enviar_html(cliente)
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "barreiras": "dificuldade_de_sequenciar_etapas",
        })
        with patch.dict("os.environ", {"CLASSTILPASS_QUALITY_RUBRIC": "true"}):
            pagina = cliente.get(resposta.headers["Location"])
            assert "CONTROLE DOCENTE DE QUALIDADE" in pagina.get_data(as_text=True)
            avaliacao = {**RUBRICA_OK, "qualidade_fidelidade": "nao_atende"}
            resposta = cliente.post(f"/trabalhos/{trabalho_id}/revisao", data={**avaliacao,
                "decisao_m1": "aceita", "validado_por": "Prof. Teste",
            })
        assert resposta.status_code == 302 and resposta.headers["Location"].endswith("/revisao")
        assert not (aplicativo.TRABALHOS / trabalho_id / "adaptado.html").exists()
        pagina = cliente.get(resposta.headers["Location"])
        assert "exportação foi interrompida" in pagina.get_data(as_text=True)
        contexto = aplicativo._ler_json(aplicativo.TRABALHOS / trabalho_id, "contexto.json")
        assert contexto["avaliacao_qualidade"]["respostas"][0]["valor"] == "nao_atende"
    finally:
        pasta.cleanup()


def test_extensao_nao_permitida_e_recusada():
    pasta, cliente = cliente_temporario()
    try:
        resposta = cliente.post("/materiais", data={
            "arquivo": (io.BytesIO(b"x"), "dados.txt"), "tipo": "aula", "nivel": "superior",
            "objetivo": "x", "familiaridade": "iniciante",
        }, content_type="multipart/form-data")
        assert resposta.status_code == 302 and resposta.headers["Location"].endswith("/")
        assert not any(aplicativo.TRABALHOS.iterdir())
    finally:
        pasta.cleanup()


def test_provedor_externo_exige_consentimento_por_execucao():
    pasta, cliente = cliente_temporario()
    try:
        trabalho_id = enviar_html(cliente)
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "barreiras": "dificuldade_de_sequenciar_etapas", "provedor": "openai",
        })
        assert resposta.status_code == 302 and resposta.headers["Location"].endswith("/barreiras")
        pagina = cliente.get(resposta.headers["Location"])
        assert "Confirme o envio do conteúdo" in pagina.get_data(as_text=True)
        contexto = aplicativo._ler_json(aplicativo.TRABALHOS / trabalho_id, "contexto.json")
        assert contexto["status"] == "material_lido" and "provedor" not in contexto
    finally:
        pasta.cleanup()


def test_falha_do_provedor_preserva_todas_as_escolhas_para_nova_tentativa():
    pasta, cliente = cliente_temporario()
    try:
        trabalho_id = enviar_html(cliente)
        dados = {
            "perfis": ["tdah", "dislexia"],
            "barreiras": ["dificuldade_de_sequenciar_etapas", "baixo_interesse_na_tarefa"],
            "outra_barreira": "Dificuldade para localizar o comando",
            "interesses": "Minecraft",
            "incluir_lacunas": "sim",
            "permitir_imagens": "sim",
            "provedor": "anthropic",
            "consentimento_ia": "sim",
        }
        with patch.dict("os.environ", {"ANTHROPIC_API_KEY": "teste-seguro"}), \
             patch.object(aplicativo, "executar", side_effect=aplicativo.ErroProvedor("Falha controlada")):
            resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data=dados)
        assert resposta.status_code == 302 and resposta.headers["Location"].endswith("/barreiras")
        with patch.dict("os.environ", {"ANTHROPIC_API_KEY": "teste-seguro"}):
            pagina = BeautifulSoup(cliente.get(resposta.headers["Location"]).data, "html.parser")
        assert pagina.select_one('input[name="perfis"][value="tdah"]:checked')
        assert pagina.select_one('input[name="perfis"][value="dislexia"]:checked')
        assert pagina.select_one('input[name="barreiras"][value="dificuldade_de_sequenciar_etapas"]:checked')
        assert pagina.select_one('input[name="barreiras"][value="baixo_interesse_na_tarefa"]:checked')
        assert pagina.select_one('input[name="incluir_lacunas"]:checked')
        assert pagina.select_one('input[name="permitir_imagens"]:checked')
        assert pagina.select_one('input[name="consentimento_ia"]:checked')
        assert pagina.select_one('option[value="anthropic"]:checked')
        assert pagina.select_one('#interesses')["value"] == "Minecraft"
        assert pagina.select_one('#outra-barreira').text == "Dificuldade para localizar o comando"
        contexto = aplicativo._ler_json(aplicativo.TRABALHOS / trabalho_id, "contexto.json")
        assert set(dados["barreiras"]).issubset(contexto["rascunho_barreiras"]["barreiras"])
        assert "dificuldade_de_manter_o_foco" in contexto["rascunho_barreiras"]["barreiras"]
    finally:
        pasta.cleanup()


def test_objetivo_opcional_usa_fallback_sem_perder_protecao():
    pasta, cliente = cliente_temporario()
    try:
        resposta = cliente.post("/materiais", data={
            "arquivo": (io.BytesIO(HTML), "aula.html"), "tipo": "aula", "nivel": "superior",
            "objetivo": "   ", "familiaridade": "primeiro_contato",
        }, content_type="multipart/form-data")
        assert resposta.status_code == 302
        trabalho_id = resposta.headers["Location"].split("/")[2]
        contexto = aplicativo._ler_json(aplicativo.TRABALHOS / trabalho_id, "contexto.json")
        assert contexto["objetivo_origem"] == "identificado_no_material"
        assert "próprio material" in contexto["objetivo"]
    finally:
        pasta.cleanup()


def test_outra_barreira_so_usa_correspondencia_catalogada():
    pasta, cliente = cliente_temporario()
    try:
        trabalho_id = enviar_html(cliente)
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "outra_barreira": "Dificuldade para seguir as etapas na ordem correta",
        })
        contexto = aplicativo._ler_json(aplicativo.TRABALHOS / trabalho_id, "contexto.json")
        assert contexto["outra_barreira_correspondencias"] == ["dificuldade_de_sequenciar_etapas"]
        assert "dificuldade_de_sequenciar_etapas" in contexto["barreiras"]
        assert b"R-003" in cliente.get(resposta.headers["Location"]).data
    finally:
        pasta.cleanup()


def test_outra_barreira_sem_regra_registra_lacuna_sem_inventar():
    pasta, cliente = cliente_temporario()
    try:
        trabalho_id = enviar_html(cliente)
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "outra_barreira": "Precisa de mais espaço físico para escrever cálculos",
        })
        contexto = aplicativo._ler_json(aplicativo.TRABALHOS / trabalho_id, "contexto.json")
        assert contexto["outra_barreira_status"] == "sem_correspondencia"
        assert contexto["regras_enviadas"] == []
        assert "Nenhuma adaptação foi inventada" in cliente.get(resposta.headers["Location"]).get_data(as_text=True)
    finally:
        pasta.cleanup()


def test_fluxo_docx_preserva_formato_e_exporta_copia():
    pasta, cliente = cliente_temporario()
    try:
        arquivo = Path(pasta.name) / "atividade.docx"
        documento = Document()
        documento.add_heading("Atividade", level=1)
        documento.add_paragraph("Leia o enunciado. Depois resolva a atividade.")
        documento.save(arquivo)
        resposta = cliente.post("/materiais", data={
            "arquivo": (io.BytesIO(arquivo.read_bytes()), "atividade.docx"),
            "tipo": "atividade", "nivel": "medio", "objetivo": "Compreender a sequência",
            "disciplina": "Matemática", "ano": "1º ano", "familiaridade": "iniciante",
        }, content_type="multipart/form-data")
        trabalho_id = resposta.headers["Location"].split("/")[2]
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "barreiras": "dificuldade_de_sequenciar_etapas",
        })
        pagina = cliente.get(resposta.headers["Location"])
        assert b"R-003" in pagina.data
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/revisao", data={**RUBRICA_OK,
            "decisao_m1": "aceita", "validado_por": "Prof. Teste",
        })
        assert resposta.headers["Location"].endswith("/resultado")
        download = cliente.get(f"/trabalhos/{trabalho_id}/baixar/arquivo")
        assert download.status_code == 200
        adaptado = Path(pasta.name) / "adaptado.docx"
        adaptado.write_bytes(download.data)
        textos = [p.text for p in Document(adaptado).paragraphs]
        assert any("Passo 1" in texto for texto in textos)
    finally:
        pasta.cleanup()


def test_fluxo_pptx_preserva_formato_e_exporta_copia():
    pasta, cliente = cliente_temporario()
    try:
        arquivo = Path(pasta.name) / "slides.pptx"
        apresentacao = Presentation()
        slide = apresentacao.slides.add_slide(apresentacao.slide_layouts[6])
        caixa = slide.shapes.add_textbox(Inches(0.8), Inches(1), Inches(7), Inches(1))
        caixa.text_frame.paragraphs[0].text = "Leia o enunciado. Depois resolva a atividade."
        caixa.text_frame.paragraphs[0].runs[0].font.size = Pt(18)
        apresentacao.save(arquivo)
        resposta = cliente.post("/materiais", data={
            "arquivo": (io.BytesIO(arquivo.read_bytes()), "slides.pptx"),
            "tipo": "aula", "nivel": "medio", "objetivo": "Compreender a sequência",
            "disciplina": "Matemática", "ano": "1º ano", "familiaridade": "iniciante",
        }, content_type="multipart/form-data")
        trabalho_id = resposta.headers["Location"].split("/")[2]
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "barreiras": "dificuldade_de_sequenciar_etapas",
        })
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/revisao", data={**RUBRICA_OK,
            "decisao_m1": "aceita", "validado_por": "Prof. Teste",
        })
        assert resposta.headers["Location"].endswith("/resultado")
        download = cliente.get(f"/trabalhos/{trabalho_id}/baixar/arquivo")
        adaptado = Path(pasta.name) / "adaptado.pptx"
        adaptado.write_bytes(download.data)
        textos = [s.text for s in Presentation(adaptado).slides[0].shapes if getattr(s, "has_text_frame", False)]
        assert download.status_code == 200 and any(t.startswith("Passo 1") for t in textos)
    finally:
        pasta.cleanup()


def test_fluxo_pdf_remove_texto_antigo_e_exporta_copia():
    pasta, cliente = cliente_temporario()
    try:
        arquivo = Path(pasta.name) / "atividade.pdf"
        desenho = canvas.Canvas(str(arquivo), pagesize=A4)
        desenho.setFont("Helvetica", 12)
        desenho.drawString(50, 760, "Leia o enunciado. Depois resolva a atividade.")
        desenho.drawString(50, 700, "Este trecho deve permanecer igual.")
        desenho.save()
        resposta = cliente.post("/materiais", data={
            "arquivo": (io.BytesIO(arquivo.read_bytes()), "atividade.pdf"),
            "tipo": "atividade", "nivel": "medio", "objetivo": "Compreender a sequência",
            "disciplina": "Matemática", "ano": "1º ano", "familiaridade": "iniciante",
        }, content_type="multipart/form-data")
        trabalho_id = resposta.headers["Location"].split("/")[2]
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "barreiras": "dificuldade_de_sequenciar_etapas",
        })
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/revisao", data={**RUBRICA_OK,
            "decisao_m1": "aceita", "validado_por": "Prof. Teste",
        })
        assert resposta.headers["Location"].endswith("/resultado")
        download = cliente.get(f"/trabalhos/{trabalho_id}/baixar/arquivo")
        adaptado = Path(pasta.name) / "adaptado.pdf"
        adaptado.write_bytes(download.data)
        with pdfplumber.open(adaptado) as pdf:
            texto = pdf.pages[0].extract_text() or ""
        assert download.status_code == 200 and "Passo 1" in texto
        assert "Leia o enunciado. Depois resolva" not in texto
        assert "Este trecho deve permanecer igual." in texto
    finally:
        pasta.cleanup()


def test_fluxo_pdf_pode_entregar_docx_editavel_reconstruido():
    pasta, cliente = cliente_temporario()
    try:
        arquivo = Path(pasta.name) / "atividade.pdf"
        desenho = canvas.Canvas(str(arquivo), pagesize=A4)
        desenho.setFont("Helvetica", 12)
        desenho.drawString(50, 760, "Leia o enunciado. Depois resolva a atividade.")
        desenho.drawString(50, 700, "Este trecho deve permanecer igual.")
        desenho.save()
        resposta = cliente.post("/materiais", data={
            "arquivo": (io.BytesIO(arquivo.read_bytes()), "atividade.pdf"),
            "tipo": "atividade", "nivel": "medio", "objetivo": "Compreender a sequência",
            "disciplina": "Matemática", "ano": "1º ano", "familiaridade": "iniciante",
        }, content_type="multipart/form-data")
        trabalho_id = resposta.headers["Location"].split("/")[2]
        cliente.post(f"/trabalhos/{trabalho_id}/barreiras", data={
            "barreiras": "dificuldade_de_sequenciar_etapas",
        })
        resposta = cliente.post(f"/trabalhos/{trabalho_id}/revisao", data={**RUBRICA_OK,
            "decisao_m1": "aceita", "validado_por": "Prof. Teste", "saida_pdf": "docx",
        })
        assert resposta.headers["Location"].endswith("/resultado")
        download = cliente.get(f"/trabalhos/{trabalho_id}/baixar/arquivo")
        adaptado = Path(pasta.name) / "adaptado.docx"
        adaptado.write_bytes(download.data)
        texto = "\n".join(p.text for p in Document(adaptado).paragraphs)
        assert download.status_code == 200 and "Passo 1" in texto
        assert "Este trecho deve permanecer igual." in texto
        assert "reconstruída pelo ClassTilpass" in texto
    finally:
        pasta.cleanup()


def test_identificador_invalido_retorna_404():
    pasta, cliente = cliente_temporario()
    try:
        assert cliente.get("/trabalhos/invalido/revisao").status_code == 404
    finally:
        pasta.cleanup()


def test_imagem_so_e_gerada_com_consentimento_e_fica_local():
    pasta, cliente = cliente_temporario()
    try:
        trabalho_id = enviar_html(cliente)
        base = aplicativo.TRABALHOS / trabalho_id
        material = aplicativo._ler_json(base, "material.json")
        material["imagens_sugeridas"] = [{"id": "i1", "bloco_id": "b2", "regra_id": "R-022",
            "titulo": "Sequência visual", "prompt": "Dois passos simples.",
            "texto_alternativo": "Dois passos numerados.", "justificativa": "Apoiar sequência.",
            "alertas": [], "status": "sugerida"}]
        aplicativo._gravar_json(base, "material.json", material)
        negada = cliente.post(f"/trabalhos/{trabalho_id}/imagens/i1/gerar", data={})
        assert negada.status_code == 302 and not (base / "imagem-i1.png").exists()
        def gerar(_sugestao, destino):
            Path(destino).write_bytes(b"PNG-sintetico")
        with patch.object(aplicativo, "gerar_imagem_openai", side_effect=gerar):
            resposta = cliente.post(f"/trabalhos/{trabalho_id}/imagens/i1/gerar",
                                    data={"consentimento_imagem": "sim"})
        assert resposta.status_code == 302 and (base / "imagem-i1.png").read_bytes() == b"PNG-sintetico"
        material = aplicativo._ler_json(base, "material.json")
        assert material["imagens_sugeridas"][0]["geracoes"] == 1
        def gerar_outra(sugestao, destino):
            assert sugestao["prompt"] == "Nova descrição visual."
            Path(destino).write_bytes(b"PNG-substituto")
        with patch.object(aplicativo, "gerar_imagem_openai", side_effect=gerar_outra):
            resposta = cliente.post(f"/trabalhos/{trabalho_id}/imagens/i1/gerar", data={
                "consentimento_imagem": "sim", "prompt_imagem": "Nova descrição visual.",
                "texto_alternativo": "Nova descrição acessível.",
            })
        material = aplicativo._ler_json(base, "material.json")
        assert (base / "imagem-i1.png").read_bytes() == b"PNG-substituto"
        assert material["imagens_sugeridas"][0]["geracoes"] == 2
        assert material["imagens_sugeridas"][0]["texto_alternativo"] == "Nova descrição acessível."
        download = cliente.get(f"/trabalhos/{trabalho_id}/imagens/i1?baixar=sim")
        assert download.status_code == 200 and download.data == b"PNG-substituto"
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
