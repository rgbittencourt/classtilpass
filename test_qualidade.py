"""Testes da rubrica docente de qualidade pedagógica."""
from qualidade import carregar_rubrica, ler_avaliacao, reprovacoes_criticas


def _formulario(valor="atende"):
    return {f"qualidade_{item['id']}": valor for item in carregar_rubrica()["dimensoes"]}


def test_rubrica_contem_as_dez_dimensoes_do_artigo_em_linguagem_propria():
    rubrica = carregar_rubrica()
    assert len(rubrica["dimensoes"]) == 10
    assert {item["id"] for item in rubrica["dimensoes"]} >= {"fidelidade", "cobertura", "objetivos"}


def test_avaliacao_completa_e_aceita_e_registra_versao():
    avaliacao = ler_avaliacao(_formulario())
    assert len(avaliacao["respostas"]) == 10
    assert avaliacao["fonte"] == "learnlm2025"
    assert not reprovacoes_criticas(avaliacao)


def test_criterio_critico_reprovado_impede_liberacao():
    formulario = _formulario()
    formulario["qualidade_fidelidade"] = "nao_atende"
    assert reprovacoes_criticas(ler_avaliacao(formulario)) == ["Fidelidade e exatidão"]


def test_avaliacao_incompleta_e_recusada():
    formulario = _formulario()
    formulario.pop("qualidade_cobertura")
    try:
        ler_avaliacao(formulario)
        assert False, "deveria recusar formulário incompleto"
    except ValueError as erro:
        assert "Cobertura" in str(erro)


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
