"""Testes do motor determinístico e do provedor simulado."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from motor.motor import carregar_regras, executar, selecionar_regras, validar_imagens, validar_resposta, versao_catalogo

BASE = json.loads((Path(__file__).parents[1] / "modelo/exemplos/atividade-fracoes.json").read_text(encoding="utf-8"))
REGRAS = carregar_regras()
CONTEXTO = {"tipo_material": "atividade", "familiaridade": "primeiro_contato", "disciplina": "Matemática", "interesses": [],
            "objetivo_aprendizagem": "Resolver frações sem alterar o raciocínio exigido.", "objetivo_origem": "informado"}


def resposta(propostas):
    return {"mudancas": propostas}


def proposta(**alteracoes):
    base = {"bloco_id": "b4", "operacao": "reescrever", "depois": "Passo 1. Leia. Passo 2. Calcule.",
            "regra_id": "R-003", "justificativa": "Organizar etapas.", "alertas": []}
    base.update(alteracoes)
    return base


def test_simulado_cria_mudanca_pendente():
    resultado = executar(BASE, ["dificuldade_de_sequenciar_etapas"], CONTEXTO)
    assert resultado["mudancas"] and resultado["mudancas"][0]["decisao"] == "pendente"


def test_bloco_nao_editavel_descartado():
    mudancas, erros = validar_resposta(resposta([proposta(bloco_id="b2")]), BASE, [next(r for r in REGRAS if r["id"] == "R-003")], versao_catalogo(REGRAS))
    assert not mudancas and "não editável" in erros[0]


def test_regra_nao_enviada_descartada():
    mudancas, erros = validar_resposta(resposta([proposta(regra_id="R-012")]), BASE, [next(r for r in REGRAS if r["id"] == "R-003")], versao_catalogo(REGRAS))
    assert not mudancas and "não enviada" in erros[0]


def test_json_invalido_nao_interrompe():
    mudancas, erros = validar_resposta("não é json", BASE, [], versao_catalogo(REGRAS))
    assert not mudancas and erros


def test_numeros_alterados_geram_alerta():
    mudancas, _ = validar_resposta(resposta([proposta(depois="Lia tinha 9/10 e entregou 5/6.")]), BASE, [next(r for r in REGRAS if r["id"] == "R-003")], versao_catalogo(REGRAS))
    assert any("números" in alerta for alerta in mudancas[0]["alertas"])


def test_lacunas_so_com_opcao_explicita():
    sem = selecionar_regras(REGRAS, [], CONTEXTO, False)
    com = selecionar_regras(REGRAS, [], CONTEXTO, True)
    assert not sem["lacunas"] and {r["id"] for r in com["lacunas"]} == {"R-005", "R-011", "R-013"}


def test_tres_familiaridades_produzem_andaimes_distintos():
    barreiras = ["dificuldade_de_sequenciar_etapas", "dificuldade_com_procedimentos_matematicos"]
    primeiro = {r["id"] for r in selecionar_regras(REGRAS, barreiras, {**CONTEXTO, "familiaridade": "primeiro_contato"})["adaptacoes"]}
    basico = {r["id"] for r in selecionar_regras(REGRAS, barreiras, {**CONTEXTO, "familiaridade": "conhecimentos_basicos"})["adaptacoes"]}
    dominio = {r["id"] for r in selecionar_regras(REGRAS, barreiras, {**CONTEXTO, "familiaridade": "dominio_principal"})["adaptacoes"]}
    assert "R-009" in primeiro and "R-009" not in basico
    assert "R-003" in basico and "R-003" not in dominio


def test_pedido_leva_objetivo_e_orientacao_de_familiaridade():
    capturado = {}
    executar(BASE, ["dificuldade_de_sequenciar_etapas"], CONTEXTO,
             provedor=lambda pedido: capturado.update(pedido) or {"mudancas": []})
    assert capturado["contexto"]["objetivo_aprendizagem"].startswith("Resolver frações")
    assert "passos completos" in capturado["contexto"]["orientacao_familiaridade"]


def test_pedido_leva_listas_do_que_fazer_e_nao_fazer():
    capturado = {}
    executar(BASE, ["dificuldade_de_sequenciar_etapas"], CONTEXTO,
             provedor=lambda pedido: capturado.update(pedido) or {"mudancas": [], "imagens": []})
    regra = next(r for r in capturado["regras"] if r["id"] == "R-015")
    assert regra["o_que_fazer"] and regra["o_que_nao_fazer"]


def test_prova_recebe_alerta_de_construto():
    prova = copy.deepcopy(BASE); prova["tipo"] = "prova"
    mudancas, _ = validar_resposta(resposta([proposta()]), prova, [next(r for r in REGRAS if r["id"] == "R-003")], versao_catalogo(REGRAS))
    assert any("construto" in alerta for alerta in mudancas[0]["alertas"])


def test_aviso_de_leitura_e_matematica():
    selecao = selecionar_regras(REGRAS, ["dificuldade_de_leitura", "dificuldade_com_problemas_de_texto"], CONTEXTO)
    assert {r["id"] for r in selecao["avisos"]} == {"R-007", "R-010"}


def test_resposta_ou_gabarito_e_descartado():
    mudancas, erros = validar_resposta(resposta([proposta(depois="A resposta é 1/4.")]), BASE, [next(r for r in REGRAS if r["id"] == "R-003")], versao_catalogo(REGRAS))
    assert not mudancas and "gabarito" in erros[0]


def test_pista_de_resolucao_e_descartada():
    mudancas, erros = validar_resposta(resposta([proposta(depois="Use a fórmula e primeiro calcule o total.")]), BASE,
                                         [next(r for r in REGRAS if r["id"] == "R-003")], versao_catalogo(REGRAS))
    assert not mudancas and "pista" in erros[0]


def test_imagem_so_e_enviada_com_permissao_explicita():
    barreiras = ["dificuldade_de_compreender_graficos"]
    sem = {r["id"] for r in selecionar_regras(REGRAS, barreiras, CONTEXTO)["adaptacoes"]}
    com = {r["id"] for r in selecionar_regras(REGRAS, barreiras, {**CONTEXTO, "permitir_imagens": True})["adaptacoes"]}
    assert "R-022" not in sem and "R-022" in com


def test_sugestao_de_imagem_exige_regra_bloco_e_texto_alternativo():
    regra = next(r for r in REGRAS if r["id"] == "R-022")
    resposta_imagem = {"imagens": [{"bloco_id": "b4", "regra_id": "R-022", "titulo": "Diagrama",
        "prompt": "Diagrama simples de uma barra dividida em quatro partes.",
        "texto_alternativo": "Barra dividida em quatro partes iguais.",
        "justificativa": "Apoiar a representação da fração.", "alertas": []}]}
    imagens, erros = validar_imagens(resposta_imagem, BASE, [regra])
    assert not erros and imagens[0]["status"] == "sugerida"
    assert any("não será inserida" in alerta for alerta in imagens[0]["alertas"])
    sem_regra, erros = validar_imagens(resposta_imagem, BASE, [])
    assert not sem_regra and erros


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
