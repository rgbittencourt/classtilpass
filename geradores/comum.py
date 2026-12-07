"""Regras comuns e auditoria dos geradores."""
from collections import Counter
import re

from modelo.validar import erros


class ErroGeracao(ValueError):
    pass


def preparar(material, formato):
    achados = erros(material)
    if achados:
        raise ErroGeracao("Material inválido: " + "; ".join(achados))
    if material["origem"]["tipo"] != formato:
        raise ErroGeracao(f"O material não tem origem {formato}.")
    blocos = {b["id"]: b for u in material["unidades"] for b in u["blocos"]}
    aplicaveis = [m for m in material.get("mudancas", []) if m["decisao"] in ("aceita", "editada")]
    destrutivas = Counter(m["bloco_id"] for m in aplicaveis if m["operacao"] in ("remover", "reescrever"))
    conflitos = [bloco for bloco, total in destrutivas.items() if total > 1]
    if conflitos:
        raise ErroGeracao("Há mais de uma reescrita/remoção aprovada no mesmo bloco: " + ", ".join(conflitos))
    return blocos, aplicaveis


def conferir_antes(mudanca, texto_atual):
    def normalizar(texto):
        return re.sub(r"\s+([.,;:!?])", r"\1", " ".join((texto or "").split()))

    esperado = normalizar(mudanca.get("antes", ""))
    atual = normalizar(texto_atual)
    if esperado and esperado != atual:
        raise ErroGeracao(
            f"A mudança {mudanca['id']} não foi aplicada: o conteúdo original mudou desde a revisão."
        )


def relatorio(material, formato, destino, aplicadas):
    ignoradas = [m["id"] for m in material.get("mudancas", []) if m["decisao"] not in ("aceita", "editada")]
    return {
        "formato": formato,
        "arquivo_saida": str(destino),
        "total_aplicadas": len(aplicadas),
        "mudancas_aplicadas": aplicadas,
        "mudancas_ignoradas": ignoradas,
    }


def item_auditoria(mudanca):
    return {chave: mudanca[chave] for chave in
            ("id", "bloco_id", "operacao", "regra_id", "decisao", "validado_por", "data")}
