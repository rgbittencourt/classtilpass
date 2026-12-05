"""Testes do esquema e das conferências. Executar: python -m pytest modelo/ (ou python modelo/test_validar.py)."""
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


def test_exemplo_valido():
    assert erros(BASE) == []


def test_figura_nao_pode_ser_editavel():
    assert variante(lambda m: m["unidades"][0]["blocos"][1].update(editavel=True))


def test_campo_de_diagnostico_e_recusado():
    assert variante(lambda m: m.update(diagnostico="x"))


def test_mudanca_em_bloco_inexistente():
    assert variante(lambda m: m["mudancas"][0].update(bloco_id="b99"))


def test_mudanca_em_bloco_nao_editavel():
    assert variante(lambda m: m["mudancas"][1].update(bloco_id="b4"))


def test_decisao_sem_validador():
    assert variante(lambda m: m["mudancas"][0].pop("validado_por"))


def test_ocr_exige_confianca():
    assert variante(lambda m: m["unidades"][0]["blocos"][0].update(leitura="ocr"))


def test_regra_com_id_invalido():
    assert variante(lambda m: m["mudancas"][0].update(regra_id="R3"))


def test_bloco_repetido():
    def dup(m):
        m["unidades"][0]["blocos"].append(copy.deepcopy(m["unidades"][0]["blocos"][0]))
    assert variante(dup)


def test_origem_classauthor_recusada():
    assert variante(lambda m: m["origem"].update(tipo="classauthor"))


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
