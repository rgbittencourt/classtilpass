# Instruções para agentes de código (Codex, Claude Code, Manus ou similar)

Leia nesta ordem: este arquivo, `docs/especificacao/COMO-VAI-FUNCIONAR.md`, `docs/especificacao/MOTOR-DE-SUGESTOES.md`, `docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md`, `data/rules.yaml`, `data/regras-arquivo.yaml`, `modelo/README.md`.

## Objetivo

Construir o ClassTilpass: o professor envia um material que já existe (aula, atividade, exercícios ou prova), informa nível, objetivo de aprendizagem e barreiras, recebe sugestões de adaptação, decide uma a uma e baixa o material adaptado. A ferramenta não cria conteúdo do zero e não avalia alunos. Cada sugestão mostra a regra, o nível de evidência e as limitações, vindos de `data/rules.yaml` e nunca do texto da IA.

## Decisões já tomadas (não reabrir sem o dono do projeto)

- Formatos vinculados: **HTML→HTML, PPTX→PPTX e DOCX→DOCX**. PDF permite PDF adaptado ou DOCX editável reconstruído. PDF de slides não é lido. O original nunca é sobrescrito.
- A única integração de conteúdo possível é com o ClassAtelier, pelo HTML gerado por ele. Não integrar conteúdo com ClassAuthor, ClassElenchos, ClassAcervo, Drive ou outros aplicativos.
- O professor pode selecionar condições/perfis ou barreiras observadas. Condições apenas pré-selecionam barreiras para confirmação; nunca funcionam como diagnóstico ou receita automática.
- Atende ensino fundamental, médio e superior. A intensidade das adaptações depende da familiaridade da turma com o assunto (ver base teórica, efeito de reversão de expertise).
- Provedores de IA: OpenAI e/ou Anthropic, com chave do dono do projeto em variável de ambiente. O nome do modelo é configuração, não vai fixo no código.
- Histórico inicialmente local. Sem decisão sobre hospedagem institucional e consentimento para envio à IA; não decidir sozinho. Google Drive não integra o escopo aprovado.

## Invariantes (testes devem garantir)

1. Nenhuma mudança vale sem decisão do professor. Toda sugestão nasce `pendente`. Aceitar, editar ou rejeitar exige nome de quem validou e data.
2. Evidência, aplicabilidade, limitações e fontes vêm de `rules.yaml` e `teorias.yaml`. A IA nunca cita fonte nem afirma evidência.
3. Só blocos `editavel: true` mudam. Figura, fórmula, linha de resposta e rodapé nunca.
4. Sem dados de alunos no repositório, nos logs, nos prompts ou nos arquivos de teste. Interesses do aluno (R-012) só o mínimo, validados pelo professor, com consentimento (LGPD).
5. Chave de API só em variável de ambiente. Nunca em formulário, arquivo versionado ou log.
6. Em prova, toda mudança de enunciado traz alerta de que pode alterar o que a questão mede. A ferramenta nunca resolve a atividade nem dá a resposta, e nunca coloca exemplo resolvido do próprio item avaliado.
7. Regras de lacuna (R-005, R-011, R-013) só aparecem se o professor marcar, com o rótulo "sem evidência direta".
8. R-001 e R-006 são proibições: nada de estilo de aprendizagem, fonte "para dislexia", cor ou filtro como adaptação baseada em evidência.
9. O arquivo final é o original mais as mudanças aceitas. Nenhuma mudança silenciosa.
10. Reordenar leitura ou marcar título em slide só depois que o professor confirmar qual texto é o título.

## Estado do repositório (2026-12-11)

