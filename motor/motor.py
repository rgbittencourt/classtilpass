"""Motor determinístico de sugestões do ClassTilpass."""
import json
import re
from pathlib import Path

import yaml

TIPOS_EDITAVEIS = {"titulo", "paragrafo", "questao", "subitem", "opcao", "alternativa", "lista", "nota", "celula"}
RE_NUMERO = re.compile(r"(?<!\w)[+-]?(?:\d+[.,]?\d*|\d*[.,]\d+)(?!\w)")
PADROES_RESPOSTA = re.compile(r"\b(?:a resposta|o resultado|gabarito)\s+(?:é|:)", re.IGNORECASE)
PADROES_PISTA = re.compile(r"\b(?:alternativa correta|marque a alternativa [a-e]|use a f[oó]rmula|basta aplicar|primeiro calcule)\b", re.IGNORECASE)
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
        if rid == "R-022" and not contexto.get("permitir_imagens"):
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
                    "o_que_fazer": r.get("o_que_fazer", []),
                    "o_que_nao_fazer": r.get("o_que_nao_fazer", []),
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
    regras = {r["id"]: r for r in regras_enviadas}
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
        if PADROES_PISTA.search(depois):
            motivos.append(f"{prefixo}: parece fornecer pista ou procedimento de resolução.")
            continue
        alertas = [a for a in proposta.get("alertas", []) if isinstance(a, str) and a.strip()]
        if proposta["operacao"] == "reescrever" and RE_NUMERO.findall(antes) != RE_NUMERO.findall(depois):
            alertas.append("Os números do texto mudaram; confira.")
        if material["tipo"] == "prova" and proposta["operacao"] == "reescrever":
            alertas.append("Pode alterar o que a questão mede; confira o construto antes de aceitar.")
        alertas.append("Confira se a proposta preserva o objetivo de aprendizagem e o nível de exigência.")
        regra = regras[proposta["regra_id"]]
        numeros_preservados = RE_NUMERO.findall(antes) == RE_NUMERO.findall(depois)
        verificacoes = [
            {"tipo": "automatica", "status": "aprovada", "texto": "Não foi detectado gabarito explícito nem padrão conhecido de pista de resolução."},
            {"tipo": "automatica", "status": "aprovada" if numeros_preservados else "atencao",
             "texto": "Números e valores reconhecidos foram preservados." if numeros_preservados else "Há diferença nos números reconhecidos; a proposta exige conferência."},
            *[{"tipo": "docente", "status": "conferir", "texto": item} for item in regra.get("o_que_nao_fazer", [])],
        ]
        mudanca = {"id": f"m{len(mudancas) + 1}", "bloco_id": bloco["id"],
                   "operacao": proposta["operacao"], "depois": depois.strip(),
                   "regra_id": proposta["regra_id"], "versao_regras": versao_regras,
                   "decisao": "pendente", "justificativa": str(proposta.get("justificativa", "")).strip(),
                   "alertas": list(dict.fromkeys(alertas)), "verificacoes": verificacoes}
        if proposta["operacao"] == "reescrever":
            mudanca["antes"] = antes
        mudancas.append(mudanca)
    return mudancas, motivos


def validar_imagens(resposta, material, regras_enviadas):
    """Valida descrições de imagens; a geração continua sendo uma ação posterior."""
    if isinstance(resposta, str):
        try:
            resposta = json.loads(resposta)
        except (json.JSONDecodeError, TypeError):
            return [], []
    propostas = resposta.get("imagens", []) if isinstance(resposta, dict) else []
    if not isinstance(propostas, list):
        return [], ["A resposta não contém uma lista válida de imagens."]
    if "R-022" not in {r["id"] for r in regras_enviadas}:
        return [], (["Foram propostas imagens sem a regra R-022."] if propostas else [])
    blocos = {b["id"]: b for u in material["unidades"] for b in u["blocos"]}
    imagens, motivos = [], []
    for indice, proposta in enumerate(propostas, 1):
        if not isinstance(proposta, dict) or proposta.get("bloco_id") not in blocos:
            motivos.append(f"imagem {indice}: bloco inexistente.")
            continue
        campos = {k: str(proposta.get(k, "")).strip() for k in
                  ("titulo", "prompt", "texto_alternativo", "justificativa")}
        if not all(campos.values()):
            motivos.append(f"imagem {indice}: descrição incompleta.")
            continue
        imagens.append({"id": f"i{len(imagens) + 1}", "bloco_id": proposta["bloco_id"],
                        "regra_id": "R-022", **campos,
                        "alertas": list(dict.fromkeys([
                            *[a for a in proposta.get("alertas", []) if isinstance(a, str) and a.strip()],
                            "Confira conceitos, números, relações visuais e possíveis pistas para a resposta.",
                            "A imagem não será inserida automaticamente no material.",
                        ])), "status": "sugerida"})
    return imagens, motivos


def provedor_simulado(pedido):
    regras = {r["id"] for r in pedido["regras"]}
    if "R-003" not in regras:
        return {"mudancas": [], "imagens": []}
    for bloco in pedido["blocos"]:
        partes = [p.strip() for p in re.split(r"(?<=[.!?])\s+", bloco["texto"]) if p.strip()]
        if len(partes) >= 2:
            depois = " ".join(f"Passo {i}. {parte}" for i, parte in enumerate(partes, 1))
            return {"mudancas": [{"bloco_id": bloco["id"], "operacao": "reescrever",
                                   "depois": depois, "regra_id": "R-003",
                                   "justificativa": "Separar as ações em passos explícitos.", "alertas": []}], "imagens": []}
    return {"mudancas": [], "imagens": []}


def executar(material, barreiras, contexto, provedor=provedor_simulado, incluir_lacunas=False, regras=None):
    regras = regras or carregar_regras()
    selecao = selecionar_regras(regras, barreiras, contexto, incluir_lacunas)
    pedido = montar_pedido(material, barreiras, contexto, selecao)
    resposta = provedor(pedido)
    enviadas = selecao["adaptacoes"] + selecao["lacunas"]
    mudancas, descartes = validar_resposta(resposta, material, enviadas, versao_catalogo(regras))
    imagens, descartes_imagens = validar_imagens(resposta, material, enviadas)
    return {"mudancas": mudancas, "descartes": descartes,
            "imagens": imagens, "descartes_imagens": descartes_imagens,
            "regras_enviadas": [r["id"] for r in enviadas],
            "avisos": [{"regra_id": r["id"], "texto": r["descricao"]} for r in selecao["avisos"]]}
