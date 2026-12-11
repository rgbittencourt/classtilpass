"""Lê HTML estático, inclusive exportado pelo ClassAtelier, preservando referências aos elementos."""
import argparse
import json
import sys
from html.parser import HTMLParser
from pathlib import Path

BLOCOS = {"h1": "titulo", "h2": "titulo", "h3": "titulo", "h4": "titulo",
          "h5": "titulo", "h6": "titulo", "p": "paragrafo", "li": "lista",
          "td": "celula", "th": "celula", "figcaption": "paragrafo"}
OBJETIVO_PADRAO = "Preservar o objetivo e a intenção pedagógica identificados no próprio material."


class LeitorEstrutural(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocos = []
        self.pilha = []
        self.contagens = {}
        self.ignorar = 0
        self.objetivo = None
        self.aula_json = []
        self.em_aula_json = False

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        atributos = dict(attrs)
        if tag == "meta" and atributos.get("name", "").casefold() in {
                "learning-objective", "learning_objective", "objetivo-aprendizagem",
                "objetivo_aprendizagem"}:
            self.objetivo = (atributos.get("content") or "").strip() or self.objetivo
        for chave in ("data-learning-objective", "data-objetivo-aprendizagem"):
            if atributos.get(chave, "").strip():
                self.objetivo = atributos[chave].strip()
        if tag in ("script", "style", "template"):
            self.ignorar += 1
        if tag == "script" and atributos.get("id") == "aula-lesson":
            self.em_aula_json = True
        self.contagens[tag] = self.contagens.get(tag, 0) + 1
        elemento_id = atributos.get("id") or f"{tag}:{self.contagens[tag]}"
        if tag in BLOCOS or tag == "footer":
            self.pilha.append({"tag": tag, "elemento_id": elemento_id, "texto": []})
        if tag == "img":
            self.blocos.append({"tipo": "figura", "texto": atributos.get("alt", ""),
                                "editavel": False, "elemento_id": elemento_id})

    def handle_data(self, data):
        if self.em_aula_json:
            self.aula_json.append(data)
        if not self.ignorar and self.pilha:
            self.pilha[-1]["texto"].append(data)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in ("script", "style", "template"):
            self.ignorar = max(0, self.ignorar - 1)
        if tag == "script" and self.em_aula_json:
            self.em_aula_json = False
        if self.pilha and self.pilha[-1]["tag"] == tag:
            item = self.pilha.pop()
            texto = " ".join("".join(item["texto"]).split())
            if texto:
                tipo = "rodape" if tag == "footer" else BLOCOS[tag]
                self.blocos.append({"tipo": tipo, "texto": texto,
                                    "editavel": tipo not in ("rodape",),
                                    "elemento_id": item["elemento_id"]})


def _objetivo_do_projeto_classatelier(leitor):
    """Lê metadados pedagógicos do JSON incorporado, sem executar o HTML."""
    if not leitor.aula_json:
        return None
    try:
        projeto = json.loads("".join(leitor.aula_json))
    except (json.JSONDecodeError, TypeError):
        return None
    meta = projeto.get("meta", {}) if isinstance(projeto, dict) else {}
    for chave in ("learningObjective", "learning_objective", "objetivo", "objetivoAprendizagem", "objetivo_aprendizagem"):
        valor = meta.get(chave) if isinstance(meta, dict) else None
        if isinstance(valor, str) and valor.strip():
            return valor.strip()
        if isinstance(valor, list):
            itens = [str(item).strip() for item in valor if str(item).strip()]
            if itens:
                return "; ".join(itens)
    return None


def ler_html(caminho, tipo, nivel_ensino, objetivo, disciplina=None, ano_ou_periodo=None, classatelier=False):
    leitor = LeitorEstrutural()
    leitor.feed(Path(caminho).read_text(encoding="utf-8"))
    blocos = []
    for ordem, item in enumerate(leitor.blocos, 1):
        bloco = {"id": f"b{ordem}", "tipo": item["tipo"], "ordem": ordem,
                 "leitura": "texto_nativo", "editavel": item["editavel"],
                 "origem": {"elemento_id": item["elemento_id"]}}
        if item["texto"]:
            bloco["texto"] = item["texto"]
        blocos.append(bloco)
    origem = {"tipo": "html", "nome_arquivo": Path(caminho).name}
    if classatelier:
        origem["aplicativo_origem"] = "classatelier"
    objetivo_resolvido = (objetivo or "").strip()
    if not objetivo_resolvido and classatelier:
        objetivo_resolvido = leitor.objetivo or _objetivo_do_projeto_classatelier(leitor) or ""
    objetivo_resolvido = objetivo_resolvido or OBJETIVO_PADRAO
    material = {"versao_modelo": "0.2", "id": Path(caminho).stem, "origem": origem,
                "tipo": tipo, "nivel_ensino": nivel_ensino, "objetivo_aprendizagem": objetivo_resolvido,
                "unidades": [{"id": "u1", "tipo": "documento", "numero": 1, "blocos": blocos}]}
    if disciplina:
        material["disciplina"] = disciplina
    if ano_ou_periodo:
        material["ano_ou_periodo"] = ano_ou_periodo
    return material


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html")
    parser.add_argument("--tipo", required=True, choices=["aula", "atividade", "exercicios", "prova"])
    parser.add_argument("--nivel", required=True, choices=["fundamental", "medio", "superior", "pos_graduacao", "outro"])
    parser.add_argument("--objetivo", required=True)
    parser.add_argument("--disciplina")
    parser.add_argument("--ano")
    parser.add_argument("--classatelier", action="store_true")
    parser.add_argument("--saida")
    args = parser.parse_args(argv)
    material = ler_html(args.html, args.tipo, args.nivel, args.objetivo, args.disciplina, args.ano, args.classatelier)
    texto = json.dumps(material, ensure_ascii=False, indent=2) + "\n"
    Path(args.saida).write_text(texto, encoding="utf-8") if args.saida else sys.stdout.write(texto)
    from validar import erros
    achados = erros(material)
    for erro in achados:
        print("erro:", erro, file=sys.stderr)
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
