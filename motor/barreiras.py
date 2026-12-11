"""Correspondência segura entre uma barreira livre e o catálogo existente."""
import re
import unicodedata


PADROES = {
    "dificuldade_de_sequenciar_etapas": (
        r"sequenci", r"seguir (?:as )?etapas", r"ordem dos passos", r"alternar entre .+ e .+",
    ),
    "perda_do_fio_em_tarefas_longas": (
        r"texto(?:s)? muito long", r"tarefa(?:s)? longa", r"perd[ea] (?:o )?fio", r"cansa.+texto",
    ),
    "sobrecarga_de_instrucao_textual": (
        r"muita(?:s)? instru", r"sobrecarga.+text", r"localizar informa", r"informa.+importante.+pagina",
    ),
    "dificuldade_com_problemas_de_texto": (r"problema(?:s)? de texto", r"enunciado matem"),
    "dificuldade_de_manter_o_foco": (r"manter (?:o )?foco", r"distrai", r"atencao"),
    "dificuldade_de_acompanhar_o_proprio_progresso": (r"acompanhar.+progresso", r"saber o que ja fez"),
    "dificuldade_de_representar_quantidades": (r"representar quant", r"visualizar quant"),
    "dificuldade_com_procedimentos_matematicos": (r"procedimento(?:s)? matem", r"algoritmo matem"),
    "dificuldade_de_generalizar_estrategias": (r"generalizar", r"aplicar.+outr[oa].+situ"),
    "baixo_interesse_na_tarefa": (r"baixo interesse", r"desinteresse", r"nao se interessa"),
    "dificuldade_de_conectar_o_conteudo_a_experiencias": (
        r"conectar.+experien", r"relacionar.+cotidiano", r"ligar.+realidade",
    ),
    "dificuldade_de_leitura": (r"dificuldade.+leitura", r"ler.+dificuldade", r"fluencia.+leitura"),
}


def _normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.casefold())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def corresponder_barreira(descricao):
    """Retorna apenas IDs já catalogados; texto sem correspondência não cria regra."""
    texto = _normalizar(descricao.strip())
    if not texto:
        return []
    return [barreira for barreira, padroes in PADROES.items()
            if any(re.search(padrao, texto) for padrao in padroes)]
