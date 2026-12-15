"""Testes dos adaptadores de provedores sem chamadas externas."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from motor.provedores import ErroProvedor, _dividir_pedido, _entrada, _extrair_json, _falha_provedor, _limite_tokens_anthropic, _modelo_anthropic, _tempo_limite, obter_provedor, provedores_disponiveis


def test_extrai_json_puro_e_cercado():
    assert _extrair_json('{"mudancas":[]}') == {"mudancas": []}
    assert _extrair_json('```json\n{"mudancas":[]}\n```') == {"mudancas": []}
    assert _extrair_json('Aqui está:\n```json\n{"mudancas":[],"imagens":[]}\n```\nFim.') == {
        "mudancas": [], "imagens": []
    }
    assert _extrair_json('Resposta: {"mudancas":[],"imagens":[]} concluída.') == {
        "mudancas": [], "imagens": []
    }


def test_recusa_resposta_invalida():
    try:
        _extrair_json("não é JSON")
        assert False
    except ErroProvedor:
        pass


def test_recusa_json_truncado_sem_tentar_completar():
    try:
        _extrair_json('{"mudancas":[{"bloco_id":"b1"}')
        assert False
    except ErroProvedor:
        pass


def test_limite_de_entrada():
    try:
        _entrada({"texto": "x" * 200_001})
        assert False
    except ErroProvedor:
        pass


def test_disponibilidade_depende_das_variaveis():
    anterior_openai, anterior_anthropic = os.environ.pop("OPENAI_API_KEY", None), os.environ.pop("ANTHROPIC_API_KEY", None)
    try:
        assert provedores_disponiveis() == {"simulado": True, "openai": False, "anthropic": False}
        os.environ["OPENAI_API_KEY"] = "teste-seguro"
        assert provedores_disponiveis()["openai"] is True
    finally:
        if anterior_openai is not None: os.environ["OPENAI_API_KEY"] = anterior_openai
        else: os.environ.pop("OPENAI_API_KEY", None)
        if anterior_anthropic is not None: os.environ["ANTHROPIC_API_KEY"] = anterior_anthropic


def test_nao_entrega_provedor_sem_chave():
    anterior = os.environ.pop("ANTHROPIC_API_KEY", None)
    try:
        try: obter_provedor("anthropic"); assert False
        except ErroProvedor: pass
    finally:
        if anterior is not None: os.environ["ANTHROPIC_API_KEY"] = anterior


def test_tempo_do_provedor_e_limitado_para_caber_na_requisicao_web():
    with __import__("unittest.mock").mock.patch.dict(os.environ, {"CLASSTILPASS_PROVIDER_TIMEOUT_SECONDS": "500"}):
        assert _tempo_limite() == 90
    with __import__("unittest.mock").mock.patch.dict(os.environ, {"CLASSTILPASS_PROVIDER_TIMEOUT_SECONDS": "invalido"}):
        assert _tempo_limite() == 70


def test_limite_de_tokens_da_anthropic_e_configuravel_e_seguro():
    with __import__("unittest.mock").mock.patch.dict(os.environ, {"ANTHROPIC_MAX_TOKENS": "20000"}):
        assert _limite_tokens_anthropic() == 16000
    with __import__("unittest.mock").mock.patch.dict(os.environ, {"ANTHROPIC_MAX_TOKENS": "invalido"}):
        assert _limite_tokens_anthropic() == 8000


def test_material_grande_e_dividido_sem_perder_contexto_regras_ou_blocos():
    pedido = {
        "contexto": {"disciplina": "Português"},
        "regras": [{"id": "R-001"}],
        "blocos": [{"id": f"b{i}", "tipo": "paragrafo", "texto": "texto" * 20} for i in range(67)],
    }
    partes = _dividir_pedido(pedido)
    assert len(partes) == 14
    assert [bloco["id"] for parte in partes for bloco in parte["blocos"]] == [f"b{i}" for i in range(67)]
    assert all(parte["contexto"] == pedido["contexto"] and parte["regras"] == pedido["regras"] for parte in partes)


def test_bloco_longo_nao_e_partido_ao_meio():
    pedido = {"contexto": {}, "regras": [], "blocos": [{"id": "b1", "texto": "x" * 30_000}]}
    partes = _dividir_pedido(pedido)
    assert len(partes) == 1 and partes[0]["blocos"][0]["texto"] == "x" * 30_000


def test_anthropic_usa_modelo_de_baixa_latencia_apenas_em_materiais_grandes():
    with __import__("unittest.mock").mock.patch.dict(
        os.environ,
        {"ANTHROPIC_MODEL": "modelo-qualidade", "ANTHROPIC_LARGE_MODEL": "modelo-volume"},
    ):
        assert _modelo_anthropic(1) == "modelo-qualidade"
        assert _modelo_anthropic(2) == "modelo-volume"


def test_timeout_explica_que_as_escolhas_foram_preservadas():
    erro = _falha_provedor("Anthropic", TimeoutError("timed out"))
    assert "demorou" in str(erro) and "escolhas foram preservadas" in str(erro)


if __name__ == "__main__":
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
