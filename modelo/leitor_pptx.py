"""Lê um PPTX e produz um material no modelo interno (ver material.schema.json).

Uso: python modelo/leitor_pptx.py slides.pptx --tipo aula --nivel superior --objetivo "..." [--saida material.json]
Requer: pip install python-pptx jsonschema

Cada slide vira uma unidade. Blocos: titulo (maior fonte, a partir de 24 pt, na parte de cima), paragrafo,
figura (texto = texto alternativo), tabela, rodape (parte de baixo do slide) e nota (notas do professor).
A ordem dos blocos segue a posição visual (linhas de 20 pt, depois da esquerda para a direita), não a ordem
de leitura do arquivo; a ordem do arquivo é o que o leitor de tela segue e é conferida à parte.

Limites conhecidos: gráficos e SmartArt não são lidos; texto dentro de imagens não é lido;
o título é inferido pelo tamanho da fonte, porque slides sem marcador de título não dizem qual texto é o título.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from pptx import Presentation

EMU_POR_PONTO = 12700
TITULO_MIN_PT = 24
RODAPE_A_PARTIR_DE = 0.9
LINHA_VISUAL_PT = 20
RE_NOME_DE_ARQUIVO = re.compile(r"\.(png|jpe?g|gif|bmp|tiff?|svg|webp|emf|wmf)$", re.IGNORECASE)


def _alt_util(alt):
    """Texto alternativo que descreve a figura: não vazio e não só o nome do arquivo (o PowerPoint e o python-pptx gravam o nome por padrão)."""
    alt = (alt or "").strip()
    return bool(alt) and not RE_NOME_DE_ARQUIVO.search(alt)


def _pontos(v):
    return round((v or 0) / EMU_POR_PONTO, 1)


def _formas(shapes):
    for sh in shapes:
        if sh.shape_type == 6:
            yield from _formas(sh.shapes)
        else:
            yield sh


def _itens_do_slide(slide, altura):
    itens = []
    for sh in _formas(slide.shapes):
        caixa = [_pontos(sh.left), _pontos(sh.top), _pontos((sh.left or 0) + (sh.width or 0)), _pontos((sh.top or 0) + (sh.height or 0))]
        if sh.shape_type == 13:
            alt = sh._element.xpath(".//p:cNvPr")[0].get("descr") or ""
            itens.append({"tipo": "figura", "texto": alt, "editavel": False, "caixa": caixa, "forma_id": sh.shape_id})
        elif getattr(sh, "has_table", False) and sh.has_table:
            linhas = [" | ".join(c.text.replace("\n", " / ") for c in r.cells) for r in sh.table.rows]
            itens.append({"tipo": "tabela", "texto": "\n".join(linhas), "editavel": False, "caixa": caixa, "forma_id": sh.shape_id})
        elif sh.has_text_frame and sh.text_frame.text.strip():
            runs = [r for p in sh.text_frame.paragraphs for r in p.runs]
            tamanhos = [r.font.size.pt for r in runs if r.font.size]
            itens.append({"tipo": "texto", "editavel": True, "caixa": caixa, "forma_id": sh.shape_id,
                          "texto": "\n".join(p.text for p in sh.text_frame.paragraphs if p.text.strip()),
                          "tam": max(tamanhos) if tamanhos else 0})
    corpo = [i for i in itens if i["tipo"] == "texto" and i["caixa"][1] < RODAPE_A_PARTIR_DE * altura]
    titulo = max(corpo, key=lambda i: i["tam"], default=None)
    if titulo is not None and titulo["tam"] < TITULO_MIN_PT:
        titulo = None
    for i in itens:
        if i["tipo"] == "texto":
            if i["caixa"][1] >= RODAPE_A_PARTIR_DE * altura:
                i["tipo"], i["editavel"] = "rodape", False
            elif i is titulo:
                i["tipo"] = "titulo"
            else:
                i["tipo"] = "paragrafo"
    itens.sort(key=lambda i: (round(i["caixa"][1] / LINHA_VISUAL_PT), i["caixa"][0]))
    return itens


def ler_pptx(caminho, tipo, nivel_ensino, objetivo, disciplina=None, ano_ou_periodo=None):
    prs = Presentation(caminho)
    altura = _pontos(prs.slide_height)
    unidades, contador = [], 0
    for num, slide in enumerate(prs.slides, 1):
        blocos = []

        def adiciona(tipo_b, texto, editavel, caixa=None, forma_id=None):
            nonlocal contador
            contador += 1
            b = {"id": f"b{contador}", "tipo": tipo_b, "ordem": len(blocos) + 1, "leitura": "texto_nativo", "editavel": editavel}
            if texto is not None:
                b["texto"] = texto
            if caixa or forma_id is not None:
                b["origem"] = {}
                if caixa:
                    b["origem"]["caixa"] = caixa
                if forma_id is not None:
                    b["origem"]["forma_id"] = forma_id
            blocos.append(b)

        for it in _itens_do_slide(slide, altura):
            adiciona(it["tipo"], it["texto"], it["editavel"], it["caixa"], it["forma_id"])
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            adiciona("nota", slide.notes_slide.notes_text_frame.text.strip(), True)
        unidades.append({"id": f"u{num}", "tipo": "slide", "numero": num, "blocos": blocos})
    material = {"versao_modelo": "0.2", "id": Path(caminho).stem,
                "origem": {"tipo": "pptx", "nome_arquivo": Path(caminho).name, "paginas": len(unidades)},
                "tipo": tipo, "nivel_ensino": nivel_ensino, "objetivo_aprendizagem": objetivo, "unidades": unidades}
    if disciplina:
        material["disciplina"] = disciplina
    if ano_ou_periodo:
        material["ano_ou_periodo"] = ano_ou_periodo
    return material


def diagnostico_do_arquivo(caminho):
    """Fatos sobre o arquivo que não dependem do que o professor quer mudar: título, ordem de leitura, fonte, texto alternativo."""
    prs = Presentation(caminho)
    altura = prs.slide_height
    tamanhos, sem_marcador, titulo_nao_e_o_primeiro, figuras, sem_alt = [], 0, 0, 0, 0
    for slide in prs.slides:
        formas = list(_formas(slide.shapes))
        if not any(sh.is_placeholder and "TITLE" in str(sh.placeholder_format.type) for sh in formas):
            sem_marcador += 1
        textos = [sh for sh in formas if sh.has_text_frame and sh.text_frame.text.strip()]
        for sh in textos:
            tamanhos += [r.font.size.pt for p in sh.text_frame.paragraphs for r in p.runs if r.font.size]
        corpo = [sh for sh in textos if (sh.top or 0) < RODAPE_A_PARTIR_DE * altura]
        if corpo:
            def maior(sh):
                t = [r.font.size.pt for p in sh.text_frame.paragraphs for r in p.runs if r.font.size]
                return max(t) if t else 0
            if textos[0] is not max(corpo, key=maior):
                titulo_nao_e_o_primeiro += 1
        for sh in formas:
            if sh.shape_type == 13:
                figuras += 1
                if not _alt_util(sh._element.xpath(".//p:cNvPr")[0].get("descr")):
                    sem_alt += 1
    n = len(tamanhos)
    return {"slides": len(prs.slides), "slides_sem_marcador_de_titulo": sem_marcador,
            "slides_em_que_o_titulo_nao_e_o_primeiro_na_ordem_de_leitura": titulo_nao_e_o_primeiro,
            "figuras": figuras, "figuras_sem_texto_alternativo_util": sem_alt,
            "trechos_com_tamanho_explicito": n,
            "pct_menor_que_18pt": round(100 * sum(1 for x in tamanhos if x < 18) / n) if n else None,
            "menor_fonte_pt": min(tamanhos) if tamanhos else None}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("pptx")
    p.add_argument("--tipo", required=True, choices=["aula", "atividade", "exercicios", "prova"])
    p.add_argument("--nivel", required=True, choices=["fundamental", "medio", "superior", "pos_graduacao", "outro"])
    p.add_argument("--objetivo", required=True)
    p.add_argument("--disciplina")
    p.add_argument("--ano")
    p.add_argument("--saida")
    a = p.parse_args(argv)
    material = ler_pptx(a.pptx, a.tipo, a.nivel, a.objetivo, a.disciplina, a.ano)
    texto = json.dumps(material, ensure_ascii=False, indent=2) + "\n"
    if a.saida:
        Path(a.saida).write_text(texto, encoding="utf-8")
    else:
        sys.stdout.write(texto)
    print(json.dumps(diagnostico_do_arquivo(a.pptx), ensure_ascii=False), file=sys.stderr)
    sys.path.insert(0, str(Path(__file__).parent))
    from validar import erros
    achados = erros(material)
    for e in achados:
        print("erro:", e, file=sys.stderr)
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
