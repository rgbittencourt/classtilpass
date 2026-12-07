# Cobertura das regras por condição (rascunho 0.3, 2026-12-06)

A ferramenta adapta por **barreira**, não por rótulo. Esta tabela só mostra, para consulta, onde a evidência levantada toca cada condição. Nível e limitações vêm de `data/rules.yaml`. Nenhuma regra tem evidência direta de adaptação de documento feita por IA em qualquer condição. Detalhes: `docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md`.

## Por condição

| Condição | Regras e o que elas sustentam | O que não está coberto |
|---|---|---|
| **Autismo (TEA)** | R-002 apoios visuais e R-003 passos curtos: práticas baseadas em evidência para autismo no NCAEP (forte, indireta, estudos em grande parte de caso único com crianças pequenas) | Inserção automática por IA em documento; adolescentes e adultos em geral; reformatação de enunciado como equivalente à análise de tarefa |
| **TDAH** | R-004 autoverificação (moderado; revisão de autogerenciamento com alunos de comportamentos desafiadores, não TDAH específico); R-005 tarefa encurtada ou reorganizada: **lacuna** | R-003 não é sustentada para TDAH; a evidência para TDAH na escola é de manejo de comportamento, autorregulação e habilidades, não de adaptação de documentos |
| **Dislexia** | R-006 não aplicar fontes "para dislexia", cores e filtros (sem respaldo); R-007 aviso: só instrução fonética teve eficácia confirmada; R-013 reescrita em nível de leitura inferior: **lacuna** | Nenhuma regra positiva de adaptação com evidência; tamanho de fonte, espaçamento e largura de linha não foram avaliados |
| **Discalculia** | R-008 representação visual e R-009 exemplo resolvido (moderado; população de dificuldades de aprendizagem em matemática, não discalculia específica); R-010 aviso (diretriz alemã: intervenção dirigida); R-011 formato de documento: **lacuna** | Evidência de formato de documento; número de estudos do efeito 0,52 não lido |
| **Sem condição indicada (qualquer aluno)** | R-001 (não usar estilos), R-012 exemplos de interesse (população geral; efeito maior em baixo interesse inicial) | R-012 não foi testada em alunos com deficiência ou transtornos |

## Condições sem cobertura no levantamento

Deficiência visual, deficiência auditiva, deficiência intelectual, altas habilidades, transtornos de linguagem, ansiedade, estudantes multilingues e outras. Nenhuma regra foi levantada para elas. Incluir só depois de levantar fonte e registrar em `rules.yaml` com o dono do projeto.

## Por barreira (`barreiras_sugeridas`)

| Barreira | Regras |
|---|---|
| dificuldade_de_sequenciar_etapas | R-002, R-003 |
| sobrecarga_de_instrucao_textual | R-002 |
| perda_do_fio_em_tarefas_longas | R-003 |
| dificuldade_de_manter_o_foco | R-004 |
| dificuldade_de_acompanhar_o_proprio_progresso | R-004 |
| dificuldade_com_problemas_de_texto | R-008 |
| dificuldade_de_representar_quantidades | R-008 |
| dificuldade_com_procedimentos_matematicos | R-009 |
| dificuldade_de_generalizar_estrategias | R-009 |
| baixo_interesse_na_tarefa | R-012 |
| dificuldade_de_conectar_o_conteudo_a_experiencias | R-012 |

R-001, R-005, R-006, R-007, R-010, R-011 e R-013 não têm `barreiras_sugeridas`: são proibições, avisos ou lacunas.
