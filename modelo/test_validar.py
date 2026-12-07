"""Testes do esquema e das conferências. Executar: python modelo/test_validar.py"""
import copy
import json
from pathlib import Path

from validar import erros

AQUI = Path(__file__).parent
BASE = json.loads((AQUI / "exemplos" / "atividade-fracoes.json").read_text(encoding="utf-8"))


def variante(alterar):
    m = copy.deepcopy(BASE)
    alterar(m)
    return erros(m)


def blocos(m):
    return m["unidades"][0]["blocos"]


def test_exemplo_valido():
    assert erros(BASE) == []


def test_figura_nao_pode_ser_editavel():
    assert variante(lambda m: blocos(m)[1].update(editavel=True))


def test_linha_de_resposta_nao_pode_ser_editavel():
    assert variante(lambda m: blocos(m)[4].update(editavel=True))


def test_questao_exige_numero():
    assert variante(lambda m: blocos(m)[2].pop("numero"))


def test_pai_inexistente():
    assert variante(lambda m: blocos(m)[3].update(pai="b99"))


def test_pai_que_nao_e_questao():
    assert variante(lambda m: blocos(m)[3].update(pai="b1"))


def test_campo_de_diagnostico_e_recusado():
    assert variante(lambda m: m.update(diagnostico="x"))


def test_mudanca_em_bloco_inexistente():
    assert variante(lambda m: m["mudancas"][0].update(bloco_id="b99"))


def test_mudanca_em_bloco_nao_editavel():
    assert variante(lambda m: m["mudancas"][1].update(bloco_id="b6"))


def test_decisao_sem_validador():
    assert variante(lambda m: m["mudancas"][0].pop("validado_por"))


def test_ocr_exige_confianca():
    assert variante(lambda m: blocos(m)[0].update(leitura="ocr"))


def test_regra_com_id_invalido():
    assert variante(lambda m: m["mudancas"][0].update(regra_id="R3"))


def test_regra_bem_formatada_mas_inexistente():
    achados = variante(lambda m: m["mudancas"][0].update(regra_id="R-999"))
    assert any("regra inexistente" in achado for achado in achados)


def test_bloco_repetido():
    assert variante(lambda m: blocos(m).append(copy.deepcopy(blocos(m)[0])))


def test_origem_classauthor_recusada():
    assert variante(lambda m: m["origem"].update(tipo="classauthor"))


def test_quatro_formatos_de_entrada_aceitos():
    for formato in ("pdf", "html", "pptx", "docx"):
        assert variante(lambda m, f=formato: m["origem"].update(tipo=f)) == []


def test_regra_de_acessibilidade_aceita():
    assert variante(lambda m: m["mudancas"][0].update(regra_id="A-001")) == []


def test_rodape_nao_pode_ser_editavel():
    assert variante(lambda m: blocos(m)[0].update(tipo="rodape", editavel=True))


def test_metadados_da_sugestao_aceitos():
    assert variante(lambda m: m["mudancas"][0].update(
        justificativa="Reduzir a carga extrínseca.",
        alertas=["Conferir se o objetivo foi preservado."],
    )) == []


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, f in list(globals().items()):
        if nome.startswith("test_"):
            try:
                f()
                print("ok  ", nome)
            except AssertionError:
                falhas += 1
                print("FALHA", nome)
    sys.exit(1 if falhas else 0)
