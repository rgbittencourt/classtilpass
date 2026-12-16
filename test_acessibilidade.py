"""Regressões de acessibilidade estrutural das telas do ClassTilpass."""
import tempfile
from pathlib import Path

from bs4 import BeautifulSoup

import aplicativo


def _cliente():
    temporario = tempfile.TemporaryDirectory()
    aplicativo.TRABALHOS = Path(temporario.name) / "trabalhos"
    aplicativo.TRABALHOS.mkdir()
    aplicativo.app.config.update(TESTING=True)
    return temporario, aplicativo.app.test_client()


def test_tela_inicial_tem_atalho_main_e_rotulos_programaticos():
    temporario, cliente = _cliente()
    try:
        pagina = BeautifulSoup(cliente.get("/").data, "html.parser")
        assert pagina.select_one('a.class-skip-link[href="#conteudo-principal"]')
        assert pagina.select_one('main#conteudo-principal[tabindex="-1"]')
        for controle in pagina.select("input:not([type=hidden]), select, textarea"):
            identificador = controle.get("id")
            rotulado_por_pai = controle.find_parent("label") is not None
            rotulado_por_for = identificador and pagina.select_one(f'label[for="{identificador}"]')
            assert rotulado_por_pai or rotulado_por_for, f"controle sem rótulo: {controle}"
        assert pagina.select_one('[data-local-root-status][role="status"][aria-live="polite"]')
    finally:
        temporario.cleanup()


def test_historico_tem_nome_de_tabela_e_cabecalhos_com_escopo():
    temporario, cliente = _cliente()
    try:
        pagina = BeautifulSoup(cliente.get("/historico").data, "html.parser")
        tabela = pagina.select_one("table.tp-table")
        assert tabela.select_one("caption.tp-visually-hidden")
        assert len(tabela.select('th[scope="col"]')) == 5
        assert pagina.select_one('tbody[data-local-history]')
        assert pagina.select_one('[data-refresh-local-history]')
        assert pagina.select_one('[data-local-history-status][role="status"][aria-live="polite"]')
    finally:
        temporario.cleanup()


def test_todas_as_telas_funcionais_oferecem_destino_do_atalho():
    raiz = Path(__file__).parent / "templates"
    for nome in ("acesso.html", "barreiras.html", "erro.html", "historico.html", "inicio.html", "resultado.html", "revisao.html"):
        texto = (raiz / nome).read_text(encoding="utf-8")
        assert 'id="conteudo-principal"' in texto, nome
        assert 'tabindex="-1"' in texto, nome


def test_revisao_nomeia_editor_e_decisao_por_proposta():
    texto = (Path(__file__).parent / "templates/revisao.html").read_text(encoding="utf-8")
    assert 'aria-labelledby="proposta-{{ m.id }}"' in texto
    assert "Decisão sobre {{ m.regra_id }}" in texto
    assert 'for="validado-por"' in texto


def test_rodape_institucional_permanece_fixo_sem_cobrir_o_conteudo():
    css = (Path(__file__).parent / "prototipo" / "assets" / "class-shell.css").read_text(encoding="utf-8")
    bloco_rodape = css.split(".class-footer {", 1)[1].split("}", 1)[0]
    assert "position: fixed" in bloco_rodape
    assert "bottom: 0" in bloco_rodape
    assert "left: 0" in bloco_rodape and "right: 0" in bloco_rodape
    assert "padding-bottom: var(--class-rodape-altura)" in css


def test_salvar_pacote_nao_remove_downloads_sem_acao_explicita():
    javascript = (Path(__file__).parent / "prototipo" / "assets" / "armazenamento-local.js").read_text(encoding="utf-8")
    salvamento, remocao = javascript.split('document.querySelectorAll("[data-remove-server-copy]")', 1)
    assert "fetch(button.dataset.finishUrl" not in salvamento
    assert "fetch(button.dataset.finishUrl" in remocao
    assert 'querySelectorAll("[data-server-download]")' in remocao


def test_historico_le_pasta_local_e_oferece_arquivo_e_relatorio():
    javascript = (Path(__file__).parent / "prototipo" / "assets" / "armazenamento-local.js").read_text(encoding="utf-8")
    assert 'root.getDirectoryHandle("trabalhos")' in javascript
    assert 'readJsonFile(work, "registro.json")' in javascript
    assert 'historyAction("Baixar adaptado"' in javascript
    assert 'historyAction("Baixar relatório"' in javascript


if __name__ == "__main__":
    import sys
    falhas = 0
    for nome, funcao in list(globals().items()):
        if nome.startswith("test_"):
            try: funcao(); print("ok  ", nome)
            except Exception as erro: falhas += 1; print("FALHA", nome, "-", erro)
    sys.exit(1 if falhas else 0)
