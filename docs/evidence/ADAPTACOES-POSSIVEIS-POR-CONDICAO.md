# Adaptações possíveis por condição (rascunho 0.3, 2026-12-06)

Decisão do dono do projeto: a ferramenta pode oferecer uma adaptação mesmo quando a evidência levantada não a sustenta, desde que informe isso. Texto fixo do aviso: **"A evidência levantada não sustenta esta adaptação."** Nada aqui foi cadastrado em `data/rules.yaml`. Fontes lidas só em resumo ou trecho de busca, nenhuma na íntegra.

## Como ler

- **✱** marca barreira ou adaptação proposta nesta versão, sem fonte cadastrada. Só entra com decisão do dono.
- A coluna de artigos diz o que o trabalho mostra. Quando ele mostra ausência de efeito, está escrito.
- Adaptar por barreira, não por rótulo: a condição é só uma pista de quais barreiras o professor pode marcar.
- Implementar a decisão acima muda a R-006 (hoje proibição) para opção marcada com o aviso, e exige alterar `rules.yaml` com o dono do projeto.

## 1. Condições com regras no rules.yaml

### Autismo (TEA)

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| dificuldade_de_sequenciar_etapas | Sequência visual das etapas, descrita em texto (R-002) | Evidência forte, indireta | NCAEP 2020 (Steinbrenner et al.); Hume et al. 2021; AFIRM (apoios visuais); Mayer (princípio multimídia) |
| sobrecarga_de_instrucao_textual | Organizador gráfico no lugar de bloco de texto (R-002) | Evidência forte, indireta | Os mesmos |
| dificuldade_de_sequenciar_etapas, perda_do_fio_em_tarefas_longas | Passos curtos e numerados (R-003) | Evidência forte, indireta, por analogia com a análise de tarefa | NCAEP 2020 e AFIRM (análise de tarefa); Sweller, Ayres e Kalyuga 2011 |

### TDAH

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| dificuldade_de_manter_o_foco, dificuldade_de_acompanhar_o_proprio_progresso | Ponto de autoverificação ao fim de cada bloco (R-004) | Evidência moderada, de alunos com comportamentos desafiadores, não de TDAH específico | Smith, Thompson e Maynard 2022; Moore et al. 2018; revisão de 46 estudos de autorregulação; Reid, Trout e Schartz 2005 |
| dificuldade_de_manter_o_foco | Tarefa encurtada ou reorganizada (R-005) | A evidência levantada não sustenta esta adaptação | Moore et al. 2018 traz um único estudo sobre modificação de tarefas |
| perda_do_fio_em_tarefas_longas | Passos curtos (R-003) | A evidência levantada não sustenta esta adaptação para TDAH | Só os artigos de autismo, que não tratam de TDAH |
| ✱ dificuldade_de_manter_o_foco | Pausas sugeridas entre blocos; palavras-chave em destaque | A evidência levantada não sustenta esta adaptação | Nenhum artigo cadastrado |

### Dislexia

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| ✱ dificuldade_de_decodificar_texto | Fonte, cor ou filtro escolhidos (R-006) | A evidência levantada não sustenta esta adaptação | Azzarello et al. 2026 (15 estudos, g = -0,04, sem benefício); Wery e Diliberto 2017; Griffiths et al. 2016; Suttle et al. 2018. Fonte só como preferência pessoal |
| ✱ dificuldade_de_decodificar_texto | Mais espaçamento e linhas mais curtas | A evidência levantada não sustenta esta adaptação; esses itens não foram avaliados | Nenhum artigo cadastrado |
| ✱ fadiga_na_leitura_de_textos_longos | Reescrita em nível de leitura inferior (R-013) | A evidência levantada não sustenta esta adaptação; em avaliação de leitura muda o que se mede | Nenhum artigo cadastrado; só descrição de produto (Learn Your Way) |
| ✱ dificuldade_de_decodificar_texto | Texto lido em voz alta ou tempo estendido | A evidência levantada não sustenta esta adaptação; não levantada | Nenhum artigo cadastrado |
| qualquer barreira de leitura | Aviso: adaptar o acesso não substitui instrução de leitura (R-007) | Evidência forte, direta | Galuschka et al. 2014: só a instrução fonética teve eficácia confirmada |

