"""Provedores externos de propostas; evidências continuam sob controle do motor."""
import json
import os
import re


class ErroProvedor(RuntimeError):
    pass


ESQUEMA_RESPOSTA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["mudancas", "imagens"],
    "properties": {
        "mudancas": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["bloco_id", "operacao", "depois", "regra_id", "justificativa", "alertas"],
                "properties": {
                    "bloco_id": {"type": "string"},
                    "operacao": {"enum": ["reescrever", "adicionar"]},
                    "depois": {"type": "string"},
                    "regra_id": {"type": "string"},
                    "justificativa": {"type": "string"},
                    "alertas": {"type": "array", "items": {"type": "string"}},
                },
            },
        },
        "imagens": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["bloco_id", "regra_id", "titulo", "prompt", "texto_alternativo", "justificativa", "alertas"],
                "properties": {
                    "bloco_id": {"type": "string"},
                    "regra_id": {"const": "R-022"},
                    "titulo": {"type": "string"},
                    "prompt": {"type": "string"},
                    "texto_alternativo": {"type": "string"},
                    "justificativa": {"type": "string"},
                    "alertas": {"type": "array", "items": {"type": "string"}},
                },
            },
        },
    },
}

INSTRUCOES = """Você propõe adaptações pedagógicas para revisão de um professor.
Use somente os blocos e regras enviados. Não invente evidências, fontes ou diagnósticos.
Para cada regra, cumpra integralmente o_que_fazer e trate cada item de o_que_nao_fazer como proibição.
O campo contexto.objetivo_aprendizagem é uma restrição obrigatória: preserve o que deve ser aprendido,
não simplifique abaixo do nível de ensino, mantenha exemplos novos alinhados ao objetivo e acrescente
um alerta quando a alteração puder mudar o que uma prova mede. Se a origem do objetivo for
"identificado_no_material", infira a intenção apenas do próprio conteúdo e seja conservador.
Obedeça a contexto.orientacao_familiaridade. Interesses só podem contextualizar exemplos quando a regra
R-012 foi enviada; não podem mudar conceitos, números, resposta, dificuldade nem objetivo.
Não resolva exercícios, não forneça respostas ou gabaritos e não altere números.
Cada proposta textual deve usar reescrever ou adicionar. Só proponha imagens quando R-022 for enviada e
contexto.permitir_imagens for verdadeiro. A imagem deve ser funcional, vinculada a um bloco, ter texto
alternativo e não revelar resposta, procedimento ou relação que o aluno deve inferir. Seja econômico.
Retorne exclusivamente o objeto JSON solicitado."""


def _tempo_limite():
    try:
        segundos = float(os.environ.get("CLASSTILPASS_PROVIDER_TIMEOUT_SECONDS", "70"))
    except ValueError:
        segundos = 70
    return min(max(segundos, 10), 90)


def _falha_provedor(nome, erro):
    descricao = f"{type(erro).__name__} {erro}".casefold()
    if "timeout" in descricao or "timed out" in descricao:
        return ErroProvedor(
            f"A {nome} demorou mais que o limite seguro. Suas escolhas foram preservadas; tente novamente ou escolha outro provedor."
        )
    return ErroProvedor(f"A {nome} não conseguiu gerar as propostas. Suas escolhas foram preservadas; tente novamente.")


def provedores_disponiveis():
    return {
        "simulado": True,
        "openai": bool(os.environ.get("OPENAI_API_KEY")),
        "anthropic": bool(os.environ.get("ANTHROPIC_API_KEY")),
    }


def _entrada(pedido):
    texto = json.dumps(pedido, ensure_ascii=False, separators=(",", ":"))
    if len(texto) > 200_000:
        raise ErroProvedor("O material excede o limite desta integração. Divida-o em partes menores.")
    return texto


def _extrair_json(texto):
    texto = (texto or "").strip()
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        pass

    # Compatibilidade defensiva com provedores/modelos antigos: aceite um objeto
    # JSON íntegro cercado por Markdown ou por uma breve explicação. Não tente
    # completar, corrigir ou adivinhar respostas truncadas.
    candidatos = re.findall(r"```(?:json)?\s*(.*?)\s*```", texto, re.DOTALL | re.IGNORECASE)
    candidatos.append(texto)
    decodificador = json.JSONDecoder()
    for candidato in candidatos:
        candidato = candidato.strip()
        try:
            valor = json.loads(candidato)
            if isinstance(valor, dict):
                return valor
        except json.JSONDecodeError:
            pass
        inicio = candidato.find("{")
        if inicio >= 0:
            try:
                valor, _ = decodificador.raw_decode(candidato[inicio:])
            except json.JSONDecodeError:
                valor = None
            if isinstance(valor, dict):
                return valor
    raise ErroProvedor("O provedor não devolveu JSON válido.")


def _limite_tokens_anthropic():
    try:
        tokens = int(os.environ.get("ANTHROPIC_MAX_TOKENS", "8000"))
    except ValueError:
        tokens = 8000
    return min(max(tokens, 1000), 16000)


def provedor_openai(pedido):
    if not os.environ.get("OPENAI_API_KEY"):
        raise ErroProvedor("A chave da OpenAI não está configurada.")
    try:
        from openai import OpenAI
        resposta = OpenAI(timeout=_tempo_limite(), max_retries=0).responses.create(
            model=os.environ.get("OPENAI_MODEL", "gpt-6.2-sol"),
            instructions=INSTRUCOES,
            input=_entrada(pedido),
            text={"format": {"type": "json_schema", "name": "propostas_classtilpass",
                              "schema": ESQUEMA_RESPOSTA, "strict": True}},
        )
        return _extrair_json(resposta.output_text)
    except ErroProvedor:
        raise
    except Exception as erro:
        raise _falha_provedor("OpenAI", erro) from erro


def provedor_anthropic(pedido):
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise ErroProvedor("A chave da Anthropic não está configurada.")
    try:
        from anthropic import Anthropic
        resposta = Anthropic(timeout=_tempo_limite(), max_retries=0).messages.create(
            model=os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5"),
            max_tokens=_limite_tokens_anthropic(),
            system=INSTRUCOES,
            messages=[{"role": "user", "content": _entrada(pedido)}],
            output_config={"format": {"type": "json_schema", "schema": ESQUEMA_RESPOSTA}},
        )
        if getattr(resposta, "stop_reason", None) == "max_tokens":
            raise ErroProvedor(
                "A resposta da Anthropic excedeu o limite antes de terminar. Suas escolhas foram preservadas; "
                "tente novamente, selecione menos barreiras por vez ou use a OpenAI."
            )
        texto = "".join(bloco.text for bloco in resposta.content if getattr(bloco, "type", "") == "text")
        return _extrair_json(texto)
    except ErroProvedor:
        raise
    except Exception as erro:
        raise _falha_provedor("Anthropic", erro) from erro


PROVEDORES = {"openai": provedor_openai, "anthropic": provedor_anthropic}


def obter_provedor(nome):
    if nome not in PROVEDORES:
        raise ErroProvedor("Provedor externo desconhecido.")
    if not provedores_disponiveis()[nome]:
        raise ErroProvedor(f"A chave de {nome.title()} não está configurada.")
    return PROVEDORES[nome]
