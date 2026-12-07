"""Verificação conservadora do arquivo exportado, sem substituir a conferência humana."""
import hashlib
import re
from pathlib import Path


def _hash(caminho):
    digest = hashlib.sha256()
    with Path(caminho).open("rb") as arquivo:
        for trecho in iter(lambda: arquivo.read(1024 * 1024), b""):
            digest.update(trecho)
    return digest.hexdigest()


def _normalizar(texto):
    return re.sub(r"\s+([.,;:!?])", r"\1", " ".join(str(texto or "").split())).casefold()


def _texto_docx(caminho):
    from docx import Document
    documento = Document(caminho)
    partes = [paragrafo.text for paragrafo in documento.paragraphs]
    for tabela in documento.tables:
        partes.extend(celula.text for linha in tabela.rows for celula in linha.cells)
    for secao in documento.sections:
        partes.extend(paragrafo.text for paragrafo in secao.header.paragraphs)
        partes.extend(paragrafo.text for paragrafo in secao.footer.paragraphs)
    return "\n".join(partes)


def _formas_pptx(formas):
    for forma in formas:
        if forma.shape_type == 6:
            yield from _formas_pptx(forma.shapes)
        else:
            yield forma


def _texto_pptx(caminho):
    from pptx import Presentation
    partes = []
    for slide in Presentation(caminho).slides:
        for forma in _formas_pptx(slide.shapes):
            if getattr(forma, "has_text_frame", False):
                partes.append(forma.text_frame.text)
            if getattr(forma, "has_table", False):
                partes.extend(celula.text for linha in forma.table.rows for celula in linha.cells)
    return "\n".join(partes)


def _texto_html(caminho):
    from bs4 import BeautifulSoup
    return BeautifulSoup(Path(caminho).read_text(encoding="utf-8"), "html.parser").get_text(" ")


def _texto_pdf(caminho):
    import pymupdf
    with pymupdf.open(caminho) as documento:
        return "\n".join(pagina.get_text("text") for pagina in documento)


def extrair_texto(caminho, formato):
    extratores = {"docx": _texto_docx, "pptx": _texto_pptx, "html": _texto_html,
                  "htm": _texto_html, "pdf": _texto_pdf}
    if formato not in extratores:
        raise ValueError(f"Formato sem verificação automática: {formato}")
    return extratores[formato](caminho)


def verificar_saida(original, saida, material, formato_saida):
    """Confirma fatos textuais básicos e registra o que ainda exige inspeção visual."""
    texto = _normalizar(extrair_texto(saida, formato_saida))
    confirmacoes, falhas, avisos = [], [], []
    if texto:
        confirmacoes.append("O arquivo de saída é legível e contém texto extraível.")
    else:
        falhas.append("O arquivo de saída não apresentou texto extraível.")

    aplicadas = [m for m in material.get("mudancas", []) if m.get("decisao") in ("aceita", "editada")]
    for mudanca in aplicadas:
        identificador = mudanca["id"]
        antes, depois = _normalizar(mudanca.get("antes")), _normalizar(mudanca.get("depois"))
        if mudanca["operacao"] in ("reescrever", "adicionar"):
            if depois and depois in texto:
                confirmacoes.append(f"{identificador}: texto aprovado localizado na saída.")
            else:
                falhas.append(f"{identificador}: texto aprovado não foi localizado automaticamente na saída.")
        if mudanca["operacao"] in ("reescrever", "remover") and antes and antes != depois:
            if antes not in texto:
                confirmacoes.append(f"{identificador}: texto substituído/removido não foi localizado na saída.")
            else:
                avisos.append(f"{identificador}: o texto anterior ainda aparece em algum ponto; confira se é repetição legítima.")

    return {
        "status": "confirmada" if not falhas else "requer_conferencia",
        "metodo": "comparacao_textual_pos_geracao",
        "hash_original_sha256": _hash(original),
        "hash_saida_sha256": _hash(saida),
        "confirmacoes": confirmacoes,
        "falhas": falhas,
        "avisos": avisos,
        "limite": "A verificação textual não confirma paginação, encaixe, ordem de leitura, figuras, fórmulas ou fidelidade visual. Compare a saída com o original.",
    }
