"""Motor determinístico de sugestões do ClassTilpass."""
import json
import re
from pathlib import Path

import yaml

TIPOS_EDITAVEIS = {"titulo", "paragrafo", "questao", "subitem", "opcao", "alternativa", "lista", "nota", "celula"}
RE_NUMERO = re.compile(r"(?<!\w)[+-]?(?:\d+[.,]?\d*|\d*[.,]\d+)(?!\w)")
PADROES_RESPOSTA = re.compile(r"\b(?:a resposta|o resultado|gabarito)\s+(?:é|:)", re.IGNORECASE)
RAIZ = Path(__file__).resolve().parents[1]
FAMILIARIDADES = {
    "iniciante": "primeiro_contato", "intermediaria": "conhecimentos_basicos", "avancada": "dominio_principal",
    "primeiro_contato": "primeiro_contato", "conhecimentos_basicos": "conhecimentos_basicos",
    "dominio_principal": "dominio_principal",
}
ORIENTACOES_FAMILIARIDADE = {
    "primeiro_contato": "Use apoios explícitos, vocabulário acessível e passos completos; não reduza o objetivo nem a complexidade conceitual.",
    "conhecimentos_basicos": "Use apoios concisos e parcialmente retirados; evite exemplo completamente resolvido e preserve o desafio adequado.",
    "dominio_principal": "Não acrescente andaimes introdutórios; preserve autonomia, precisão e desafio, intervindo apenas na barreira selecionada.",
}


def carregar_regras(caminho=None):
    return yaml.safe_load(Path(caminho or RAIZ / "data" / "rules.yaml").read_text(encoding="utf-8"))


def versao_catalogo(regras):
    return max(str(regra["ultima_revisao"]) for regra in regras)


def selecionar_regras(regras, barreiras, contexto, incluir_lacunas=False):
    barreiras = set(barreiras)
    adaptacoes, lacunas, restricoes, avisos = [], [], [], []
    familiaridade = FAMILIARIDADES.get(contexto.get("familiaridade"), "primeiro_contato")
    tipo_material = contexto.get("tipo_material")
    disciplina = contexto.get("disciplina", "").casefold()
    interesses = contexto.get("interesses", [])
    termos = " ".join(barreiras | set(contexto.get("perfis", []))).casefold()
    for regra in regras:
        rid, tipo = regra["id"], regra.get("tipo")
        if tipo == "nao_aplicar":
            restricoes.append(regra)
            continue
        if tipo == "aviso_ao_professor":
            if rid == "R-007" and any(t in termos for t in ("leitura", "texto", "dislexia")):
                avisos.append(regra)
            if rid == "R-010" and any(t in termos for t in ("matem", "quant", "discalcul", "problema")):
                avisos.append(regra)
            continue
        if tipo == "lacuna":
            if incluir_lacunas:
                lacunas.append(regra)
            continue
        if not barreiras.intersection(regra.get("barreiras_sugeridas", [])):
            continue
        if familiaridade == "conhecimentos_basicos" and rid == "R-009":
            continue
        if familiaridade == "dominio_principal" and rid in {"R-002", "R-003", "R-009"}:
            continue
        if tipo_material == "prova" and rid in {"R-004", "R-009"}:
            continue
        if rid == "R-008" and not any(t in disciplina for t in ("matem", "cálculo", "calculo", "estat")):
            continue
        if rid == "R-012" and not interesses:
            continue
        adaptacoes.append(regra)
    return {"adaptacoes": adaptacoes, "lacunas": lacunas, "restricoes": restricoes, "avisos": avisos}


def montar_pedido(material, barreiras, contexto, selecao):
    blocos = []
    for unidade in material["unidades"]:
        for bloco in unidade["blocos"]:
            if bloco["editavel"] and bloco["tipo"] in TIPOS_EDITAVEIS and bloco.get("texto", "").strip():
                blocos.append({chave: bloco[chave] for chave in ("id", "tipo", "texto")})
    regras = selecao["adaptacoes"] + selecao["lacunas"]
    contexto_pedido = dict(contexto)
    familiaridade = FAMILIARIDADES.get(contexto_pedido.get("familiaridade"), "primeiro_contato")
    contexto_pedido["familiaridade"] = familiaridade
    contexto_pedido["orientacao_familiaridade"] = ORIENTACOES_FAMILIARIDADE[familiaridade]
    return {
        "contexto": contexto_pedido,
        "barreiras": list(barreiras),
        "blocos": blocos,
        "regras": [{"id": r["id"], "instrucao": r.get("adaptacao", r.get("descricao", "")),
                    "limitacoes": r["limitacoes"]} for r in regras],
        "restricoes": [{"id": r["id"], "descricao": r["descricao"]} for r in selecao["restricoes"]],
    }