### Discalculia

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| dificuldade_com_problemas_de_texto, dificuldade_de_representar_quantidades | Diagrama, esquema ou reta numérica prescritos pelo professor (R-008) | Evidência moderada, indireta, de dificuldades de aprendizagem em matemática, não de discalculia específica | Gersten et al. 2009; meta-análise de visualizações em matemática 2024; WWC (Fuchs et al. 2021) |
| dificuldade_com_procedimentos_matematicos, dificuldade_de_generalizar_estrategias | Exemplo resolvido antes da prática (R-009) | Evidência moderada, indireta; só para iniciantes | Sweller e Cooper 1985; Gersten et al. 2009; Kalyuga 2003 e 2007 |
| dificuldade_de_representar_quantidades | Formato de documento (mais espaço para cálculo, quadro de apoio) (R-011) | A evidência levantada não sustenta esta adaptação | Haberstroh e Schulte-Körne 2019 e Holman 2023 tratam de intervenção, não de formato de documento |
| ✱ dificuldade_com_procedimentos_matematicos | Tabuada ou quadro de fórmulas de consulta | A evidência levantada não sustenta esta adaptação | Nenhum artigo cadastrado |
| qualquer barreira de matemática | Aviso: adaptar o acesso não substitui intervenção (R-010) | Evidência moderada, direta | Haberstroh e Schulte-Körne 2019 |

### Qualquer aluno

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| baixo_interesse_na_tarefa, dificuldade_de_conectar_o_conteudo_a_experiencias | Exemplos ligados a interesses validados pelo professor (R-012) | Evidência moderada, indireta; não testada em alunos com deficiência ou transtornos | Hidi e Renninger 2006; Lin et al. 2024; Reber, Canning e Harackiewicz 2018 |
| ✱ qualquer | Formato por estilo de aprendizagem (R-001) | A evidência levantada não sustenta esta adaptação; os estudos a refutam | Pashler et al. 2008; Aslaksen e Lorås 2018 |

## 2. Condições levantadas em 2026-12-06 (sem regra no rules.yaml)

Busca feita só nos resumos que a busca devolveu. Nada foi lido na íntegra. Regra de cadastro: só depois de o dono do projeto ler a fonte primária.

