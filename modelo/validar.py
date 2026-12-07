"""Valida um material do ClassTilpass contra o esquema e confere referências.

Uso: python modelo/validar.py modelo/exemplos/atividade-fracoes.json
Requer: pip install jsonschema
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
import yaml

AQUI = Path(__file__).parent


def _ids_de_regra():
    raiz = AQUI.parent
    regras = yaml.safe_load((raiz / "data" / "rules.yaml").read_text(encoding="utf-8"))
    arquivo = yaml.safe_load((raiz / "data" / "regras-arquivo.yaml").read_text(encoding="utf-8"))
    return {regra["id"] for regra in regras + arquivo}


def _repetidos(ids):
    return sorted({i for i in ids if ids.count(i) > 1})


def erros(material: dict) -> list[str]:
    esquema = json.loads((AQUI / "material.schema.json").read_text(encoding="utf-8"))
    achados = [
        f"{'/'.join(map(str, e.path)) or '(raiz)'}: {e.message}"
        for e in Draft202012Validator(esquema).iter_errors(material)
    ]
    if achados:
        return achados
    blocos = [b for u in material["unidades"] for b in u["blocos"]]
    for rotulo, ids in (("bloco", [b["id"] for b in blocos]),
                        ("unidade", [u["id"] for u in material["unidades"]]),
                        ("mudança", [m["id"] for m in material.get("mudancas", [])])):
        for repetido in _repetidos(ids):
            achados.append(f"id de {rotulo} repetido: {repetido}")
    por_id = {b["id"]: b for b in blocos}
    regras_existentes = _ids_de_regra()
    for b in blocos:
        pai = b.get("pai")
        if pai is not None:
            if pai not in por_id:
                achados.append(f"bloco {b['id']} aponta para pai inexistente: {pai}")
            elif por_id[pai]["tipo"] != "questao":
                achados.append(f"bloco {b['id']} tem pai que não é questão: {pai}")
    for m in material.get("mudancas", []):
        if m["regra_id"] not in regras_existentes:
            achados.append(f"mudança {m['id']} usa regra inexistente: {m['regra_id']}")
        bloco = por_id.get(m["bloco_id"])
        if bloco is None:
            achados.append(f"mudança {m['id']} aponta para bloco inexistente: {m['bloco_id']}")
        elif not bloco["editavel"]:
            achados.append(f"mudança {m['id']} altera bloco não editável: {m['bloco_id']}")
    return achados


def main(caminho: str) -> int:
    material = json.loads(Path(caminho).read_text(encoding="utf-8"))
    achados = erros(material)
    for a in achados:
        print("erro:", a)
    print("válido" if not achados else f"{len(achados)} erro(s)")
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
