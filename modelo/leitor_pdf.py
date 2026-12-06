"""Lê um PDF com texto selecionável e produz um material no modelo interno (ver material.schema.json).

Uso: python modelo/leitor_pdf.py arquivo.pdf --tipo prova --nivel fundamental --objetivo "..." [--saida material.json]
Requer: pip install pdfplumber jsonschema

Limites conhecidos: não faz OCR (PDF digitalizado não é lido); fórmulas não são separadas do texto;
colunas múltiplas não são tratadas; a ordem de leitura vem da posição vertical na página.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import pdfplumber

RE_QUESTAO = re.compile(r"^Quest[ãa]o\s+(\d+)\s*\(([\d.,]+)\)")
RE_SUBITEM = re.compile(r"^[a-z]\)\s")
RE_OPCAO = re.compile(r"^\(\s*[A-Za-z]?\s*\)")
RE_LINHA = re.compile(r"^_{8,}$")
TOL_LINHA = 3
RECUO = 15
RECUO_TITULO = 40


def _caixa(l):
    return [round(l["x0"], 1), round(l["top"], 1), round(l["x1"], 1), round(l["bottom"], 1)]


def _linhas(palavras):
    palavras = sorted(palavras, key=lambda w: (round(w["top"]), w["x0"]))
    grupos, atual = [], []
    for w in palavras:
        if atual and abs(w["top"] - atual[-1]["top"]) > TOL_LINHA:
            grupos.append(atual)
            atual = []
        atual.append(w)
    if atual:
        grupos.append(atual)
    linhas = []
    for g in grupos:
        g.sort(key=lambda w: w["x0"])
        linhas.append({
            "texto": " ".join(w["text"] for w in g),
            "x0": min(w["x0"] for w in g), "x1": max(w["x1"] for w in g),
            "top": min(w["top"] for w in g), "bottom": max(w["bottom"] for w in g),
            "size": max(w["size"] for w in g),
            "negrito": any("bold" in w["fontname"].lower() for w in g),
        })
    return linhas


def _itens_da_pagina(pg):
    itens = []
    tabelas = pg.find_tables()
    caixas = [t.bbox for t in tabelas]

    def dentro(w):
        return any(b[0] - 1 <= w["x0"] and w["x1"] <= b[2] + 1 and b[1] - 1 <= w["top"] and w["bottom"] <= b[3] + 1 for b in caixas)

    for t in tabelas:
        linhas_t = [" | ".join((c or "").replace("\n", " / ") for c in row) for row in t.extract()]
        itens.append({"top": t.bbox[1], "tipo": "tabela", "texto": "\n".join(linhas_t),
                      "caixa": [round(x, 1) for x in t.bbox], "editavel": False})
    for im in pg.images:
        itens.append({"top": im["top"], "tipo": "figura", "editavel": False,
                      "caixa": [round(im[k], 1) for k in ("x0", "top", "x1", "bottom")]})
    palavras = [w for w in pg.extract_words(extra_attrs=["size", "fontname"]) if not dentro(w)]
    linhas = _linhas(palavras)
    base = min((l["x0"] for l in linhas), default=0)
    par = None

    def fecha():
        nonlocal par
        if par:
            par["caixa"] = [round(par.pop("x0"), 1), round(par["top"], 1), round(par.pop("x1"), 1), round(par.pop("bottom"), 1)]
            par.pop("ultimo")
            itens.append(par)
            par = None

    for l in linhas:
        t = l["texto"].strip()
        m = RE_QUESTAO.match(t)
        if m:
            fecha()
            itens.append({"top": l["top"], "tipo": "questao", "texto": t, "editavel": True, "caixa": _caixa(l),
                          "numero": m.group(1), "pontos": float(m.group(2).replace(",", "."))})
        elif RE_LINHA.match(t):
            fecha()
            itens.append({"top": l["top"], "tipo": "linha_resposta", "editavel": False, "caixa": _caixa(l)})
        elif RE_SUBITEM.match(t):
            fecha()
            itens.append({"top": l["top"], "tipo": "subitem", "texto": t, "editavel": True, "caixa": _caixa(l)})
        elif RE_OPCAO.match(t):
            fecha()
            itens.append({"top": l["top"], "tipo": "opcao", "texto": t, "editavel": True, "caixa": _caixa(l)})
        elif (l["negrito"] and l["size"] >= 14) or (l["x0"] > base + RECUO_TITULO and len(t) < 60 and not t.endswith((".", ":", "!", "?"))):
            fecha()
            itens.append({"top": l["top"], "tipo": "titulo", "texto": t, "editavel": True, "caixa": _caixa(l)})
        elif par is None or l["x0"] > base + RECUO or (l["top"] - par["ultimo"]) > l["size"] * 2.0:
            fecha()
            par = {"top": l["top"], "tipo": "paragrafo", "texto": t, "editavel": True, "ultimo": l["top"],
                   "x0": l["x0"], "x1": l["x1"], "bottom": l["bottom"]}
        else:
            par["texto"] += " " + t
            par["ultimo"] = l["top"]
            par["x1"] = max(par["x1"], l["x1"])
            par["bottom"] = l["bottom"]
    fecha()
    itens.sort(key=lambda i: i["top"])
    return itens, base


def ler_pdf(caminho, tipo, nivel_ensino, objetivo, disciplina=None, ano_ou_periodo=None):
    unidades, contador, pai = [], 0, None
    with pdfplumber.open(caminho) as pdf:
        for num, pg in enumerate(pdf.pages, 1):
            itens, base = _itens_da_pagina(pg)
            blocos = []
            for ordem, it in enumerate(itens, 1):
                contador += 1
                b = {"id": f"b{contador}", "tipo": it["tipo"], "ordem": ordem, "leitura": "texto_nativo", "editavel": it["editavel"]}
                if "texto" in it:
                    b["texto"] = it["texto"]
                b["origem"] = {"caixa": it["caixa"]}
                if it["tipo"] == "questao":
                    b["numero"], b["pontos"], pai = it["numero"], it["pontos"], b["id"]
                elif it["tipo"] in ("subitem", "opcao", "linha_resposta") and pai:
                    b["pai"] = pai
                elif it["tipo"] == "tabela" and pai and num > 1:
                    b["pai"] = pai
                elif it["tipo"] == "paragrafo":
                    if it["caixa"][0] > base + RECUO or it["texto"].startswith("--"):
                        pai = None
                    elif pai:
                        b["pai"] = pai
                blocos.append(b)
            unidades.append({"id": f"u{num}", "tipo": "pagina", "numero": num, "blocos": blocos})
        paginas = len(pdf.pages)
    material = {"versao_modelo": "0.2", "id": Path(caminho).stem, "origem": {"tipo": "pdf", "nome_arquivo": Path(caminho).name, "paginas": paginas},
                "tipo": tipo, "nivel_ensino": nivel_ensino, "objetivo_aprendizagem": objetivo, "unidades": unidades}
    if disciplina:
        material["disciplina"] = disciplina
    if ano_ou_periodo:
        material["ano_ou_periodo"] = ano_ou_periodo
    return material


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("pdf")
    p.add_argument("--tipo", required=True, choices=["aula", "atividade", "exercicios", "prova"])
    p.add_argument("--nivel", required=True, choices=["fundamental", "medio", "superior", "pos_graduacao", "outro"])
    p.add_argument("--objetivo", required=True)
    p.add_argument("--disciplina")
    p.add_argument("--ano")
    p.add_argument("--saida")
    a = p.parse_args(argv)
    material = ler_pdf(a.pdf, a.tipo, a.nivel, a.objetivo, a.disciplina, a.ano)
    texto = json.dumps(material, ensure_ascii=False, indent=2) + "\n"
    if a.saida:
        Path(a.saida).write_text(texto, encoding="utf-8")
    else:
        sys.stdout.write(texto)
    sys.path.insert(0, str(Path(__file__).parent))
    from validar import erros
    achados = erros(material)
    for e in achados:
        print("erro:", e, file=sys.stderr)
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
