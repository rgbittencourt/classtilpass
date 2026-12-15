"""Aplicativo local do ClassTilpass: upload, barreiras, revisão e exportação."""
import json
import os
import re
import secrets
import shutil
import uuid
from datetime import date
from pathlib import Path

from flask import Flask, abort, flash, jsonify, make_response, redirect, render_template, request, send_file, url_for
from dotenv import load_dotenv
from werkzeug.utils import secure_filename

from acesso_classclavis import AcessoNegado, DEFAULT_API, normalizar_api, trocar_concessao, verificar_sessao

from geradores.gerar_docx import gerar_docx
from geradores.gerar_docx_de_pdf import gerar_docx_de_pdf
from geradores.gerar_html import gerar_html
from geradores.gerar_pdf import gerar_pdf
from geradores.gerar_pptx import gerar_pptx
from geradores.verificar_saida import verificar_saida
from modelo.leitor_docx import ler_docx
from modelo.leitor_html import OBJETIVO_PADRAO, ler_html
from modelo.leitor_pdf import ler_pdf
from modelo.leitor_pptx import ler_pptx
from motor.motor import carregar_regras, executar
from motor.barreiras import corresponder_barreira
from motor.provedores import ErroProvedor, obter_provedor, provedores_disponiveis
from motor.imagens import gerar_imagem_openai
from qualidade import carregar_rubrica, ler_avaliacao, reprovacoes_criticas

RAIZ = Path(__file__).resolve().parent
load_dotenv(RAIZ / ".env.local")
TRABALHOS = Path(os.environ.get("CLASSTILPASS_DATA_DIR", RAIZ / "local" / "trabalhos")).resolve()
FORMATOS = {"pdf", "html", "htm", "pptx", "docx"}
EXPORTAVEIS = {"html", "docx", "pptx", "pdf"}
ID_VALIDO = re.compile(r"^[0-9a-f]{32}$")
BARREIRAS = {
    "dificuldade_de_sequenciar_etapas": "Dificuldade de sequenciar etapas",
    "perda_do_fio_em_tarefas_longas": "Perda do fio em tarefas longas",
    "sobrecarga_de_instrucao_textual": "Sobrecarga de instrução textual",
    "dificuldade_com_problemas_de_texto": "Dificuldade com problemas de texto",
    "dificuldade_de_manter_o_foco": "Dificuldade de manter o foco",
    "dificuldade_de_acompanhar_o_proprio_progresso": "Dificuldade de acompanhar o próprio progresso",
    "dificuldade_de_representar_quantidades": "Dificuldade de representar quantidades",
    "dificuldade_com_procedimentos_matematicos": "Dificuldade com procedimentos matemáticos",
    "dificuldade_de_generalizar_estrategias": "Dificuldade de generalizar estratégias",
    "baixo_interesse_na_tarefa": "Baixo interesse na tarefa",
    "dificuldade_de_conectar_o_conteudo_a_experiencias": "Dificuldade de conectar conteúdo a experiências",
    "dificuldade_de_leitura": "Dificuldade de leitura",
    "dificuldade_de_localizar_informacoes": "Dificuldade de localizar informações importantes",
    "dificuldade_de_compreender_linguagem_tecnica": "Dificuldade de compreender linguagem técnica",
    "dificuldade_de_compreender_graficos": "Dificuldade de compreender gráficos, diagramas ou figuras",
    "baixa_visao_ou_necessidade_de_ampliacao": "Baixa visão ou necessidade de ampliação",
    "dificuldade_motora_para_escrita": "Dificuldade motora para escrever",
    "necessidade_de_forma_alternativa_de_resposta": "Necessidade de forma alternativa de resposta",
    "dificuldade_de_alternar_instrucao_e_tabela": "Dificuldade de alternar entre instrução e tabela",
}
PERFIS = {
    "tdah": ["dificuldade_de_manter_o_foco", "perda_do_fio_em_tarefas_longas", "dificuldade_de_acompanhar_o_proprio_progresso"],
    "autismo": ["dificuldade_de_sequenciar_etapas", "sobrecarga_de_instrucao_textual"],
    "dislexia": ["dificuldade_de_leitura", "sobrecarga_de_instrucao_textual"],
    "discalculia": ["dificuldade_com_problemas_de_texto", "dificuldade_de_representar_quantidades", "dificuldade_com_procedimentos_matematicos"],
    "baixa_visao": ["baixa_visao_ou_necessidade_de_ampliacao", "dificuldade_de_compreender_graficos", "dificuldade_de_localizar_informacoes"],
    "deficiencia_fisica": ["dificuldade_motora_para_escrita", "necessidade_de_forma_alternativa_de_resposta"],
    "deficiencia_intelectual": ["dificuldade_de_compreender_linguagem_tecnica", "dificuldade_de_sequenciar_etapas", "sobrecarga_de_instrucao_textual"],
}
ROTULOS_PERFIS = {
    "tdah": "TDAH", "autismo": "Autismo", "dislexia": "Dislexia", "discalculia": "Discalculia",
    "baixa_visao": "Baixa visão", "deficiencia_fisica": "Deficiência física",
    "deficiencia_intelectual": "Deficiência intelectual",
}