def validar_resposta(resposta, material, regras_enviadas, versao_regras):
    motivos = []
    if isinstance(resposta, str):
        try:
            resposta = json.loads(resposta)
        except (json.JSONDecodeError, TypeError):
            return [], ["A resposta do provedor não é JSON válido."]
    if not isinstance(resposta, dict) or not isinstance(resposta.get("mudancas"), list):
        return [], ["A resposta não contém uma lista 'mudancas'."]
    blocos = {b["id"]: b for u in material["unidades"] for b in u["blocos"]}
    regras = {r["id"] for r in regras_enviadas}
    mudancas = []
    for indice, proposta in enumerate(resposta["mudancas"], 1):
        prefixo = f"proposta {indice}"
        if not isinstance(proposta, dict):
            motivos.append(f"{prefixo}: não é um objeto.")
            continue
        bloco = blocos.get(proposta.get("bloco_id"))
        if bloco is None:
            motivos.append(f"{prefixo}: bloco inexistente.")
            continue
        if not bloco["editavel"] or bloco["tipo"] not in TIPOS_EDITAVEIS:
            motivos.append(f"{prefixo}: bloco não editável.")
            continue
        if proposta.get("regra_id") not in regras:
            motivos.append(f"{prefixo}: regra não enviada ao provedor.")
            continue
        if proposta.get("operacao") not in ("reescrever", "adicionar"):
            motivos.append(f"{prefixo}: operação inválida.")
            continue
        depois = proposta.get("depois")
        if not isinstance(depois, str) or not depois.strip():
            motivos.append(f"{prefixo}: texto novo vazio.")
            continue
        antes = bloco.get("texto", "")
        if proposta["operacao"] == "reescrever" and depois.strip() == antes.strip():
            motivos.append(f"{prefixo}: reescrita idêntica ao original.")
            continue
        if PADROES_RESPOSTA.search(depois):
            motivos.append(f"{prefixo}: parece fornecer resposta ou gabarito.")
            continue
        alertas = [a for a in proposta.get("alertas", []) if isinstance(a, str) and a.strip()]
        if proposta["operacao"] == "reescrever" and RE_NUMERO.findall(antes) != RE_NUMERO.findall(depois):
            alertas.append("Os números do texto mudaram; confira.")
        if material["tipo"] == "prova" and proposta["operacao"] == "reescrever":
            alertas.append("Pode alterar o que a questão mede; confira o construto antes de aceitar.")
        alertas.append("Confira se a proposta preserva o objetivo de aprendizagem e o nível de exigência.")
        mudanca = {"id": f"m{len(mudancas) + 1}", "bloco_id": bloco["id"],
                   "operacao": proposta["operacao"], "depois": depois.strip(),
                   "regra_id": proposta["regra_id"], "versao_regras": versao_regras,
                   "decisao": "pendente", "justificativa": str(proposta.get("justificativa", "")).strip(),
                   "alertas": list(dict.fromkeys(alertas))}
        if proposta["operacao"] == "reescrever":
            mudanca["antes"] = antes
        mudancas.append(mudanca)
    return mudancas, motivos


def provedor_simulado(pedido):
    regras = {r["id"] for r in pedido["regras"]}
    if "R-003" not in regras:
        return {"mudancas": []}
    for bloco in pedido["blocos"]:
        partes = [p.strip() for p in re.split(r"(?<=[.!?])\s+", bloco["texto"]) if p.strip()]
        if len(partes) >= 2:
            depois = " ".join(f"Passo {i}. {parte}" for i, parte in enumerate(partes, 1))
            return {"mudancas": [{"bloco_id": bloco["id"], "operacao": "reescrever",
                                   "depois": depois, "regra_id": "R-003",
                                   "justificativa": "Separar as ações em passos explícitos.", "alertas": []}]}
    return {"mudancas": []}


def executar(material, barreiras, contexto, provedor=provedor_simulado, incluir_lacunas=False, regras=None):
    regras = regras or carregar_regras()
    selecao = selecionar_regras(regras, barreiras, contexto, incluir_lacunas)
    pedido = montar_pedido(material, barreiras, contexto, selecao)
    resposta = provedor(pedido)
    enviadas = selecao["adaptacoes"] + selecao["lacunas"]
    mudancas, descartes = validar_resposta(resposta, material, enviadas, versao_catalogo(regras))
    return {"mudancas": mudancas, "descartes": descartes,
            "regras_enviadas": [r["id"] for r in enviadas],
            "avisos": [{"regra_id": r["id"], "texto": r["descricao"]} for r in selecao["avisos"]]}
