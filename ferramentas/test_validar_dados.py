"""Testes de validar_dados.py com uma réplica enxuta dos dados reais. Executar: python ferramentas/test_validar_dados.py"""
import copy
from datetime import date
from pathlib import Path

import yaml

from validar_dados import chaves_bib, verificar

BIB = chaves_bib("""
@article{pashler2008,
}
@article{aslaksen2018,
}
@techreport{steinbrenner2020,
}
@article{hume2021ncaep,
}
@misc{afirm_vs_brief,
}
@misc{afirm_ta,
}
@article{moore2018,
}
@article{smith2022,
}
@article{gersten2009,
}
@article{lin2024,
}
@article{reber2018,
}
@misc{learnlm2025,
}
""")

D = date(2026, 12, 5)


def regra(i, **kw):
    base = {"id": i, "status": "rascunho", "nivel_evidencia": "moderado", "aplicabilidade": "indireta",
            "limitacoes": "texto", "ultima_revisao": D, "fontes": ["gersten2009"]}
    base.update(kw)
    return base


REGRAS = [
    regra("R-001", tipo="nao_aplicar", descricao="x", nivel_evidencia="sem_respaldo", aplicabilidade="direta", fontes=["pashler2008", "aslaksen2018"]),
    regra("R-002", eixo="acessibilidade", adaptacao="x", barreiras_sugeridas=["a"], nivel_evidencia="forte", fontes=["steinbrenner2020"]),
    regra("R-003", eixo="instrucao", adaptacao="x", barreiras_sugeridas=["a"], nivel_evidencia="forte", fontes=["steinbrenner2020"]),
    regra("R-004", eixo="instrucao", adaptacao="x", barreiras_sugeridas=["a"], fontes=["smith2022", "moore2018"]),
    regra("R-005", status="lacuna_registrada", tipo="lacuna", descricao="x", nivel_evidencia="lacuna", fontes=["moore2018"]),
    regra("R-008", eixo="instrucao", adaptacao="x", barreiras_sugeridas=["a"]),
    regra("R-009", eixo="instrucao", adaptacao="x", barreiras_sugeridas=["a"]),
    regra("R-012", eixo="contexto", adaptacao="x", barreiras_sugeridas=["a"], fontes=["lin2024", "reber2018", "learnlm2025"]),
]

TEORIAS = yaml.safe_load("""
teorias:
  - id: T-001
    fontes: [sweller2011]
    regras:
      - {id: R-009, relacao: x}
      - {id: R-003, relacao: x}
  - id: T-002
    fontes: [hidi2006]
    regras:
      - {id: R-012, relacao: x}
  - id: T-003
    fontes: [udl2023]
    regras:
      - {id: geral, relacao: x}
  - id: T-004
    fontes: [mayer2017multimedia]
    regras:
      - {id: R-002, relacao: x}
      - {id: R-008, relacao: x}
  - id: T-005
    fontes: [smith2022selfmanagement]
    regras:
      - {id: R-004, relacao: x}
lacunas_teoricas:
  - {regra: R-005}
fontes_teoricas: {sweller2011: {}, hidi2006: {}, udl2023: {}, mayer2017multimedia: {}, smith2022selfmanagement: {}}
""")


def com(alterar_regras=None, alterar_teorias=None):
    r, t = copy.deepcopy(REGRAS), copy.deepcopy(TEORIAS)
    if alterar_regras:
        alterar_regras(r)
    if alterar_teorias:
        alterar_teorias(t)
    return verificar(r, t, BIB)


def test_dados_consistentes():
    assert com() == []


def test_fonte_inexistente():
    assert com(lambda r: r[1]["fontes"].append("naoexiste2020"))


def test_regra_repetida():
    assert com(lambda r: r.append(copy.deepcopy(r[0])))


def test_nivel_invalido():
    assert com(lambda r: r[1].update(nivel_evidencia="otimo"))


def test_lacuna_com_nivel_errado():
    assert com(lambda r: r[4].update(nivel_evidencia="moderado"))


def test_adaptacao_sem_barreiras():
    assert com(lambda r: r[2].update(barreiras_sugeridas=[]))


def test_data_fora_do_formato():
    assert com(lambda r: r[2].update(ultima_revisao="05/12/2026"))


def test_teoria_aponta_regra_inexistente():
    assert com(alterar_teorias=lambda t: t["teorias"][0]["regras"].append({"id": "R-099", "relacao": "x"}))


def test_regra_sem_teoria_e_sem_lacuna():
    assert com(alterar_teorias=lambda t: t["teorias"][-1].update(regras=[]))


def test_lacuna_em_lista_dentro_de_texto():
    assert com(alterar_teorias=lambda t: t["lacunas_teoricas"].append({"regra": "R-005, R-011"}))


def test_fonte_de_teoria_inexistente():
    assert com(alterar_teorias=lambda t: t["teorias"][0]["fontes"].append("x"))


def test_m1_real_liga_regras_as_novas_teorias_e_corrige_efeito_matematico():
    raiz = Path(__file__).resolve().parents[1]
    teorias = yaml.safe_load((raiz / "data/teorias.yaml").read_text(encoding="utf-8"))
    regras = yaml.safe_load((raiz / "data/rules.yaml").read_text(encoding="utf-8"))
    ligacoes = {ligacao["id"] for teoria in teorias["teorias"] for ligacao in teoria.get("regras", [])}
    lacunas = {item["regra"] for item in teorias["lacunas_teoricas"]}
    assert {"R-002", "R-004", "R-008"} <= ligacoes
    assert not ({"R-002", "R-004", "R-008"} & lacunas)
    regra_matematica = next(regra for regra in regras if regra["id"] == "R-008")
    assert "0,54" in regra_matematica["limitacoes"]
    assert "7 estudos" in regra_matematica["limitacoes"]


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