app = Flask(__name__, template_folder="templates", static_folder="prototipo/assets", static_url_path="/assets")
app.config.update(
    MAX_CONTENT_LENGTH=25 * 1024 * 1024,
    SECRET_KEY=os.environ.get("CLASSTILPASS_SECRET_KEY") or secrets.token_hex(32),
)
TRABALHOS.mkdir(parents=True, exist_ok=True)
COOKIE_CLASSCLAVIS = "classtilpass_classclavis_session"


def _classclavis_ativo():
    return os.environ.get("CLASSCLAVIS_ENFORCE", "false").lower() == "true"


def _api_classclavis():
    return normalizar_api(os.environ.get("CLASSCLAVIS_API_URL", DEFAULT_API))


def _rubrica_ativa():
    """Mantém a rubrica preservada, mas fora do fluxo até decisão do proprietário."""
    return os.environ.get("CLASSTILPASS_QUALITY_RUBRIC", "false").lower() == "true"


@app.before_request
def exigir_licenca():
    if not _classclavis_ativo() or request.endpoint in {"inicio", "saude", "static", "trocar_acesso", "verificar_acesso"}:
        return None
    try:
        verificar_sessao(_api_classclavis(), request.cookies.get(COOKIE_CLASSCLAVIS))
    except AcessoNegado:
        if request.method == "GET":
            return redirect(url_for("inicio"))
        return jsonify(error="classclavis_access_required"), 401


def _pasta(trabalho_id):
    if not ID_VALIDO.fullmatch(trabalho_id):
        abort(404)
    pasta = TRABALHOS / trabalho_id
    if not pasta.is_dir():
        abort(404)
    return pasta


def _ler_json(pasta, nome):
    return json.loads((pasta / nome).read_text(encoding="utf-8"))


def _gravar_json(pasta, nome, dados):
    (pasta / nome).write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _ler_arquivo(caminho, formato, contexto):
    argumentos = (caminho, contexto["tipo"], contexto["nivel"], contexto["objetivo"], contexto.get("disciplina"), contexto.get("ano"))
    if formato == "docx":
        return ler_docx(*argumentos)
    if formato in ("html", "htm"):
        return ler_html(*argumentos, classatelier=contexto.get("classatelier", False))
    if formato == "pdf":
        return ler_pdf(*argumentos)
    if formato == "pptx":
        return ler_pptx(*argumentos)
    raise ValueError("Formato não suportado")


@app.get("/")
def inicio():
    if _classclavis_ativo():
        try:
            verificar_sessao(_api_classclavis(), request.cookies.get(COOKIE_CLASSCLAVIS))
        except AcessoNegado:
            return render_template("acesso.html")
    return render_template("inicio.html", versao=(RAIZ / "VERSION").read_text().strip())


@app.get("/saude")
def saude():
    """Sinal mínimo para o balanceador, sem expor chaves ou materiais."""
    return jsonify(status="ok", app="classtilpass", version=(RAIZ / "VERSION").read_text().strip())