| Peça | Estado |
|---|---|
| `prototipo/` | Maquete de referência visual sincronizada com a versão 0.8.0; o fluxo funcional usa `templates/` e `prototipo/assets/app.css`. Inspeção em 390 px ainda pendente |
| `data/rules.yaml` | 22 regras em rascunho. R-014 a R-022 são práticas vindas de experiência real de atendimento a estudantes, separadas de evidência científica |
| `data/teorias.yaml` | 5 teorias e marcos (T-001 a T-005). R-002, R-004 e R-008 estão ligados à aprendizagem multimídia ou à autorregulação, sempre com relação indireta explicitada |
| `ferramentas/validar_dados.py` | Confere rules, teorias e sources.bib. Rodar antes de qualquer commit de dados |
| `modelo/material.schema.json` | Consistente com as quatro origens aprovadas e com os metadados usados por leitores, motor e geradores |
| `modelo/leitor_pdf.py`, `modelo/leitor_pptx.py` | Leitores iniciais com testes sintéticos e testes manuais anteriores documentados |
| `modelo/leitor_docx.py`, `modelo/leitor_html.py` | Leitores estruturais iniciais com localizadores dos elementos e testes sintéticos; ainda não testados com arquivos reais do professor/ClassAtelier |
| `modelo/test_*.py` | Há testes sintéticos do validador e dos leitores de PDF e PPTX; executar todos antes de publicar |
| Geradores DOCX e HTML | Primeira versão no repositório: aplicam somente decisões aprovadas, preservam o original e geram auditoria; falta testar com arquivos reais |
| Motor de sugestões | Seleção determinística, validação estrita e adaptadores para provedor simulado, OpenAI e Anthropic; ambas as integrações externas verificadas com entradas sintéticas |
| Aplicativo | Fluxo local funcional em `aplicativo.py`, com testes de integração de HTML, DOCX, PPTX e PDF e histórico em pasta ignorada pelo Git |
| Geradores | HTML, DOCX, PPTX e PDF implementados e integrados. PDF oferece também DOCX textual reconstruído. A saída recebe verificação textual pós-geração, hashes e alertas; a inspeção visual continua obrigatória |
| Acessibilidade | Base estrutural automatizada: atalho para o conteúdo, foco visível, rótulos programáticos, regiões de status/alerta, cabeçalhos de tabela e nomes acessíveis na revisão. Leitor de tela real e auditoria manual integral continuam pendentes |
| Qualidade pedagógica | Rubrica docente de dez dimensões preservada no código, mas desabilitada por decisão do proprietário. Não aparece, não bloqueia e não entra no relatório enquanto `CLASSTILPASS_QUALITY_RUBRIC=false` |
| Contexto pedagógico | objetivo opcional chega aos provedores; biblioteca de objetivos fica no navegador; os três níveis de conhecimento prévio retiram apoios progressivamente; interesses só atuam pela R-012; barreira livre só mapeia regras existentes |
| Práticas experienciais | v0.22.0: hierarquia, comandos, glossário, figuras acessíveis, formas de resposta, fórmulas/dados, legibilidade e equivalência textual entram com rótulo próprio e limites explícitos |
| Imagens | v0.22.0: provedor pode sugerir apoio visual; geração PNG pela OpenAI exige autorização separada, fica local e nunca é inserida automaticamente |
| Restrições e revisão | v0.23.0: práticas experienciais possuem listas explícitas de fazer/não fazer, verificações automáticas e conferências docentes; imagens podem ser regeneradas e substituídas somente na cópia local |
| Interface persistente | v0.23.1: a barra institucional inferior permanece fixa, com reserva de espaço no conteúdo inclusive em telas estreitas |
| Recuperação de falhas | v0.23.2: o formulário de barreiras é salvo antes da geração, restaurado após falhas e os provedores possuem tempo máximo sem retentativa oculta |
| Saída estruturada Anthropic | v0.23.3: a resposta usa JSON Schema garantido pela API, distingue truncamento e mantém recuperação conservadora para respostas antigas cercadas por texto |
| Materiais grandes na Anthropic | v0.23.4: blocos editáveis são divididos em lotes íntegros, processados em paralelo e reunidos antes da validação local |
| Priorização de propostas | v0.23.5: lotes de até cinco blocos, Haiku 5.5 para alto volume e no máximo uma adaptação relevante por bloco evitam explosão combinatória entre blocos e regras; materiais pequenos mantêm o Sonnet configurado |
| Ciclo de vida dos downloads | v0.23.6: guardar o pacote local não apaga o servidor; a remoção é explícita e, depois dela, os links de download desaparecem |
| Histórico realmente local | v0.23.7: a tela lê `ClassTilpass/trabalhos/ANO/.../registro.json` pelo File System Access API e oferece o adaptado e o relatório da pasta escolhida |

## Plano de construção

**M0. Consertar a consistência do modelo.** Atualizar `material.schema.json`: origens `pdf`, `html`, `pptx` e `docx`; tipos de bloco `rodape` (não editável) e `nota`; mudança com `justificativa` (texto) e `alertas` (lista de textos); `regra_id` com padrão `^[RA]-[0-9]{3}$` (famílias R e A); `origem.forma_id` opcional no bloco (identificador da forma no PPTX). Atualizar o leitor de PDF para a versão descrita no `modelo/README.md` (ignorar retângulo maior que 60% da página como tabela; margem pela moda das posições; título só por fonte maior ou negrito a partir de 14 pt, juntando linhas de título; fórmula por símbolos matemáticos). Construir leitores de HTML e DOCX que conservem identificadores estruturais. Testes alvo: validador, leitor de PDF e leitor de PPTX com arquivos sintéticos gerados na hora; depois leitores de HTML e DOCX.

