# ClassTilpass

Adaptação de materiais, atividades e avaliações **já existentes** por barreiras de aprendizagem, com cada adaptação ligada a uma fonte científica ou normativa.

Parte do **Ecossistema Digital de Aprendizagem Class** (INOVALAB · IFSC).

> Status (2026-12-06): base de evidências, protótipo de interface (maquete), modelo interno e leitores de PDF e PPTX. **O aplicativo ainda não existe**; está especificado para ser construído por um agente de código. Comece por [`AGENTES.md`](AGENTES.md) e depois por [`docs/especificacao/GUIA-DE-IMPLEMENTACAO.md`](docs/especificacao/GUIA-DE-IMPLEMENTACAO.md), que diz o que implementar, baseado em quê.

## O que é

O professor entrega um material (aula, atividade, exercícios ou prova). O ClassTilpass devolve uma versão adaptada e, para cada mudança, informa **o que mudou, por quê e com base em qual fonte**. A ferramenta **não cria conteúdo do zero** e **não avalia**. Nada vale sem a decisão do professor.

| Ferramenta | Papel |
|---|---|
| ClassAuthor | cria (nunca será integrado ao ClassTilpass) |
| **ClassTilpass** | **adapta** |
| ClassElenchos | avalia (avaliação socrática) |
| ClassSaga | relata a trajetória |

Entrada: PDF para documentos e PPTX para slides. Saídas desejadas: DOCX, PPTX, PDF, XLSX e formatos do Google Drive. Atende ensino fundamental, médio e superior.

## Origem do nome