@app.post("/acesso/trocar")
def trocar_acesso():
    body = request.get_json(silent=True) or {}
    try:
        # Em hospedagem, o navegador nunca escolhe o servidor de autorização.
        # Isso evita que uma entrada adulterada transforme a troca em uma
        # requisição do servidor para outro destino, inclusive localhost.
        api = _api_classclavis() if _classclavis_ativo() else normalizar_api(body.get("apiBase"))
        sessao = trocar_concessao(api, body.get("grant"))
    except AcessoNegado as error:
        app.logger.warning("Troca de concessão recusada: %s", error)
        return jsonify(error=str(error)), 403
    response = make_response(jsonify(status="autorizado", permanent=bool(sessao.get("permanent"))))
    response.set_cookie(COOKIE_CLASSCLAVIS, sessao["sessionToken"], httponly=True, secure=_classclavis_ativo(),
                        samesite="Lax", max_age=315360000 if sessao.get("permanent") else None)
    return response


@app.post("/acesso/verificar")
def verificar_acesso():
    try:
        verificar_sessao(_api_classclavis(), request.cookies.get(COOKIE_CLASSCLAVIS))
        return jsonify(status="autorizado")
    except AcessoNegado as error:
        return jsonify(error=str(error)), 403


@app.post("/materiais")
def enviar_material():
    arquivo = request.files.get("arquivo")
    nome = secure_filename(arquivo.filename or "") if arquivo else ""
    formato = Path(nome).suffix.lower().lstrip(".")
    if not arquivo or not nome or formato not in FORMATOS:
        flash("Escolha um arquivo PDF, HTML, PPTX ou DOCX.", "erro")
        return redirect(url_for("inicio"))
    contexto = {
        "arquivo_original": nome, "formato": formato, "tipo": request.form["tipo"],
        "nivel": request.form["nivel"], "objetivo": request.form.get("objetivo", "").strip(),
        "disciplina": request.form.get("disciplina", "").strip(),
        "ano": request.form.get("ano", "").strip(),
        "familiaridade": request.form.get("familiaridade", "primeiro_contato"),
        "classatelier": request.form.get("classatelier") == "sim",
        "criado_em": date.today().isoformat(), "status": "material_lido",
    }
    objetivo_informado = bool(contexto["objetivo"])
    # Nos formatos sem metadados pedagógicos, o texto explícito continua opcional:
    # o fallback manda o motor preservar conservadoramente o que identifica no material.
    if not contexto["objetivo"] and formato not in ("html", "htm"):
        contexto["objetivo"] = OBJETIVO_PADRAO
    cliente_id = request.form.get("trabalho_id", "")
    trabalho_id = cliente_id if ID_VALIDO.fullmatch(cliente_id) and not (TRABALHOS / cliente_id).exists() else uuid.uuid4().hex
    pasta = TRABALHOS / trabalho_id
    pasta.mkdir(parents=True)
    original = pasta / f"original.{formato}"
    arquivo.save(original)
    try:
        material = _ler_arquivo(original, formato, contexto)
    except Exception:
        original.unlink(missing_ok=True)
        pasta.rmdir()
        flash("Não foi possível ler o arquivo. Confira se ele está íntegro e sem proteção.", "erro")
        return redirect(url_for("inicio"))
    contexto["objetivo"] = material["objetivo_aprendizagem"]
    contexto["objetivo_origem"] = ("informado" if objetivo_informado else
        "classatelier" if contexto.get("classatelier") and contexto["objetivo"] != OBJETIVO_PADRAO
        else "identificado_no_material")
    _gravar_json(pasta, "contexto.json", contexto)
    _gravar_json(pasta, "material.json", material)
    return redirect(url_for("barreiras", trabalho_id=trabalho_id))