**M1. Base teórica nos dados — concluído na versão 0.16.0.** T-004 (aprendizagem multimídia) e T-005 (autorregulação) foram migradas para `data/teorias.yaml`, com referências e limites de leitura registrados. R-002, R-004 e R-008 deixaram as lacunas teóricas e foram ligadas por relações explicitamente indiretas. R-008 passou a registrar o efeito 0,54 do subconjunto pertinente de 7 estudos, sem confundi-lo com o conjunto mais amplo de 12 estudos. O validador e o teste de regressão confirmam a consistência.

**M2. Geradores de DOCX e HTML.** Primeira versão implementada com auditoria e testes sintéticos. Próximo critério de aceite: testar em arquivos reais, comparar renderização e confirmar que somente mudanças aceitas ou editadas entram.

**M3. Motor de sugestões.** Núcleo, provedor simulado e adaptadores OpenAI/Anthropic implementados. Toda proposta inválida é descartada com motivo e nada passa de pendente sem ação do professor. O professor escolhe o provedor em cada adaptação; OpenAI e Anthropic exigem chave no ambiente e consentimento explícito antes do envio. As duas integrações foram verificadas com conteúdo sintético em 2026-12-07.

**M4. Aplicativo local.** Primeira versão funcional implementada em Flask: envio de PDF, HTML, PPTX ou DOCX; contexto pedagógico; condições/perfis e barreiras; escolha entre provedor simulado, OpenAI e Anthropic; consentimento explícito por execução; revisão individual; histórico local; auditoria e download. O fluxo completo de exportação está automatizado para os quatro formatos. A interface já foi inspecionada em tela larga e em 390 px.

**M5. Geradores.** Primeira versão completa: DOCX, HTML, PPTX e PDF editam uma cópia. PPTX registra avisos de layout. PDF remove realmente o texto substituído, mantém o novo selecionável, recusa texto que não cabe e adições sem espaço livre. Como alternativa, PDF pode gerar DOCX textual editável reconstruído, sem prometer fidelidade visual nem incorporação automática de figuras. Desde a versão 0.17.0, o relatório contém hashes do original e da saída e uma verificação textual pós-geração das mudanças aprovadas. Ainda falta validar com arquivos reais e comparar visualmente a renderização antes/depois no Word, PowerPoint e leitores de PDF.

**M6. Qualidade e piloto — em andamento.** As telas funcionais possuem base estrutural de acessibilidade, protegida por `test_acessibilidade.py`. A rubrica pedagógica criada na versão 0.19.0 foi desabilitada na versão 0.19.1 por decisão do proprietário; não deve reaparecer no fluxo sem nova autorização. O artigo testou o pacote completo, não cada função isolada. Ainda faltam testes manuais com VoiceOver/NVDA, auditoria automática integral de contraste, teste com professores, piloto com grupo controle e testes de retenção. Esta etapa não equivale a certificação WCAG nem prova a eficácia do ClassTilpass.

## Não fazer

- Não apresentar prática experiencial como evidência científica ou prescrição universal.
- Não gerar nem inserir imagem automaticamente: proposta, consentimento e revisão docente são obrigatórios.
- Não usar PDF de slides como entrada.
- Não gravar materiais dos professores no repositório. Fixtures são sintéticos.
- Não prometer em texto de interface o que a base teórica não sustenta. Use os textos de limitação das fichas.

## Como rodar o que existe

```
pip install pyyaml jsonschema pdfplumber python-pptx python-docx reportlab pillow
python ferramentas/validar_dados.py
python modelo/test_validar.py
python modelo/test_leitor_pdf.py
python modelo/test_leitor_pptx.py
python modelo/test_leitor_docx.py
python modelo/test_leitor_html.py
python geradores/test_gerar_docx.py
python geradores/test_gerar_html.py
python geradores/test_gerar_pptx.py
python geradores/test_gerar_pdf.py
python geradores/test_gerar_docx_de_pdf.py
python motor/test_motor.py
python motor/test_provedores.py
python test_aplicativo.py
python test_acessibilidade.py
python test_qualidade.py

# aplicativo local (abre em http://127.0.0.1:5000)
python aplicativo.py
```

## Pendências que dependem do dono do projeto

Hospedagem institucional e provedor; consentimento para envio à IA; contrastes abaixo de AA; quais barreiras e perfis entram na primeira versão (`profiles.yaml` ainda não existe); teste dos DOCX e PPTX gerados no Word e no PowerPoint.