*Tilpass* vem do norueguês *tilpasse* ("adaptar"). A *tilpasset opplæring* (educação adaptada) é um princípio da escola norueguesa: o ensino deve ser adaptado às capacidades e condições de cada aluno, por meio de variação e adaptações dentro do grupo, com inclusão como princípio fundamental. Ver [Udir](https://www.udir.no/laring-og-trivsel/tilpasset-opplaring/) e [Udir, parte geral do currículo](https://www.udir.no/lk20/overordnet-del/3.-prinsipper-for-skolens-praksis/3.2-undervisning-og-tilpasset-opplaring/). Também: [Ministério da Educação de Israel, ensino adaptado](https://meyda.education.gov.il/files/Pop/0files/lemida-metukshevet/herom/Distance-Learning-Teaching.pdf).

## Princípios de projeto

1. **Adaptar por barreira, não por rótulo.** A entrada principal é a barreira observada pelo professor. Perfis por condição são atalhos que sugerem barreiras prováveis; o professor confirma, remove ou acrescenta. Laudo é entrada opcional. A política nacional de educação especial inclusiva dispensa laudo para matrícula e apoio (fontes na seção Normas). Numeração e texto legais devem ser conferidos nas fontes oficiais.
2. **Adaptar o acesso, não rebaixar o currículo.** Toda adaptação é de *acesso* (mesma habilidade avaliada, outro formato) ou *curricular* (muda o que se avalia). A ferramenta avisa quando uma mudança altera o que a questão mede.
3. **Toda regra tem fonte.** Nenhuma adaptação entra sem referência e nível de evidência (ver `docs/evidence/POLITICA.md`). O embasamento mostrado vem dos dados do repositório, nunca da IA.
4. **Sem estilos de aprendizagem.** Classificar alunos como visuais, auditivos ou cinestésicos para escolher o formato não tem respaldo em evidência e fica fora da ferramenta.
5. **Professor no circuito.** Nada é aplicado sem revisão e aprovação docente.
6. **Privacidade.** Dados de saúde são sensíveis (LGPD). Dados de alunos não ficam neste repositório.

## Três eixos de adaptação

- **Acessibilidade:** remover obstáculos sem reduzir o conteúdo.
- **Instrução (andaimes):** exemplos resolvidos, etapas explícitas, prática com feedback.
- **Engajamento:** exemplos ligados aos interesses do aluno.

Somam-se verificações técnicas do arquivo (títulos, ordem de leitura, texto alternativo, tabelas, tamanho de fonte), em `data/regras-arquivo.yaml`.

## Limite honesto da evidência

Há evidência para **práticas pedagógicas específicas**. Não há, nas fontes levantadas, estudo que teste uma ferramenta de IA como esta, com adaptação por barreira, em alunos com TDAH, dislexia, TEA ou discalculia e com resultados de aprendizagem controlados. Essa validação é uma etapa do projeto (piloto com grupo controle e testes de retenção). **Nenhuma fonte abaixo foi lida na íntegra pelo levantamento atual**: as marcadas (R) foram lidas só em resumo ou trecho de busca; as marcadas (P) em parte. Ler a fonte primária antes de qualquer afirmação pública ou de subir o nível de uma regra.

## Fontes que embasam a ferramenta

Legenda: (R) resumo ou trecho; (P) leitura parcial; (S) fonte secundária ou de baixa confiança; (c) dados bibliográficos a confirmar. Detalhes de uso por regra: [`docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md`](docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md). Registro bibliográfico: `docs/evidence/sources.bib`.

### Para as regras de adaptação (data/rules.yaml)

- **R-001 (não usar estilos de aprendizagem):** Pashler et al. 2008 [doi](https://doi.org/10.1111/j.1539-6053.2009.01038.x) (P); Aslaksen e Lorås 2018 [doi](https://doi.org/10.3389/fpsyg.2018.01538) (P); apoio secundário: [PMC5366351](https://pmc.ncbi.nlm.nih.gov/articles/PMC5366351/) (S), [In-Mind](https://www.in-mind.org/article/learning-styles-why-they-dont-exist-but-still-persist) (S), [Hendrick, newsletter](https://carlhendrick.substack.com/p/the-learning-styles-illusion-debunking) (S; localizar as meta-análises primárias).
- **R-002 apoios visuais e R-003 passos curtos (autismo):** NCAEP 2020, Steinbrenner et al. [relatório](https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf) (P); Hume et al. 2021 [doi](https://doi.org/10.1007/s10803-020-04844-2) (P); AFIRM [apoios visuais](https://afirm.fpg.unc.edu/wp-content/uploads/Visual-Supports-Brief-Packet.pdf) (S), [análise de tarefa](https://files.eric.ed.gov/fulltext/ED595409.pdf) (S, 2016), [módulos](https://afirm.fpg.unc.edu/afirm-modules/afirm/) (S); [VKC tip sheet](https://vkc.vumc.org/assets/files/tipsheets/ebptreatasdtips-educators.pdf) (S); [PMC9620685](https://pmc.ncbi.nlm.nih.gov/articles/PMC9620685/) e [PMC8189952](https://pmc.ncbi.nlm.nih.gov/articles/PMC8189952/) (S).
- **R-003, R-004, R-005 (TDAH e autogerenciamento):** Moore et al. 2018 [doi](https://doi.org/10.1002/rev3.3149) (P); Smith, Thompson e Maynard 2022 [doi](https://doi.org/10.1002/cl2.1223) (P); Pyle e Fabiano 2017 [doi](https://doi.org/10.1177/0014402917706370) (c); meta-análise de cartão de relatório diário 2017 [doi](https://doi.org/10.1177/1087054717734646) (c); [School-Based Interventions for ADHD, ERIC EJ1194788](https://eric.ed.gov/?id=EJ1194788) (S, confirmar g = 0,37 e 0,62); [Classroom interventions for children with ADHD](https://research.rug.nl/en/publications/classroom-interventions-for-children-with-adhd/) (S).
- **R-006 (fontes para dislexia, cores) e R-007 (instrução fonética):** Azzarello et al. 2026 [PDF](https://strathprints.strath.ac.uk/97732/1/Azzarello-etal-AD-2026-Does-font-improve-reading-in-dyslexic-children-meta-analysis.pdf) (R, c); Wery e Diliberto 2017 [PMC5629233](https://pmc.ncbi.nlm.nih.gov/articles/PMC5629233/) (P); Griffiths et al. 2016 [doi](https://doi.org/10.1111/opo.12316) (c); Suttle et al. 2018 [doi](https://doi.org/10.1111/cxo.12676) (c); Galuschka et al. 2014 [PubMed 24587110](https://pubmed.ncbi.nlm.nih.gov/24587110/) (c); [revisão de tecnologia para dislexia](https://kwpublications.com/papers_submitted/9669/technology-based-interventions-for-dyslexic-children-a-systematic-literature-review-slr.pdf) (S, baixa confiança; não usar em regra).
- **R-008, R-009 (matemática):** Gersten et al. 2009 [doi](https://doi.org/10.3102/0034654309334431), [ERIC ED521890](https://files.eric.ed.gov/fulltext/ED521890.pdf), [versão ED612790](https://files.eric.ed.gov/fulltext/ED612790.pdf) (R); meta-análise de visualizações em matemática 2024 [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1747938X24000484) (R); WWC, Fuchs et al. 2021, [ED626253](https://eric.ed.gov/?id=ED626253) (R, só resumo; guia completo ED611018 a ler).
- **R-010, R-011 (discalculia):** Haberstroh e Schulte-Körne 2019 [doi](https://doi.org/10.3238/arztebl.2019.0107), [PMC6440373](https://pmc.ncbi.nlm.nih.gov/articles/PMC6440373/) (P); Holman 2023 [ERIC EJ1401956](https://files.eric.ed.gov/fulltext/EJ1401956.pdf) (P; revisão de um único autor).
- **R-012 (interesses):** Lin et al. 2024 [doi](https://doi.org/10.1007/s10648-024-09933-7) (R, acesso pago); Reber, Canning e Harackiewicz 2018 [PMC6715310](https://pmc.ncbi.nlm.nih.gov/articles/PMC6715310/) (P); Hidi e Renninger 2006 [doi](https://doi.org/10.1207/s15326985ep4102_4) (R).
- **R-012 e R-013, sistema de referência (produto):** Google Research, [Learn Your Way](https://research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai/) (S, equipe do produto); LearnLM Team 2025, [arXiv 2509.13348](https://arxiv.org/abs/2509.13348) (P; 60 estudantes, uma sessão, comparador passivo, não revisado por pares até onde foi verificado); [Frontiers in AI 2026](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1783117/full) (R, rever); [scoping review de IA generativa na educação](https://www.sciencedirect.com/science/article/pii/S2666920X25000773) (R).

### Teorias de base (data/teorias.yaml e BASE-TEORICA)

- **Carga cognitiva:** Sweller, Ayres e Kalyuga 2011 [doi](https://doi.org/10.1007/978-1-4419-8126-4); Sweller, van Merriënboer e Paas 2019 [doi](https://doi.org/10.1007/s10648-019-09465-5); Sweller e Cooper 1985 [doi](https://doi.org/10.1207/s1532690xci0201_3) (referências obtidas por citação, conferir); [guia CESE 2017](https://education.nsw.gov.au/content/dam/main-education/about-us/educational-data/cese/2017-cognitive-load-theory-practice-guide.pdf) (S, política educacional).
- **Reversão de expertise:** Kalyuga, [The expertise reversal effect](https://ro.uow.edu.au/ndownloader/files/50479548) (R) e [Kalyuga 2007](https://www.uky.edu/~gmswan3/EDC608/Kalyuga2007_Article_ExpertiseReversalEffectAndItsI.pdf) (R).
- **Críticas à carga cognitiva:** Kalyuga e Plass, [Rethinking Cognitive Load Theory, capítulo de críticas](https://academic.oup.com/book/60661/chapter/526387500) (R); [crítica filosófica e neurobiológica, 2025](https://www.tandfonline.com/doi/full/10.1080/00131857.2024.2441389) (R); [Beyond Cognitive Load Theory, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12839043/) (R); [crítica às premissas sobre pensamento crítico](https://www.sciencedirect.com/science/article/abs/pii/S1871187121001905) (R).
- **Aprendizagem multimídia (Mayer):** [princípios, resumo do autor](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf) (R); [Mayer 2017](https://onlinelibrary.wiley.com/doi/10.1111/jcal.12197) (R); [meta-análise da pesquisa de Mayer](https://experts.illinois.edu/en/publications/a-meta-analysis-of-richard-mayers-multimedia-learning-research-se/) (R).
- **Autorregulação e automonitoramento:** [automonitoramento e desempenho](https://www.sciencedirect.com/science/article/pii/S0883035522000179) (R); [intervenções de autorregulação, 46 estudos](https://link.springer.com/article/10.1007/s11409-022-09311-0) (R); [autorregulação em ambientes online e mistos](https://www.tandfonline.com/doi/full/10.1080/0144929X.2022.2151935) (R).
- **Desenho Universal para a Aprendizagem:** [meta-análise 2023](https://www.tandfonline.com/doi/full/10.1080/2331186X.2023.2218191) (R); [revisão em STEM 2026](https://www.mdpi.com/2073-431x/15/7/433) (R); [ensino superior, 17 estudos](https://www.scirp.net/journal/paperinformation?paperid=84751) (R, S); [estudantes neurodivergentes no superior](https://researchers.mq.edu.au/en/publications/universal-design-for-learning-in-higher-education-and-its-impact-/) (R).

### Acessibilidade do arquivo (data/regras-arquivo.yaml)

[Microsoft, Word acessível](https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities); [Microsoft, PowerPoint acessível](https://support.microsoft.com/pt-br/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities); [Microsoft, painel de ordem de leitura](https://support.microsoft.com/en-us/powerpoint/make-slides-easier-to-read-by-using-the-reading-order-pane); [WIPO, Word e PDF acessíveis](https://www.wipo.int/documents/d/accessibility/docs-accessible-word-and-pdf-creation.pdf); [SSA, lista de PowerPoint](https://www.ssa.gov/accessibility/checklists/MS_PowerPoint_508_Compliance_Checklist.pdf); [Alberta, PowerPoint acessível](https://www.alberta.ca/system/files/psc-myaps-guide-accessible-powerpoint.pdf); [Illinois, Word](https://doit.illinois.gov/initiatives/accessibility/guides/word.html); [Northeastern, lista de Word](https://digital-accessibility.northeastern.edu/document-accessibility-checklist-microsoft-word/) (S). Todas (R). Não substituem norma brasileira nem WCAG, não consultadas.

### Normas e política (Brasil)

[MEC Normas](https://mecnormas.mec.gov.br/pesquisa/detalhar/11240) (conferir o texto oficial); [MEC, ações para educação inclusiva](https://www.gov.br/mec/pt-br/assuntos/noticias/2026/dezembro/conheca-as-acoes-do-mec-para-garantir-educacao-inclusiva); [Brasil de Fato, decreto que dispensa laudo](https://www.brasildefato.com.br/2025/10/24/decreto-que-dispensa-laudo-medico-para-inclusao-nas-escolas-elimina-barreira-historica-diz-pedagoga/) (S, jornalística; confirmar número e texto do decreto e da portaria no diário oficial). Ver também `data/normas.yaml`.

### Cobrança das APIs de IA

[OpenAI, cobrança do ChatGPT e da API](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform); [Claude, API cobrada à parte do plano](https://support.claude.com/en/articles/9876003-why-is-claude-api-usage-billed-separately-from-my-paid-claude-plan).

## Estrutura

```
AGENTES.md           instruções para agentes de código
/docs/especificacao  guia de implementação, motor de sugestões, como vai funcionar
/docs/evidence       política de evidências, fontes, base teórica
/docs/normas         normas
/docs/design         decisões de projeto e interface
/docs/arquitetura    hospedagem e integrações
/data                rules.yaml, teorias.yaml, regras-arquivo.yaml, normas.yaml
/modelo              esquema do material, leitores de PDF e PPTX, validador, testes
/ferramentas         verificação de consistência dos dados
/prototipo           maquete da interface (HTML estático)
```

## Próximos passos

Ver o plano M0 a M6 em [`AGENTES.md`](AGENTES.md).
