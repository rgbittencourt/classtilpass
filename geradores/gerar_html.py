"""Aplica mudanças aprovadas a uma cópia do HTML original."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bs4 import BeautifulSoup, NavigableString

from geradores.comum import ErroGeracao, conferir_antes, item_auditoria, preparar, relatorio


def _localizar(sopa, elemento_id):
    por_id = sopa.find(id=elemento_id)
    if por_id is not None:
        return por_id
    encontrado = re.fullmatch(r"([a-zA-Z][\w-]*):(\d+)", elemento_id or "")
    if encontrado:
        itens = sopa.find_all(encontrado.group(1))
        indice = int(encontrado.group(2)) - 1
        return itens[indice] if 0 <= indice < len(itens) else None
    return None


def _substituir_texto(elemento, texto):
    nos = [no for no in elemento.find_all(string=True)
           if no.parent and no.parent.name not in ("script", "style", "template")]
    if nos:
        nos[0].replace_with(NavigableString(texto))
        for no in nos[1:]:
            no.replace_with(NavigableString(""))
    else:
        elemento.append(NavigableString(texto))


def gerar_html(original, material, destino):
    blocos, mudancas = preparar(material, "html")
    texto_original = Path(original).read_text(encoding="utf-8")
    sopa = BeautifulSoup(texto_original, "html.parser")
    aplicadas = []
    for mudanca in mudancas:
        bloco = blocos[mudanca["bloco_id"]]
        localizador = bloco.get("origem", {}).get("elemento_id")
        alvo = _localizar(sopa, localizador)
        if alvo is None:
            raise ErroGeracao(f"Elemento HTML não encontrado para o bloco {bloco['id']}: {localizador}")
        if mudanca["operacao"] in ("remover", "reescrever"):
            conferir_antes(mudanca, alvo.get_text(" ", strip=True))
        if mudanca["operacao"] == "reescrever":
            _substituir_texto(alvo, mudanca["depois"])
        elif mudanca["operacao"] == "adicionar":
            novo = sopa.new_tag("p")
            novo.string = mudanca["depois"]
            novo["data-classtilpass-regra"] = mudanca["regra_id"]
            alvo.insert_after(novo)
        elif mudanca["operacao"] == "remover":
            alvo.decompose()
        aplicadas.append(item_auditoria(mudanca))
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(str(sopa), encoding="utf-8")
    return relatorio(material, "html", destino, aplicadas)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original")
    parser.add_argument("material_json")
    parser.add_argument("saida")
    parser.add_argument("--relatorio")
    args = parser.parse_args(argv)
    material = json.loads(Path(args.material_json).read_text(encoding="utf-8"))
    try:
        resultado = gerar_html(args.original, material, args.saida)
    except ErroGeracao as erro:
        print("erro:", erro, file=sys.stderr)
        return 1
    texto = json.dumps(resultado, ensure_ascii=False, indent=2) + "\n"
    Path(args.relatorio).write_text(texto, encoding="utf-8") if args.relatorio else print(texto, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
