# Guia de implementação: o que implementar, baseado em quê (0.3, 2026-12-06)

Use esta tabela como contrato. Cada linha liga um comportamento obrigatório à regra, à base e ao teste. Fichas completas: `docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md`. Links das fontes: README, seção Fontes. Se uma linha divergir do que o dono do projeto pedir, o dono vence; registre a divergência. **Não invente base nem eleve nível de evidência.** Sem fonte na tabela, a regra não entra.

## 1. Adaptações (o que a IA propõe e o professor decide)

| Implementar | Regra | Baseado em | Condições e limites | Teste |
|---|---|---|---|---|
| Dividir enunciado em passos curtos numerados, uma ação por passo | R-003 | Carga cognitiva (Sweller 2011); análise de tarefa, NCAEP/AFIRM | Pedir familiaridade da turma; desligar por padrão se avançada (reversão de expertise, Kalyuga); em prova, alertar que os passos entregam a estratégia; nunca alterar ordem lógica; sem evidência para TDAH | Familiaridade avançada não envia R-003; em prova o alerta aparece |
| Propor organizador visual descrito em texto | R-002 | Princípio multimídia (Mayer); apoios visuais, NCAEP | Texto alternativo obrigatório se houver figura; em prova de leitura alertar que pode revelar a resposta | Alerta de construto em prova |
| Ponto de autoverificação ao fim de cada bloco | R-004 | Autorregulação e automonitoramento (meta-análises); Smith 2022; Moore 2018 | Não incluir em prova por padrão; avisar que é fragmento de uma prática que o professor precisa ensinar | Prova não recebe R-004 sem opção explícita |
| Representação visual em problema de matemática | R-008 | Gersten 2009 | Só em matemática; o professor prescreve a representação e ensina o uso; a ferramenta descreve, não gera imagem; conferir o efeito (0,47 em `rules.yaml` contra 0,54 do subconjunto) | Disciplina não matemática não recebe R-008 |
| Exemplo resolvido antes da prática | R-009 | Efeito do exemplo resolvido (Sweller e Cooper 1985); instrução explícita, Gersten 2009 | Pedir familiaridade: iniciante, exemplo completo; intermediária, passos parciais; avançada, não sugerir. O exemplo é problema paralelo com outros dados; nunca o item avaliado; nunca em prova | Em prova, R-009 não é enviada; exemplo nunca repete números do item |
| Trocar exemplos genéricos por exemplos de interesse | R-012 | Hidi e Renninger 2006; Lin 2024; Reber 2018 | Interesse indicado pelo aluno e validado pelo professor; manter conceito, dados e dificuldade; guardar o mínimo (LGPD); alertar em prova | Sem interesse informado, R-012 não roda |
| Opções sem evidência direta (tarefa encurtada para TDAH; formato para discalculia; reescrita em nível de leitura inferior) | R-005, R-011, R-013 | Lacuna registrada; Moore 2018; Haberstroh 2019; produto de referência | Só se o professor marcar; rótulo "sem evidência direta"; R-013 alerta que muda o construto em avaliação de leitura | Sem a opção marcada, nenhuma regra de lacuna é enviada |
| Destacar pergunta, dados e comando | R-014 | Experiência real de atendimento a estudantes | Não depender apenas de cor; não destacar pista ou resposta | Prova mantém números e recebe alerta de construto |
| Separar vários comandos | R-015 | Experiência real de atendimento a estudantes | Não fornecer o plano de resolução que estiver sendo avaliado | Cada comando permanece no item adaptado |
| Glossário contextual | R-016 | Experiência real de atendimento a estudantes | Só para termo que não for objeto da avaliação | Interface mostra o limite e exige decisão docente |
| Tornar figuras e gráficos acessíveis | R-017, R-021 | Experiência real de atendimento a estudantes | Contraste, rótulos, descrição e tabela equivalente; não revelar inferência avaliada | Texto alternativo obrigatório na sugestão visual |
| Registrar forma alternativa de resposta | R-018 | Experiência real de atendimento a estudantes | Só quando a modalidade não for o construto avaliado | Sempre nasce pendente |
| Separar fórmulas e dados | R-019 | Experiência real de atendimento a estudantes | Nunca acrescentar fórmula ausente se ela for avaliada | Valores originais preservados |
| Melhorar legibilidade | R-020 | Experiência real de atendimento a estudantes | Sem alegar que fonte especial trata dislexia; conferir paginação | Rótulo prática experiencial visível |
| Propor e gerar apoio visual | R-022 | Experiência real de atendimento a estudantes; geração por IA não validada | Sugestão apenas com escolha explícita; geração só após novo consentimento; PNG local, sem inserção automática | Sem `permitir_imagens`, R-022 não é enviada; imagem exige consentimento |

