# Base teórica por adaptação (rascunho 0.3, 2026-12-06)

## Como ler

- **Teoria** explica por que uma adaptação poderia funcionar. **Evidência empírica** mostra efeito em estudos. Nenhuma das duas prova que a ferramenta funciona. Não há, nas fontes levantadas, ensaio da ferramenta ou de adaptação feita por IA com resultado de aprendizagem.
- **Limite do levantamento:** as fontes desta versão foram lidas só em resumo ou trecho de busca; nenhuma na íntegra. As relações entre teoria e regra são interpretação do projeto, não afirmação dos autores. Links: README, seção Fontes.
- Níveis de evidência e aplicabilidade (direta ou indireta): `docs/evidence/POLITICA.md`.
- Cada ficha termina com **Obrigações da ferramenta**.

## 1. Teorias de base

**T-001 Carga cognitiva** (Sweller, Ayres e Kalyuga, 2011). A memória de trabalho é limitada; reduzir carga que não contribui para aprender ajuda, principalmente com pouco conhecimento prévio. Efeitos: exemplo resolvido (Sweller e Cooper, 1985) e **reversão de expertise**: o que ajuda iniciantes perde efeito, ou atrapalha, com quem já sabe; o exemplo deve ser retirado aos poucos e dar lugar a problemas ([Kalyuga, 2003](https://ro.uow.edu.au/ndownloader/files/50479548); [Kalyuga, 2007](https://www.uky.edu/~gmswan3/EDC608/Kalyuga2007_Article_ExpertiseReversalEffectAndItsI.pdf)). Críticas: as cargas intrínseca, extrínseca e pertinente são pouco claras e aplicadas depois do fato, a medição é difícil e há pouca atenção a motivação e autorregulação ([Kalyuga e Plass](https://academic.oup.com/book/60661/chapter/526387500)); escopo restrito à gestão da memória, com risco de ambiente estéril ([2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12839043/)); uma crítica forte fala em deriva da teoria ([2025](https://www.tandfonline.com/doi/full/10.1080/00131857.2024.2441389), só resumo). Uso no projeto: **regra prática**, não lei; menos carga nem sempre é melhor.

**T-002 Interesse em quatro fases** (Hidi e Renninger, 2006). Modelo de motivação, não de desempenho.

**T-003 Desenho Universal para a Aprendizagem.** Marco de planejamento; não sustenta regra específica. Eficácia heterogênea: [meta-análise de 13 estudos](https://www.tandfonline.com/doi/full/10.1080/2331186X.2023.2218191) com efeito agregado 3,56 (IC 95% 1,03 a 6,08), grande heterogeneidade e efeitos de 0,33 a 13,18, que pedem cautela. No superior: [17 estudos pós-secundários, 15 positivos](https://www.scirp.net/journal/paperinformation?paperid=84751); [estudantes neurodivergentes](https://researchers.mq.edu.au/en/publications/universal-design-for-learning-in-higher-education-and-its-impact-/): eficácia limitada pelo pouco conhecimento da equipe.

**T-004 Aprendizagem multimídia** (Mayer). Aprende-se mais com palavras e gráficos que só com palavras. Mediana d = 1,35 em 13 comparações com teste de transferência ([resumo do autor](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)); efeito maior para quem sabe pouco que para quem sabe muito ([Mayer 2017](https://onlinelibrary.wiley.com/doi/10.1111/jcal.12197)); [meta-análise da pesquisa de Mayer](https://experts.illinois.edu/en/publications/a-meta-analysis-of-richard-mayers-multimedia-learning-research-se/): efeito geral g = 0,37, com os maiores efeitos para retirar detalhes decorativos, modalidade, personalização, multimídia e autoexplicação. Cautela: estudos do grupo do próprio autor.

**T-005 Autorregulação e automonitoramento.** [Meta-análise de 30 anos](https://www.sciencedirect.com/science/article/pii/S0883035522000179) (Reid, Trout e Schartz, 2005, citada em resumo): efeito em comportamento e desempenho. [46 estudos](https://link.springer.com/article/10.1007/s11409-022-09311-0): intervenções melhoram leitura, escrita e matemática de crianças e adolescentes. [Ambientes online e mistos](https://www.tandfonline.com/doi/full/10.1080/0144929X.2022.2151935): efeito moderado de 0,69 em todos os níveis, inclusive superior.

## 2. Fichas das regras

### R-001 e R-006. Não aplicar (estilos de aprendizagem; fontes para dislexia, cores)
- **Base:** Pashler 2008 e Aslaksen 2018; meta-análise de 15 estudos sobre fontes especiais (g = -0,04); Wery 2017; Griffiths 2016; Suttle 2018.
- **Não sustenta:** que várias formas de apresentar sejam inúteis; nem tamanho de fonte, espaçamento ou largura de linha, que não foram avaliados.
- **Níveis:** os três.
- **Obrigações:** nunca usar estilo como critério; aceitar fonte escolhida só como preferência pessoal; o motor envia estas regras como proibições.

### R-002. Apoios visuais
- **Fazer:** organizadores gráficos, instruções em formato visual, sequência visual das etapas.
- **Base:** prática baseada em evidência para autismo (NCAEP, forte, indireta) e T-004.
- **Não sustenta:** figura inserida por IA em documento; TDAH e dislexia (não levantados); gráfico decorativo (retirar detalhes decorativos tem efeito grande, segundo T-004).
- **Níveis:** fundamental e médio: sim. Superior: efeito menor em quem já sabe; padrão só se a familiaridade não for avançada.
- **Obrigações:** a primeira versão **não gera imagem**: propõe organizadores em texto (lista numerada, tabela) e descreve o apoio visual para o professor criar ou escolher; exigir texto alternativo; em prova de leitura, alertar que o apoio pode revelar a resposta.

### R-003. Passos curtos e numerados
- **Fazer:** dividir tarefas com várias etapas, uma ação por passo.
- **Base:** T-001 e análise de tarefa (NCAEP, autismo; procedimento de ensino, não reformatação de enunciado).
- **Não sustenta:** TDAH (R-005); equivalência entre reformatar enunciado e ensinar por passos (é analogia).
- **Níveis:** fundamental e médio: sim. Superior ou familiaridade avançada: pode ser redundante (reversão de expertise); desligar por padrão.
- **Obrigações:** perguntar a familiaridade; manter a ordem lógica; **em prova, alertar que dividir em passos entrega a estratégia e pode mudar o que a questão avalia**.

### R-004. Autoverificação
- **Fazer:** ponto de autoverificação ao fim de cada bloco e espaço para registrar o progresso.
- **Base:** T-005; Smith 2022; Moore 2018.
- **Não sustenta:** TDAH especificamente; que uma caixa de verificação substitua o treino de autogerenciamento (o professor precisa ensinar e acompanhar). A maior parte dos estudos é de caso único.
- **Níveis:** fundamental e médio: sim. Superior: como pontos de checagem; há evidência de autorregulação em ensino superior online.
- **Obrigações:** não incluir em prova por padrão (mexe nas condições da avaliação); incluir em atividade e exercícios; avisar que é fragmento da prática.

### R-005. Lacuna: tarefas encurtadas ou reorganizadas para TDAH
- **Base:** nenhuma direta; um único estudo sobre modificação de tarefas em Moore 2018.
- **Obrigações:** só por opção do professor, rótulo "sem evidência direta". Lacuna não é ineficácia.

### R-007. Aviso: acesso não substitui instrução de leitura
- **Base:** Galuschka 2014: só a instrução fonética teve eficácia confirmada; efeito pequeno (g' = 0,32).
- **Obrigações:** exibir quando a barreira tocar leitura ou decodificação.

### R-008. Representação visual em matemática
- **Fazer:** diagrama, esquema, desenho ou reta numérica ligados ao enunciado; o professor ensina a escolher e usar.
- **Base:** [Gersten 2009](https://files.eric.ed.gov/fulltext/ED521890.pdf): 42 intervenções; visuais (12 estudos) ajudam; ganho maior quando o professor **prescreve** a representação que quando o aluno escolhe; maior em pacote de instrução; no subconjunto com uso do professor e depois obrigatório do aluno (7 estudos, problemas de texto), efeito médio 0,54 (0,11 a 1,39). [Meta-análise de 2024](https://www.sciencedirect.com/science/article/pii/S1747938X24000484): efeitos positivos e duradouros em várias idades (só resumo).
- **Dado usado na regra:** o subconjunto em que o professor usou a representação e depois exigiu seu uso pelo aluno em problemas de texto registrou efeito médio 0,54 (7 estudos; amplitude 0,11 a 1,39). O conjunto mais amplo de 12 estudos não deve ser confundido com esse subconjunto.
- **Não sustenta:** discalculia; o diagrama no papel é parte da prática de ensino.
- **Níveis:** fundamental e médio: sim. Superior: sem evidência específica lida.
- **Obrigações:** só em matemática; a ferramenta descreve o diagrama e o professor decide e ensina; não gerar imagem; em prova, alertar se o diagrama entregar o método.

### R-009. Exemplo resolvido antes da prática
- **Fazer:** exemplo em passos explícitos, com o que fazer e por quê.
- **Base:** T-001 (efeito do exemplo resolvido); instrução explícita em Gersten 2009 (g = 1,22; 11 estudos; grande variação).
- **Não sustenta:** que um exemplo escrito equivalha à sequência conduzida pelo professor. Crítica: o exemplo de especialista pode conviver com concepções erradas anteriores.
- **Níveis:** iniciantes em qualquer nível. Intermediários: passos parciais, com retirada gradual. Avançados: não sugerir; a vantagem some e resolver problemas passa a ser melhor.
- **Obrigações:** perguntar a familiaridade; **o exemplo nunca é o item avaliado: problema paralelo com outros dados**; nunca em prova.

### R-010. Aviso: acesso não substitui intervenção em discalculia
- **Base:** diretriz alemã (Haberstroh e Schulte-Körne 2019); contexto alemão; efeito 0,52 sem número de estudos lido.
- **Obrigações:** exibir quando a barreira tocar matemática ou quantidades.

### R-011. Lacuna: formato de documento para discalculia
- **Base:** nenhuma sobre adaptação de documentos. Só por opção do professor, rótulo "sem evidência direta".

### R-012. Exemplos ligados a interesses
- **Fazer:** trocar exemplos genéricos por exemplos de interesse indicado pelo aluno e validado pelo professor, mantendo conceito, dados e dificuldade.
- **Base:** T-002; Lin 2024 (retenção g = 0,48; transferência g = 0,36; só resumo); Reber 2018; `rules.yaml` traz as limitações, incluindo estudo único de IA generativa feito pela equipe do produto.
- **Não sustenta:** alunos com deficiência ou transtornos; pode ser oposto em alunos com alto desempenho percebido.
- **Níveis:** os três. No superior, o análogo é o contexto profissional ou do curso (inferência do projeto, sem fonte).
- **Obrigações:** guardar o mínimo (LGPD); em prova, sinalizar que a troca pode alterar dificuldade ou construto; o professor valida o interesse.

### R-013. Lacuna: reescrever em nível de leitura inferior
- **Base:** nenhuma além de descrição de produto. Só por opção do professor, com alerta de que muda o construto em avaliações de leitura e pode rebaixar o currículo.

## 3. Quadro por nível de ensino

| Regra | Fundamental | Médio | Superior |
|---|---|---|---|
| R-002 | sim | sim | se a familiaridade não for avançada |
| R-003 | sim | sim | desligada por padrão |
| R-004 | sim | sim | como pontos de checagem |
| R-008 | sim | sim | evidência específica não lida |
| R-009 | iniciantes | iniciantes | só iniciantes na área; retirada gradual |
| R-012 | sim | sim | contexto do curso (inferência) |

A maior parte da evidência vem de crianças e de estudantes com dificuldades. A aplicabilidade ao superior foi levantada só no que as buscas trouxeram (reversão de expertise, UDL, autorregulação) e continua incompleta.

## 4. Ainda não levantado

Leitura integral das fontes; evidência de R-002 em TDAH e dislexia; de R-004 e R-008 no superior; tempo estendido e leitura em voz alta (citados no README antigo); adaptação de documentos feita por IA; normas brasileiras de acessibilidade em documentos; diretrizes de contraste. A seção de críticas de T-001 não substitui uma revisão.
