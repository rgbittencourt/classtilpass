"""Confere a consistência de data/rules.yaml, data/teorias.yaml e docs/evidence/sources.bib.

Uso (a partir da raiz do repositório): python ferramentas/validar_dados.py
Requer: pip install pyyaml
"""
import re
import sys
from datetime import date
from pathlib import Path

import yaml

NIVEIS = {"forte", "moderado", "preliminar", "pratica_normativa", "pratica_experiencial", "sem_respaldo", "lacuna"}
APLICAB = {"direta", "indireta"}
STATUS = {"rascunho", "lacuna_registrada"}
TIPOS = {"nao_aplicar", "aviso_ao_professor", "lacuna"}
ID_REGRA = re.compile(r"^R-[0-9]{3}$")
ID_TEORIA = re.compile(r"^T-[0-9]{3}$")


def chaves_bib(texto: str) -> set[str]:
    return set(re.findall(r"@\w+\{([^,\s]+),", texto))


def verificar(regras: list, teorias: dict, bib: set[str]) -> list[str]:
    erros: list[str] = []
    ids = [r.get("id") for r in regras]
    for i in sorted({x for x in ids if ids.count(x) > 1}):
        erros.append(f"regra repetida: {i}")
    por_id = {r.get("id"): r for r in regras}
    for r in regras:
        rid = r.get("id", "(sem id)")
        if not ID_REGRA.match(str(r.get("id", ""))):
            erros.append(f"{rid}: id fora do padrão R-000")
        if r.get("status") not in STATUS:
            erros.append(f"{rid}: status inválido: {r.get('status')}")
        if r.get("nivel_evidencia") not in NIVEIS:
            erros.append(f"{rid}: nivel_evidencia inválido: {r.get('nivel_evidencia')}")
        if r.get("aplicabilidade") not in APLICAB:
            erros.append(f"{rid}: aplicabilidade inválida: {r.get('aplicabilidade')}")
        if not str(r.get("limitacoes", "")).strip():
            erros.append(f"{rid}: sem limitacoes")
        rev = r.get("ultima_revisao")
        if not isinstance(rev, date):
            erros.append(f"{rid}: ultima_revisao ausente ou fora do formato AAAA-MM-DD")
        fontes = r.get("fontes")
        if not fontes:
            erros.append(f"{rid}: sem fontes")
        for f in fontes or []:
            if f not in bib:
                erros.append(f"{rid}: fonte inexistente em sources.bib: {f}")
        tipo = r.get("tipo")
        if tipo is not None and tipo not in TIPOS:
            erros.append(f"{rid}: tipo inválido: {tipo}")
        if "eixo" in r:
            if not str(r.get("adaptacao", "")).strip():
                erros.append(f"{rid}: regra de adaptação sem texto em adaptacao")
            if not r.get("barreiras_sugeridas"):
                erros.append(f"{rid}: regra de adaptação sem barreiras_sugeridas")
            if r.get("nivel_evidencia") == "pratica_experiencial" and not r.get("o_que_fazer"):
                erros.append(f"{rid}: regra de adaptação sem o_que_fazer")
            if r.get("nivel_evidencia") == "pratica_experiencial" and not r.get("o_que_nao_fazer"):
                erros.append(f"{rid}: regra de adaptação sem o_que_nao_fazer")
        elif tipo in TIPOS and not str(r.get("descricao", "")).strip():
            erros.append(f"{rid}: regra do tipo {tipo} sem descricao")
        if tipo == "lacuna" and r.get("nivel_evidencia") != "lacuna":
            erros.append(f"{rid}: tipo lacuna exige nivel_evidencia lacuna")
        if tipo == "nao_aplicar" and r.get("nivel_evidencia") != "sem_respaldo":
            erros.append(f"{rid}: tipo nao_aplicar exige nivel_evidencia sem_respaldo")
    ligadas: set[str] = set()
    tids = [t.get("id") for t in teorias.get("teorias", [])]
    for i in sorted({x for x in tids if tids.count(x) > 1}):
        erros.append(f"teoria repetida: {i}")
    fontes_t = teorias.get("fontes_teoricas", {})
    for t in teorias.get("teorias", []):
        tid = t.get("id", "(sem id)")
        if not ID_TEORIA.match(str(t.get("id", ""))):
            erros.append(f"{tid}: id fora do padrão T-000")
        for f in t.get("fontes", []):
            if f not in fontes_t:
                erros.append(f"{tid}: fonte inexistente em fontes_teoricas: {f}")
        for lig in t.get("regras", []):
            rid = lig.get("id")
            if rid != "geral" and rid not in por_id:
                erros.append(f"{tid}: aponta para regra inexistente: {rid}")
            else:
                ligadas.add(rid)
            if not str(lig.get("relacao", "")).strip():
                erros.append(f"{tid}/{rid}: ligação sem texto em relacao")
    lacunas: set[str] = set()
    for item in teorias.get("lacunas_teoricas", []):
        rid = str(item.get("regra", ""))
        if not ID_REGRA.match(rid):
            erros.append(f"lacunas_teoricas: valor de regra fora do padrão R-000: {rid!r} (um item por regra)")
        elif rid not in por_id:
            erros.append(f"lacunas_teoricas: regra inexistente: {rid}")
        else:
            lacunas.add(rid)
        if rid in ligadas:
            erros.append(f"{rid}: está em lacunas_teoricas e também ligada a uma teoria")
    for r in regras:
        if "eixo" in r and r["id"] not in ligadas and r["id"] not in lacunas:
            erros.append(f"{r['id']}: regra de adaptação sem teoria ligada e sem lacuna registrada")
    return erros


def main(raiz: str = ".") -> int:
    base = Path(raiz)
    regras = yaml.safe_load((base / "data/rules.yaml").read_text(encoding="utf-8"))
    teorias = yaml.safe_load((base / "data/teorias.yaml").read_text(encoding="utf-8"))
    bib = chaves_bib((base / "docs/evidence/sources.bib").read_text(encoding="utf-8"))
    erros = verificar(regras, teorias, bib)
    for e in erros:
        print("erro:", e)
    print("dados consistentes" if not erros else f"{len(erros)} erro(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
