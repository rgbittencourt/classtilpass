# Registro de decisões, hipóteses e pendências (atualizado em 2026-12-07)

Separa o que é decisão do dono do projeto, hipótese, evidência reportada, pendência e limitação. Itens marcados como reportados foram afirmados em sessões de trabalho anteriores e **não foram revalidados** neste registro. Para qualquer afirmação pública, reexecutar os testes e reler as fontes.

## Decisões do dono do projeto
- 2026-12-07: HTML→HTML, PPTX→PPTX e DOCX→DOCX. PDF oferece PDF adaptado ou DOCX editável reconstruído, por decisão explícita do professor. O original nunca é sobrescrito.
- 2026-12-07: HTML representa principalmente aulas geradas pelo ClassAtelier; exercícios, atividades e avaliações editáveis entram em DOCX; slides entram em PPTX; aulas e documentos fechados podem entrar em PDF.
- 2026-12-07: a seleção pode ser feita por condição/perfil (TDAH, autismo, dislexia, discalculia etc.) ou diretamente por barreira (leitura, visão, atenção, instruções, matemática etc.). A condição apenas pré-seleciona barreiras prováveis, que o professor confirma; não é diagnóstico nem receita automática.
- 2026-12-07: a única integração de conteúdo possível é com o ClassAtelier, para HTML. Não haverá integração de conteúdo com ClassAuthor, ClassElenchos, ClassAcervo, Drive ou outros aplicativos.
- Público: ensino fundamental, médio e superior.
- O escopo completo aprovado está em `docs/especificacao/ESCOPO-DO-PRODUTO.md`.
- Cada sugestão exibe a regra e o embasamento teórico. A IA não inventa evidência: os metadados vêm das regras e fontes cadastradas.
- A aplicação permite enviar arquivo, informar nível, objetivo e barreiras, revisar cada sugestão (aceitar, editar, rejeitar) e baixar a saída.
- A IA pode usar OpenAI e/ou Anthropic. A API tem custo separado das assinaturas. A chave fica em variável de ambiente no servidor, nunca no frontend nem no chat.
- Proteger dados de alunos e remover informações identificáveis. Considerar LGPD e consentimento antes de enviar a terceiros.
- 2026-12-06: a ferramenta pode oferecer uma adaptação mesmo que a evidência não a sustente, desde que informe: "A evidência levantada não sustenta esta adaptação." Isso muda R-001 e R-006 de proibição para opção marcada com aviso. `rules.yaml`, o guia de implementação e os testes ainda não refletem isso (tarefa de M1).
- Documentação e orientação para outra ferramenta de programação (Codex, Claude Code ou Manus) têm prioridade sobre novas funções.

## Hipóteses a confirmar com o professor
- Reescrever um enunciado pode alterar o objetivo de compreensão leitora.
- Um apoio visual na questão 10 da prova poderia revelar a resposta.
- A ordem de leitura e os títulos dos slides precisam de revisão humana.
- O uso de interesses do aluno pode mudar o construto avaliado.

## Evidências reportadas (não revalidadas)
- Leitor de PDF: prova de 4 páginas com 10 questões, subitens, opções, linhas de resposta e tabelas reconhecidos; tabelas não editáveis.
- Aulas em PDF: leitor funciona após ajustes; restam falsos títulos, fórmulas e legendas lidas como títulos e capitular separada. OCR e inspeção visual não testados.
- Slides: dois conjuntos de 58 slides com notas e figuras identificadas; o título não é o primeiro na ordem de leitura em 57 de 58 e nenhum slide tem marcador de título.
- 37 testes passaram em ambiente temporário com o esquema atualizado, mas ainda não publicado. 11 testes passaram em réplica enxuta da validação de dados. Nada disso rodou nos arquivos reais do repositório.
- DOCX gerado e testado só em ambiente temporário; não está no repositório.

## Estado do repositório
- Protótipo 0.3.x em `prototipo/` (maquete, sem IA).
- Commits anteriores reportados: `d6d73d6`, `7b7eab7`, `f7dfb90`, `87a40e5`, `89b10f2`, `27920f9`, `f8a9a6f`.
- Commits desta etapa: `4076d12` (README com fontes, guia, base teórica), `16acd18` (AGENTS.md, CLAUDE.md, COMO-VAI-FUNCIONAR, Claude Code, cobertura), `1b7acf9` (adaptações possíveis), `905e5d3` (links dos artigos).
- Inconsistência: o esquema publicado não aceita origem `pptx` nem tipos `rodape` e `nota`; testes novos e README de PPTX não foram enviados. Corrige-se em M0.
- `docs/design/INTERFACE.md` e `docs/arquitetura/ENTRADA-E-INTEGRACOES.md` ainda dizem que a saída é só PDF.

## Pendências
- Escolher provedor e modelo de IA; confirmar o envio de materiais a uma API externa.
- Hospedagem (GitHub Pages para a interface local; backend separado para IA e segredos) e escopos do Google Drive.
- Teoria e referências de R-002, R-004 e R-008 no `teorias.yaml`; críticas à carga cognitiva; aplicabilidade no ensino superior.
- Reconciliar o efeito de R-008 (0,47 em `rules.yaml` contra 0,54 do subconjunto de Gersten 2009).
- Cadastrar barreiras novas e fontes das condições levantadas; ler as fontes primárias.
- Atualizar o guia de implementação e os testes para a decisão sobre opções sem evidência.
- Acessibilidade das telas, consentimento e testes de ponta a ponta.

## Limitações
- Nenhuma fonte foi lida na íntegra; a maioria foi lida em resumo ou trecho.
- Não há estudo que teste adaptação de documento feita por IA com resultados de aprendizagem. A validação é um piloto futuro.
- A prova e os materiais reais do professor não estão no repositório e não devem estar.
- Saídas DOCX e PPTX nunca foram testadas no Word ou no PowerPoint nem com leitor de tela.
