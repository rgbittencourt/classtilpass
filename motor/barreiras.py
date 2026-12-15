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
    "dificuldade_de_localizar_informacoes": (r"localizar informa", r"achar informa", r"informacao importante"),
    "dificuldade_de_compreender_linguagem_tecnica": (r"linguagem tecnica", r"termo(?:s)? tecnico", r"vocabulario tecnico"),
    "dificuldade_de_compreender_graficos": (r"compreender grafic", r"interpretar grafic", r"compreender diagrama", r"interpretar figura"),
    "baixa_visao_ou_necessidade_de_ampliacao": (r"baixa visao", r"necessidade.+ampli", r"fonte pequena", r"enxerga.+dificuldade"),
    "dificuldade_motora_para_escrita": (r"dificuldade motora", r"escrever.+dificuldade", r"caligrafia", r"movimento.+mao"),
    "necessidade_de_forma_alternativa_de_resposta": (r"resposta oral", r"responder.+audio", r"forma alternativa.+resposta"),
    "dificuldade_de_alternar_instrucao_e_tabela": (r"alternar entre.+instrucao.+tabela", r"instrucao e tabela", r"dados.+separad"),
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
