"""Geração opcional de apoios visuais para revisão do professor."""
import base64
import os
from pathlib import Path

from motor.provedores import ErroProvedor


INSTRUCOES_SEGURAS = """Crie um apoio visual educacional claro e funcional.
Não inclua resposta, gabarito, resolução, nota, diagnóstico, nome de estudante ou logotipo.
Não acrescente números, relações ou conceitos ausentes da descrição.
Evite texto longo dentro da imagem. Use alto contraste, formas simples e não dependa apenas de cor.
A imagem será revisada por um professor antes do uso."""


def gerar_imagem_openai(sugestao, destino):
    """Gera um PNG local. Nunca insere a imagem automaticamente no material."""
    if not os.environ.get("OPENAI_API_KEY"):
        raise ErroProvedor("A chave da OpenAI não está configurada para gerar imagens.")
    prompt = str(sugestao.get("prompt", "")).strip()
    if not prompt:
        raise ErroProvedor("A sugestão visual não contém uma descrição válida.")
    try:
        from openai import OpenAI
        resposta = OpenAI().images.generate(
            model=os.environ.get("OPENAI_IMAGE_MODEL", "gpt-image-2.5-flare"),
            prompt=INSTRUCOES_SEGURAS + "\n\nDescrição aprovada para geração:\n" + prompt,
            size=os.environ.get("OPENAI_IMAGE_SIZE", "1024x1024"),
            quality=os.environ.get("OPENAI_IMAGE_QUALITY", "medium"),
            output_format="png",
            n=1,
        )
        conteudo = resposta.data[0].b64_json
        if not conteudo:
            raise ErroProvedor("A OpenAI não devolveu a imagem gerada.")
        caminho = Path(destino)
        caminho.write_bytes(base64.b64decode(conteudo, validate=True))
        return caminho
    except ErroProvedor:
        raise
    except Exception as erro:
        raise ErroProvedor("A OpenAI não conseguiu gerar a imagem. Tente novamente.") from erro