### Deficiência visual

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| ✱ impossibilidade_de_acessar_figuras | Texto alternativo em toda figura; arquivo etiquetado para leitor de tela (regras A-001 a A-008 de regras-arquivo.yaml) | Prática normativa; não é estudo de efeito | Guias da Microsoft, WIPO e outros (README) |
| ✱ baixa_visao_na_leitura_de_texto_impresso | Versão com fonte ampliada | A evidência levantada não sustenta o efeito desta adaptação: a revisão integrativa relata que estudantes com baixa visão usam fonte grande e ainda têm atraso de velocidade, erros de ortografia e menor compreensão | [Evidence-Based Practices for Students with Visual Impairments in Regular Settings](https://internationalsped.com/ijse/article/download/1731/163/6888) |
| ✱ leitura_em_braille | Material em braille com gráficos táteis | Citado como ajuste razoável; pesquisa sobre ensino de braille é limitada | [Croake, Gentle e Duncan, scoping review](https://journals.sagepub.com/doi/10.1177/02646196241250200); [tecnologia para braille, 12 estudos, baixa qualidade](https://www.tandfonline.com/doi/full/10.1080/17483107.2022.2070676) |

Observação: gerar braille e gráficos táteis está fora do escopo técnico da ferramenta; no máximo, avisar o professor.

### Deficiência auditiva (surdez)

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| ✱ dificuldade_de_compreensao_de_texto_escrito | Estratégias metacognitivas e de compreensão explícitas nas atividades | Revisão sistemática de 39 estudos: intervenções cognitivo-linguísticas para palavra em crianças menores e metacognitivas para compreensão em mais velhos; qualidade metodológica variável | [Reading interventions for deaf and hard-of-hearing children, 2026](https://link.springer.com/article/10.1007/s11145-025-10745-6) |
| ✱ perda_de_informacao_sonora | Legenda e transcrição de conteúdo em áudio ou vídeo; materiais visuais (diagramas, quadros, slides) | Revisão profissional (não meta-análise) recomenda materiais visuais e desenho universal; sem teste isolado | [Reading Development of Students Who Are Deaf and Hard of Hearing](https://www.mdpi.com/2227-7102/9/3/201) |
| ✱ vocabulario_tecnico_desconhecido | Glossário de termos | A evidência levantada não sustenta esta adaptação | Nenhum artigo localizado |

### Deficiência intelectual

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| ✱ complexidade_do_texto | Texto resumido, sintaxe simples, vocabulário simplificado | Evidência indireta: a revisão mostra que a leitura compartilhada ajuda e que a adaptação mais comum nos estudos foi resumir e reescrever em nível mais baixo, mas não isola o efeito da adaptação | [Effects of shared text reading for students with intellectual disability, 2024](https://www.sciencedirect.com/science/article/pii/S1747938X24000241) |
| ✱ dificuldade_de_responder_perguntas_de_compreensao | Perguntas com dicas graduais; ensino do sentido das palavras interrogativas (quem, o quê, onde) | Considerada baseada em evidência na mesma revisão (15 e 7 estudos); é prática de ensino, não de documento | O mesmo |
| ✱ dificuldade_na_leitura_inicial | Atividades de consciência fonológica e decodificação | Melhoras de pequenas a moderadas | [Beginning reading interventions for children and adolescents with intellectual disability](https://pmc.ncbi.nlm.nih.gov/articles/PMC6894923/) |

### Altas habilidades

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| ✱ falta_de_desafio | Atividades de aprofundamento e extensão (enriquecimento), questões de maior complexidade | Evidência indireta: efeitos de programas, não de adaptação de documento | [Kim 2016, meta-análise de enriquecimento](https://journals.sagepub.com/doi/10.1177/0016986216630607) (g = 0,96 em desempenho, 0,55 socioemocional); [PLOS ONE 2025](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0333714) (g = 1,14 em habilidades cognitivas, 16 estudos) |
| ✱ conteudo_repetitivo_para_quem_ja_domina | Compactação do currículo ou aceleração | Evidência indireta: efeito acadêmico consistente em meta-análises; decisão de aceleração é institucional, não de documento | [Umbrella review 2026](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1925181/full) (17 meta-análises; fonte não classificada, conferir) |

O conceito de reversão de expertise (Kalyuga) já embasa não oferecer andaimes a quem domina o assunto.

### Transtornos de linguagem

A busca não devolveu nenhuma fonte. Estado: **sem fonte localizada**. Qualquer adaptação (frases curtas, vocabulário controlado, apoio visual) seria ✱ e traria o aviso "A evidência levantada não sustenta esta adaptação". Próximo passo: nova busca sobre transtorno do desenvolvimento da linguagem na sala de aula.

### Ansiedade

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| ✱ ansiedade_diante_de_avaliacoes | Instruções claras e previsíveis, indicação de pontuação e tempo, avaliação de baixo risco | Evidência indireta: revisão de estudos escolares aponta que reduzir carga cognitiva do teste, testes adaptativos mais fáceis, avaliações de baixo risco e menos ameaças sobre o teste reduziram a ansiedade; o trabalho é uma revisão, não teste de documento | [Test anxiety in Primary School Children, 2023](https://researchonline.ljmu.ac.uk/id/eprint/17798/1/Test%20anxiety%20in%20Primary%20School%20Children%20A%2020%20year%20Systematic%20Review%20and%20MetaAnalysis.pdf) |
| ✱ ansiedade_diante_de_avaliacoes | Pontos de autoverificação e estratégias de estudo | Meta-análise de 44 ensaios com universitários: intervenções reduzem a ansiedade (g = -0,76) e melhoram o desempenho (g = 0,37); os efeitos de longo prazo são incertos. A evidência é de intervenção psicológica e de treino de estudo, não de documento | [Huntley et al. 2019](https://pubmed.ncbi.nlm.nih.gov/30826687/) |

Ansiedade é condição clínica; o documento não substitui o acompanhamento.

### Estudantes multilíngues

| Barreira | Adaptação possível | Situação | Artigos |
|---|---|---|---|
| ✱ vocabulario_desconhecido_na_lingua_de_instrucao | Glossário com a língua materna; apoio em mais de uma língua | Evidência fraca: revisão de translanguaging em inglês como língua estrangeira encontrou cinco estudos favoráveis (quatro de alto risco de viés) e o restante sem diferença; sem efeito negativo | [Pedagogical Translanguaging in EFL, 2023](https://www.mdpi.com/2226-471x/8/3/194) |
| ✱ dificuldade_de_compreensao_em_segunda_lingua | Ensino explícito de estratégias de leitura (ligar o novo ao que já se sabe) | Meta-análise de 46 estudos de estratégias de leitura em segunda língua: efeito médio 0,91; a estratégia "conectar com o conhecimento prévio" teve g = 1,08. É ensino, não adaptação de documento | [A meta-analysis of L2 reading strategy intervention](https://research-portal.uu.nl/ws/files/110304632/art00007.pdf) |
| ✱ linguagem_complexa_do_enunciado | Linguagem simples no enunciado | A evidência levantada não sustenta esta adaptação; nenhuma fonte localizada | Nenhum artigo localizado |

## 3. Decisões pendentes do dono do projeto

1. Cadastrar as barreiras ✱ em `rules.yaml`? Os nomes acima são propostas.
2. Aceitar que a R-006 (e a R-001) passe de proibição a opção com o aviso fixo.
3. Para cada condição da seção 2, ler a fonte primária antes de qualquer afirmação pública.
4. Fazer nova busca para transtornos de linguagem e para glossários e linguagem simples.
5. Decidir se a ferramenta avisa que braille, gráficos táteis e acompanhamento psicológico estão fora do que ela faz.
