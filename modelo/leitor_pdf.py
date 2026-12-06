"""Lê um PDF com texto selecionável e produz um material no modelo interno (ver material.schema.json).

Uso: python modelo/leitor_pdf.py arquivo.pdf --tipo aula --nivel superior --objetivo "..." [--saida material.json]
Requer: pip install pdfplumber jsonschema

Indicado para documentos (aulas, provas, listas). Para slides, use o PPTX (leitor_pptx.py): em PDF de slides
as colunas se misturam e caixas decorativas viram "tabelas".

Limites conhecidos: não faz OCR (PDF digitalizado não é lido); fórmulas são reconhecidas só por símbolos
matemáticos na linha; colunas múltiplas não são tratadas; a ordem de leitura vem da posição vertical;
títulos são só linhas de fonte maior que o corpo ou em negrito a partir de 14 pt.
"""
import argparse
import collections
import json
import re
import statistics
import sys
from pathlib import Path

import pdfplumber

RE_QUESTAO = re.compile(r"^Quest[ãa]o\s+(\d+)\s*\(([\d.,]+)\)")
RE_SUBITEM = re.compile(r"^[a-z]\)\s")
RE_OPCAO = re.compile(r"^\(\s*[A-Za-z]?\s*\)")
RE_LINHA = re.compile(r"^_{8,}$")
SIMBOLOS_MATEMATICOS = set("≈=⋅×÷±∑∫√≤≥≠")
TOL_LINHA = 3
RECUO = 15
FRACAO_MAXIMA_DE_TABELA = 0.6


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
            "size": statistics.median(w["size"] for w in g),
            "negrito": any("bold" in w["fontname"].lower() for w in g),
        })
    return linhas


def _parece_formula(t):
    palavras = t.split()
    if len(t) > 90 or len(palavras) > 14 or "http" in t or not any(c in SIMBOLOS_MATEMATICOS for c in t):
        return False
    longas = sum(1 for p in palavras if sum(c.isalpha() for c in p) >= 4)
    return longas / len(palavras) < 0.25


def _itens_da_pagina(pg):
    itens = []
    area = pg.width * pg.height
    tabelas = [t for t in pg.find_tables()
               if (t.bbox[2] - t.bbox[0]) * (t.bbox[3] - t.bbox[1]) < FRACAO_MAXIMA_DE_TABELA * area]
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
    base = collections.Counter(round(l["x0"]) for l in linhas).most_common(1)[0][0] if linhas else 0
    corpo = collections.Counter(round(l["size"], 1) for l in linhas).most_common(1)[0][0] if linhas else 0
    par = None
    x_ant = None
    ult_titulo = None

    def fecha():
        nonlocal par
        if par:
            par["caixa"] = [round(par.pop("x0"), 1), round(par["top"], 1), round(par.pop("x1"), 1), round(par.pop("bottom"), 1)]
            par.pop("ultimo")
            itens.append(par)
            par = None

    for l in linhas:
        t = l["texto"].strip()
        ant = l["x0"] if x_ant is None else x_ant
        m = RE_QUESTAO.match(t)
        eh_titulo = (l["negrito"] and l["size"] >= 14) or l["size"] >= corpo * 1.15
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
        elif _parece_formula(t):
            fecha()
            itens.append({"top": l["top"], "tipo": "formula", "texto": t, "editavel": False, "caixa": _caixa(l)})
        elif eh_titulo:
            fecha()
            if (ult_titulo is not None and itens and itens[-1] is ult_titulo and abs(ult_titulo["_size"] - l["size"]) < 0.5
                    and l["top"] - ult_titulo["_bottom"] < l["size"] * 0.8):
                ult_titulo["texto"] += " " + t
                ult_titulo["_bottom"] = l["bottom"]
                ult_titulo["caixa"][2] = max(ult_titulo["caixa"][2], round(l["x1"], 1))
                ult_titulo["caixa"][3] = round(l["bottom"], 1)
            else:
                ult_titulo = {"top": l["top"], "tipo": "titulo", "texto": t, "editavel": True, "caixa": _caixa(l),
                              "_size": l["size"], "_bottom": l["bottom"]}
                itens.append(ult_titulo)
        elif par is None or l["x0"] > ant + RECUO or (l["top"] - par["ultimo"]) > l["size"] * 1.8:
            fecha()
            par = {"top": l["top"], "tipo": "paragrafo", "texto": t, "editavel": True, "ultimo": l["top"],
                   "x0": l["x0"], "x1": l["x1"], "bottom": l["bottom"]}
        else:
            par["texto"] += " " + t
            par["ultimo"] = l["top"]
            par["x1"] = max(par["x1"], l["x1"])
            par["bottom"] = l["bottom"]
        x_ant = l["x0"]
    fecha()
    for i in itens:
        i.pop("_size", None)
        i.pop("_bottom", None)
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
    material = {"versao_modelo": "0.2", "id": Path(caminho).stem,
                "origem": {"tipo": "pdf", "nome_arquivo": Path(caminho).name, "paginas": paginas},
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
