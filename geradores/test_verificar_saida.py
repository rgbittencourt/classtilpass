"""Testes da conferência pós-geração."""
import tempfile
from pathlib import Path

from verificar_saida import verificar_saida


def _mudanca(identificador, operacao, antes, depois, decisao="aceita"):
    return {"id": identificador, "operacao": operacao, "antes": antes, "depois": depois,
            "decisao": decisao}


def test_confirma_reescrita_e_registra_hashes_distintos():
    with tempfile.TemporaryDirectory() as pasta:
        original = Path(pasta) / "original.html"
        saida = Path(pasta) / "adaptado.html"
        original.write_text("<p>Leia o problema.</p>", encoding="utf-8")
        saida.write_text("<p>Passo 1. Leia o problema.</p>", encoding="utf-8")
        material = {"mudancas": [_mudanca("m1", "reescrever", "Leia o problema.",
                                            "Passo 1. Leia o problema.")]}
        resultado = verificar_saida(original, saida, material, "html")
        assert resultado["status"] == "confirmada"
        assert len(resultado["hash_original_sha256"]) == 64
        assert resultado["hash_original_sha256"] != resultado["hash_saida_sha256"]
        assert not resultado["falhas"]


def test_sinaliza_texto_aprovado_ausente_sem_bloquear_a_criacao_do_relatorio():
    with tempfile.TemporaryDirectory() as pasta:
        original = Path(pasta) / "original.html"
        saida = Path(pasta) / "adaptado.html"
        original.write_text("<p>Leia.</p>", encoding="utf-8")
        saida.write_text("<p>Leia.</p>", encoding="utf-8")
        material = {"mudancas": [_mudanca("m1", "adicionar", "", "Confira o passo.")]}
        resultado = verificar_saida(original, saida, material, "html")
        assert resultado["status"] == "requer_conferencia"
        assert any("m1" in falha for falha in resultado["falhas"])


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