@app.route("/trabalhos/<trabalho_id>/barreiras", methods=["GET", "POST"])
def barreiras(trabalho_id):
    pasta = _pasta(trabalho_id)
    contexto = _ler_json(pasta, "contexto.json")
    material = _ler_json(pasta, "material.json")
    if request.method == "GET":
        return render_template("barreiras.html", trabalho_id=trabalho_id, contexto=contexto,
                               barreiras=BARREIRAS, perfis=PERFIS, rotulos_perfis=ROTULOS_PERFIS,
                               provedores=provedores_disponiveis(),
                               rascunho=contexto.get("rascunho_barreiras", {}),
                               total_blocos=sum(len(u["blocos"]) for u in material["unidades"]))
    perfis = request.form.getlist("perfis")
    escolhidas = set(request.form.getlist("barreiras"))
    for perfil in perfis:
        escolhidas.update(PERFIS.get(perfil, []))
    interesses = [i.strip() for i in request.form.get("interesses", "").split(",") if i.strip()]
    outra_barreira = request.form.get("outra_barreira", "").strip()
    correspondencias = corresponder_barreira(outra_barreira)
    escolhidas.update(correspondencias)
    contexto_motor = {
        "tipo_material": contexto["tipo"], "familiaridade": contexto["familiaridade"],
        "disciplina": contexto["disciplina"], "interesses": interesses, "perfis": perfis,
        "nivel_ensino": contexto["nivel"], "ano_ou_periodo": contexto["ano"],
        "objetivo_aprendizagem": contexto["objetivo"], "objetivo_origem": contexto["objetivo_origem"],
    }
    nome_provedor = request.form.get("provedor", "simulado")
    rascunho = {
        "perfis": perfis,
        "barreiras": sorted(escolhidas),
        "outra_barreira": outra_barreira,
        "interesses": request.form.get("interesses", "").strip(),
        "incluir_lacunas": request.form.get("incluir_lacunas") == "sim",
        "permitir_imagens": request.form.get("permitir_imagens") == "sim",
        "provedor": nome_provedor,
        "consentimento_ia": request.form.get("consentimento_ia") == "sim",
    }
    # Grava antes da chamada externa: uma falha, demora ou reinício não deve
    # obrigar o professor a selecionar tudo novamente.
    contexto["rascunho_barreiras"] = rascunho
    _gravar_json(pasta, "contexto.json", contexto)
    if nome_provedor != "simulado" and request.form.get("consentimento_ia") != "sim":
        flash("Confirme o envio do conteúdo ao provedor de IA escolhido.", "erro")
        return redirect(url_for("barreiras", trabalho_id=trabalho_id))
    try:
        provedor = None if nome_provedor == "simulado" else obter_provedor(nome_provedor)
        argumentos = {"incluir_lacunas": request.form.get("incluir_lacunas") == "sim"}
        if provedor is not None:
            argumentos["provedor"] = provedor
        contexto_motor["permitir_imagens"] = request.form.get("permitir_imagens") == "sim"
        resultado = executar(material, sorted(escolhidas), contexto_motor, **argumentos)
    except ErroProvedor as erro:
        flash(str(erro), "erro")
        return redirect(url_for("barreiras", trabalho_id=trabalho_id))
    except Exception:
        app.logger.exception("Falha inesperada ao gerar propostas", extra={"trabalho_id": trabalho_id})
        flash("A geração foi interrompida, mas suas escolhas foram preservadas. Tente novamente em alguns instantes ou escolha outro provedor.", "erro")
        return redirect(url_for("barreiras", trabalho_id=trabalho_id))
    material["mudancas"] = resultado["mudancas"]
    material["imagens_sugeridas"] = resultado.get("imagens", [])
    barreiras_interesse = {"baixo_interesse_na_tarefa", "dificuldade_de_conectar_o_conteudo_a_experiencias"}
    if not interesses:
        interesses_uso = "nao_informados"
    elif not escolhidas.intersection(barreiras_interesse):
        interesses_uso = "barreira_nao_selecionada"
    elif nome_provedor == "simulado":
        interesses_uso = "provedor_simulado"
    else:
        interesses_uso = "ativados"
    contexto.update({"barreiras": sorted(escolhidas), "perfis": perfis, "interesses": interesses,
                     "interesses_uso": interesses_uso, "outra_barreira": outra_barreira,
                     "outra_barreira_correspondencias": correspondencias,
                     "outra_barreira_status": "correspondida" if correspondencias else
                                              "sem_correspondencia" if outra_barreira else "nao_informada",
                     "provedor": nome_provedor,
                     "permitir_imagens": contexto_motor["permitir_imagens"],
                     "avisos": resultado["avisos"], "descartes": resultado["descartes"],
                     "descartes_imagens": resultado.get("descartes_imagens", []),
                     "regras_enviadas": resultado["regras_enviadas"], "status": "em_revisao"})
    contexto.pop("rascunho_barreiras", None)
    _gravar_json(pasta, "contexto.json", contexto)
    _gravar_json(pasta, "material.json", material)
    return redirect(url_for("revisao", trabalho_id=trabalho_id))


