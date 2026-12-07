"""Aplica mudanças aprovadas a uma cópia do PPTX original."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pptx import Presentation
from pptx.util import Pt

from geradores.comum import ErroGeracao, conferir_antes, item_auditoria, preparar, relatorio


def _formas(shapes):
    for forma in shapes:
        if forma.shape_type == 6:  # grupo
            yield from _formas(forma.shapes)
        else:
            yield forma


def _texto(forma):
    if not getattr(forma, "has_text_frame", False):
        return ""
    return "\n".join(p.text for p in forma.text_frame.paragraphs if p.text.strip())


def _reescrever(forma, texto):
    quadro = forma.text_frame
    paragrafos = list(quadro.paragraphs)
    primeiro = paragrafos[0]
    if primeiro.runs:
        primeiro.runs[0].text = texto
        for trecho in primeiro.runs[1:]:
            trecho.text = ""
    else:
        primeiro.add_run().text = texto
    for paragrafo in paragrafos[1:]:
        for trecho in paragrafo.runs:
            trecho.text = ""


def _copiar_estilo_textual(origem, destino):
    origem_runs = [r for p in origem.text_frame.paragraphs for r in p.runs]
    destino_run = destino.text_frame.paragraphs[0].runs[0]
    if not origem_runs:
        destino_run.font.size = Pt(18)
        return
    fonte = origem_runs[0].font
    destino_run.font.name = fonte.name
    destino_run.font.size = fonte.size
    destino_run.font.bold = fonte.bold
    destino_run.font.italic = fonte.italic


def _adicionar(slide, referencia, texto, deslocamento, altura_slide):
    espaco = max(int(referencia.height), int(Pt(36)))
    topo = referencia.top + referencia.height + deslocamento * espaco
    if topo + espaco > altura_slide:
        raise ErroGeracao("Não há espaço seguro para inserir o novo texto no slide sem sobreposição.")
    nova = slide.shapes.add_textbox(referencia.left, topo, referencia.width, espaco)
    nova.text_frame.text = texto
    _copiar_estilo_textual(referencia, nova)
    return nova


def gerar_pptx(original, material, destino):
    blocos, mudancas = preparar(material, "pptx")
    apresentacao = Presentation(original)
    localizacoes = {}
    for unidade in material["unidades"]:
        numero = unidade["numero"]
        if numero < 1 or numero > len(apresentacao.slides):
            raise ErroGeracao(f"Slide inexistente no arquivo original: {numero}")
        slide = apresentacao.slides[numero - 1]
        formas = {forma.shape_id: forma for forma in _formas(slide.shapes)}
        for bloco in unidade["blocos"]:
            forma_id = bloco.get("origem", {}).get("forma_id")
            if forma_id is not None:
                localizacoes[bloco["id"]] = (slide, formas.get(forma_id))

    aplicadas = []
    adicoes = Counter()
    avisos_layout = []
    for mudanca in mudancas:
        bloco = blocos[mudanca["bloco_id"]]
        slide, alvo = localizacoes.get(bloco["id"], (None, None))
        if alvo is None or not getattr(alvo, "has_text_frame", False):
            raise ErroGeracao(f"Forma textual PPTX não encontrada para o bloco {bloco['id']}.")
        if mudanca["operacao"] in ("remover", "reescrever"):
            conferir_antes(mudanca, _texto(alvo))
        if mudanca["operacao"] == "reescrever":
            _reescrever(alvo, mudanca["depois"])
            avisos_layout.append(f"{mudanca['id']}: confira quebras de linha e ajuste da caixa de texto.")
        elif mudanca["operacao"] == "adicionar":
            adicoes[bloco["id"]] += 1
            _adicionar(slide, alvo, mudanca["depois"], adicoes[bloco["id"]] - 1,
                       apresentacao.slide_height)
            avisos_layout.append(f"{mudanca['id']}: novo texto inserido abaixo da caixa original; confira o layout.")
        elif mudanca["operacao"] == "remover":
            alvo._element.getparent().remove(alvo._element)
        aplicadas.append(item_auditoria(mudanca))

    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    apresentacao.save(destino)
    resultado = relatorio(material, "pptx", destino, aplicadas)
    resultado["avisos_de_layout"] = avisos_layout
    return resultado


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original")
    parser.add_argument("material_json")
    parser.add_argument("saida")
    parser.add_argument("--relatorio")
    args = parser.parse_args(argv)
    material = json.loads(Path(args.material_json).read_text(encoding="utf-8"))
    try:
        resultado = gerar_pptx(args.original, material, args.saida)
    except ErroGeracao as erro:
        print("erro:", erro, file=sys.stderr)
        return 1
    texto = json.dumps(resultado, ensure_ascii=False, indent=2) + "\n"
    Path(args.relatorio).write_text(texto, encoding="utf-8") if args.relatorio else print(texto, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
