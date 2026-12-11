"""Rubrica docente de qualidade pedagógica das adaptações."""
from pathlib import Path

import yaml


RAIZ = Path(__file__).resolve().parent
VALORES = {"atende", "parcial", "nao_atende", "nao_se_aplica"}


def carregar_rubrica(caminho=None):
    dados = yaml.safe_load(Path(caminho or RAIZ / "data" / "rubrica-qualidade.yaml").read_text(encoding="utf-8"))
    if not isinstance(dados, dict) or not dados.get("dimensoes"):
        raise ValueError("Rubrica de qualidade vazia ou inválida.")
    return dados


def ler_avaliacao(formulario, rubrica=None):
    rubrica = rubrica or carregar_rubrica()
    respostas = []
    ausentes = []
    for dimensao in rubrica["dimensoes"]:
        valor = formulario.get(f"qualidade_{dimensao['id']}")
        if valor not in VALORES:
            ausentes.append(dimensao["nome"])
            continue
        respostas.append({
            "id": dimensao["id"],
            "nome": dimensao["nome"],
            "valor": valor,
            "critica": bool(dimensao.get("critica")),
        })
    if ausentes:
        raise ValueError("Avalie todos os critérios da rubrica: " + ", ".join(ausentes) + ".")
    return {
        "versao": str(rubrica["versao"]),
        "fonte": rubrica["fonte"],
        "respostas": respostas,
    }


def reprovacoes_criticas(avaliacao):
    return [item["nome"] for item in avaliacao["respostas"] if item["critica"] and item["valor"] == "nao_atende"]