@app.post("/trabalhos/<trabalho_id>/imagens/<imagem_id>/gerar")
def gerar_imagem(trabalho_id, imagem_id):
    pasta = _pasta(trabalho_id)
    material = _ler_json(pasta, "material.json")
    sugestao = next((i for i in material.get("imagens_sugeridas", []) if i.get("id") == imagem_id), None)
    if sugestao is None:
        abort(404)
    if request.form.get("consentimento_imagem") != "sim":
        flash("Confirme o envio da descrição visual à OpenAI para gerar a imagem.", "erro")
        return redirect(url_for("revisao", trabalho_id=trabalho_id))
    prompt = request.form.get("prompt_imagem", sugestao.get("prompt", "")).strip()
    texto_alternativo = request.form.get("texto_alternativo", sugestao.get("texto_alternativo", "")).strip()
    if not prompt or not texto_alternativo:
        flash("Informe a descrição da imagem e o texto alternativo antes de gerar.", "erro")
        return redirect(url_for("revisao", trabalho_id=trabalho_id) + f"#imagem-{imagem_id}")
    try:
        caminho = pasta / f"imagem-{imagem_id}.png"
        temporario = pasta / f"imagem-{imagem_id}-nova.png"
        gerar_imagem_openai({**sugestao, "prompt": prompt}, temporario)
        temporario.replace(caminho)
    except ErroProvedor as erro:
        flash(str(erro), "erro")
        return redirect(url_for("revisao", trabalho_id=trabalho_id))
    sugestao.update({"arquivo": caminho.name, "status": "gerada_para_revisao",
                     "prompt": prompt, "texto_alternativo": texto_alternativo,
                     "geracoes": int(sugestao.get("geracoes", 0)) + 1})
    _gravar_json(pasta, "material.json", material)
    flash("Imagem gerada. Revise o conteúdo e o texto alternativo antes de utilizá-la.", "sucesso")
    return redirect(url_for("revisao", trabalho_id=trabalho_id) + f"#imagem-{imagem_id}")


@app.get("/trabalhos/<trabalho_id>/imagens/<imagem_id>")
def baixar_imagem(trabalho_id, imagem_id):
    pasta = _pasta(trabalho_id)
    material = _ler_json(pasta, "material.json")
    sugestao = next((i for i in material.get("imagens_sugeridas", []) if i.get("id") == imagem_id), None)
    if sugestao is None or not sugestao.get("arquivo"):
        abort(404)
    caminho = pasta / sugestao["arquivo"]
    if not caminho.is_file():
        abort(404)
    return send_file(caminho, as_attachment=request.args.get("baixar") == "sim",
                     download_name=f"apoio-visual-{imagem_id}.png")