## 2. Proibições e avisos (sempre ativos)

| Implementar | Regra | Baseado em | Teste |
|---|---|---|---|
| Nunca usar estilo de aprendizagem como critério | R-001 | Pashler 2008; Aslaksen 2018 | Entrada "visual", "auditivo" ou "cinestésico" é recusada |
| Nunca apresentar fonte "para dislexia", cor ou filtro como adaptação baseada em evidência; aceitar fonte escolhida só como preferência pessoal | R-006 | Meta-análise de fontes; Wery 2017; Griffiths 2016; Suttle 2018 | Nenhuma sugestão cita fonte especial ou cor como benefício |
| Avisar que adaptar acesso não substitui instrução de leitura | R-007 | Galuschka 2014 | Aparece quando a barreira tocar leitura |
| Avisar que adaptar acesso não substitui intervenção em discalculia | R-010 | Haberstroh 2019 | Aparece quando a barreira tocar matemática |

## 3. Verificações do arquivo (independentes das barreiras)

Ver `data/regras-arquivo.yaml` (A-001 a A-008). Cada verificação aparece como diagnóstico e só corrige com confirmação, exceto as que o gerador de DOCX já cria corretas (A-005, A-007, A-008). Fontes: Microsoft, WIPO, SSA, Alberta, Illinois, Northeastern (README). Nível: `pratica_normativa`.

## 4. Comportamentos do produto

| Implementar | Baseado em | Teste |
|---|---|---|
| Mostrar nível de evidência, aplicabilidade, limitações e fontes de cada mudança, lidos de `rules.yaml`, nunca da IA | Princípio 3 (README) | Texto de evidência da tela igual ao do `rules.yaml`; resposta da IA com fonte inventada é descartada |
| Campo familiaridade da turma (iniciante, intermediária, avançada) obrigatório | Reversão de expertise (Kalyuga 2003) | Sem preencher, não envia |
| Alerta de construto em toda reescrita de prova | Princípio 2 (README); limites de R-012 e R-013 | Teste com tipo "prova" |
| Toda mudança nasce pendente; exportar exige nome e data | Princípio 5 | Mudança pendente nunca entra no arquivo |
| Entrada de slides só por PPTX; PDF de slides recusado | Teste com 58 slides (AGENTES.md) | PDF de slides gera mensagem clara |
| Reordenar leitura ou marcar título só após confirmação; renderizar antes e depois | Teste de reordenação (3 de 58 slides alterados) | Slide alterado fora do esperado gera aviso |
| Texto do material sai para o provedor de IA; avisar antes; sem dados de alunos | LGPD (README); cobrança e termos do provedor | Aviso visível; log sem texto de material |

## 5. Como o agente deve consultar as fontes

1. Abrir a ficha da regra em `BASE-TEORICA-POR-ADAPTACAO.md` e seguir **Obrigações da ferramenta**.
2. Abrir os links da seção Fontes do README e ler o trecho que sustenta o comportamento. Quase todas estão marcadas (R): ler antes de criar texto de interface que afirme efeito.
3. Se a fonte não sustentar o que a interface diria, usar o texto de limitação da ficha. Nunca arredondar "indireta" para "direta".
4. Ao achar fonte melhor ou contradição, registrar em `docs/design/` e avisar o dono do projeto. Não alterar `rules.yaml` por conta própria.
