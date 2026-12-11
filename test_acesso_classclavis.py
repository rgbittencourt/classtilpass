"""Testes do contrato de acesso do ClassTilpass com o ClassClavis."""
import io
import json

from acesso_classclavis import AcessoNegado, normalizar_api, trocar_concessao, verificar_sessao


class Response:
    def __init__(self, status, body):
        self.status = status
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return json.dumps(self.body).encode()


def opener_for(status, body):
    def opener(request, timeout=0):
        assert request.headers["Authorization"].startswith("Bearer ")
        assert request.headers["Accept"] == "application/json"
        assert request.headers["User-agent"].startswith("ClassTilpass/0.20.0 ")
        assert timeout == 10
        return Response(status, body)
    return opener


def test_recusa_api_classclavis_fora_da_lista():
    try:
        normalizar_api("https://exemplo.invalid/api/v1")
        raise AssertionError("deveria recusar")
    except AcessoNegado as error:
        assert str(error) == "invalid_classclavis_url"


def test_troca_concessao_exclusiva_do_classtilpass():
    result = trocar_concessao("http://127.0.0.1:8787/api/v1", "grant", opener_for(201, {
        "app": "classtilpass", "capabilities": ["app.launch"], "sessionToken": "session", "permanent": True
    }))
    assert result["sessionToken"] == "session" and result["permanent"] is True


def test_recusa_sessao_de_outro_aplicativo():
    try:
        verificar_sessao("http://localhost:8787/api/v1", "session", opener_for(200, {
            "valid": True, "app": "classauthor", "capabilities": ["app.launch"]
        }))
        raise AssertionError("deveria recusar")
    except AcessoNegado as error:
        assert str(error) == "classtilpass_session_denied"


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