@app.route("/trabalhos/<trabalho_id>/revisao", methods=["GET", "POST"])
def revisao(trabalho_id):
    pasta = _pasta(trabalho_id)
    contexto = _ler_json(pasta, "contexto.json")
    material = _ler_json(pasta, "material.json")
    blocos = {b["id"]: b for u in material["unidades"] for b in u["blocos"]}
    rubrica = carregar_rubrica() if _rubrica_ativa() else None
    if request.method == "GET":
        catalogo = {regra["id"]: regra for regra in carregar_regras()}
        return render_template("revisao.html", trabalho_id=trabalho_id, contexto=contexto,
                               material=material, blocos=blocos, rubrica=rubrica,
                               catalogo=catalogo, provedores=provedores_disponiveis(),
                               exportavel=contexto["formato"] in EXPORTAVEIS)
    validador = request.form.get("validado_por", "").strip()
    if not validador:
        flash("Informe quem validou as decisões.", "erro")
        return redirect(url_for("revisao", trabalho_id=trabalho_id))
    avaliacao_qualidade = None
    if rubrica:
        try:
            avaliacao_qualidade = ler_avaliacao(request.form, rubrica)
        except ValueError as erro:
            flash(str(erro), "erro")
            return redirect(url_for("revisao", trabalho_id=trabalho_id))
    for mudanca in material.get("mudancas", []):
        decisao = request.form.get(f"decisao_{mudanca['id']}", "pendente")
        if decisao not in ("aceita", "editada", "rejeitada"):
            decisao = "pendente"
        mudanca["decisao"] = decisao
        if decisao == "editada":
            texto = request.form.get(f"texto_{mudanca['id']}", "").strip()
            if texto:
                mudanca["depois"] = texto
        if decisao != "pendente":
            mudanca["validado_por"] = validador
            mudanca["data"] = date.today().isoformat()
    _gravar_json(pasta, "material.json", material)
    if avaliacao_qualidade:
        avaliacao_qualidade.update({"validado_por": validador, "data": date.today().isoformat()})
        contexto["avaliacao_qualidade"] = avaliacao_qualidade
        _gravar_json(pasta, "contexto.json", contexto)
        reprovadas = reprovacoes_criticas(avaliacao_qualidade)
        if reprovadas:
            flash("A exportação foi interrompida. Corrija ou rejeite as propostas que não preservam: " +
                  ", ".join(reprovadas) + ".", "erro")
            return redirect(url_for("revisao", trabalho_id=trabalho_id))
    if contexto["formato"] not in EXPORTAVEIS:
        flash(f"A revisão foi salva, mas a exportação {contexto['formato'].upper()} ainda não está implementada.", "erro")
        return redirect(url_for("revisao", trabalho_id=trabalho_id))
    formato_saida = contexto["formato"]
    if contexto["formato"] == "pdf":
        formato_saida = request.form.get("saida_pdf", "pdf")
        if formato_saida not in ("pdf", "docx"):
            formato_saida = "pdf"
    original = pasta / f"original.{contexto['formato']}"
    destino = pasta / f"adaptado.{formato_saida}"
    geradores = {"docx": gerar_docx, "html": gerar_html, "htm": gerar_html,
                 "pptx": gerar_pptx, "pdf": gerar_pdf}
    if contexto["formato"] == "pdf" and formato_saida == "docx":
        relatorio = gerar_docx_de_pdf(original, material, destino)
    else:
        relatorio = geradores[contexto["formato"]](original, material, destino)
    relatorio["verificacao_saida"] = verificar_saida(original, destino, material, formato_saida)
    if avaliacao_qualidade:
        relatorio["avaliacao_qualidade"] = avaliacao_qualidade
    _gravar_json(pasta, "relatorio.json", relatorio)
    contexto.update({"status": "exportado", "formato_saida": formato_saida})
    _gravar_json(pasta, "contexto.json", contexto)
    return redirect(url_for("resultado", trabalho_id=trabalho_id))


@app.get("/trabalhos/<trabalho_id>/resultado")
def resultado(trabalho_id):
    pasta = _pasta(trabalho_id)
    return render_template("resultado.html", trabalho_id=trabalho_id, contexto=_ler_json(pasta, "contexto.json"),
                           relatorio=_ler_json(pasta, "relatorio.json"))


@app.get("/trabalhos/<trabalho_id>/baixar/<tipo>")
def baixar(trabalho_id, tipo):
    pasta = _pasta(trabalho_id)
    contexto = _ler_json(pasta, "contexto.json")
    if tipo == "arquivo":
        formato_saida = contexto.get("formato_saida", contexto["formato"])
        caminho = pasta / f"adaptado.{formato_saida}"
        nome = f"{Path(contexto['arquivo_original']).stem}-adaptado.{formato_saida}"
    elif tipo == "relatorio":
        caminho, nome = pasta / "relatorio.json", "relatorio-classtilpass.json"
    else:
        abort(404)
    if not caminho.is_file():
        abort(404)
    return send_file(caminho, as_attachment=True, download_name=nome)


@app.post("/trabalhos/<trabalho_id>/finalizar")
def finalizar(trabalho_id):
    """Remove a cópia temporária após o navegador confirmar o salvamento local."""
    pasta = _pasta(trabalho_id)
    contexto = _ler_json(pasta, "contexto.json")
    if contexto.get("status") != "exportado":
        return jsonify(error="trabalho_nao_exportado"), 409
    shutil.rmtree(pasta)
    return jsonify(status="removido", trabalhoId=trabalho_id)


@app.get("/historico")
def historico():
    itens = []
    if TRABALHOS.exists():
        for pasta in TRABALHOS.iterdir():
            contexto = pasta / "contexto.json"
            if contexto.is_file():
                dados = json.loads(contexto.read_text(encoding="utf-8"))
                itens.append({"id": pasta.name, **dados})
    itens.sort(key=lambda item: item.get("criado_em", ""), reverse=True)
    return render_template("historico.html", itens=itens)


@app.errorhandler(413)
def arquivo_grande(_erro):
    return render_template("erro.html", mensagem="O arquivo excede o limite de 25 MB."), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
