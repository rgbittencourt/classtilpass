"""Valida um material do ClassTilpass contra o esquema e confere referências.

Uso: python modelo/validar.py modelo/exemplos/atividade-fracoes.json
Requer: pip install jsonschema
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

AQUI = Path(__file__).parent


def erros(material: dict) -> list[str]:
    esquema = json.loads((AQUI / "material.schema.json").read_text(encoding="utf-8"))
    achados = [
        f"{'/'.join(map(str, e.path)) or '(raiz)'}: {e.message}"
        for e in Draft202012Validator(esquema).iter_errors(material)
    ]
    if achados:
        return achados
    ids_blocos = [b["id"] for u in material["unidades"] for b in u["blocos"]]
    for repetido in sorted({i for i in ids_blocos if ids_blocos.count(i) > 1}):
        achados.append(f"id de bloco repetido: {repetido}")
    ids_unidades = [u["id"] for u in material["unidades"]]
    for repetido in sorted({i for i in ids_unidades if ids_unidades.count(i) > 1}):
        achados.append(f"id de unidade repetido: {repetido}")
    ids_mud = [m["id"] for m in material.get("mudancas", [])]
    for repetido in sorted({i for i in ids_mud if ids_mud.count(i) > 1}):
        achados.append(f"id de mudança repetido: {repetido}")
    por_id = {b["id"]: b for u in material["unidades"] for b in u["blocos"]}
    for m in material.get("mudancas", []):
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
