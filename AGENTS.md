# AGENTS.md (ClassTilpass)

Este arquivo existe porque o Codex e o Claude Code procuram o nome AGENTS.md. O plano completo está em [`AGENTES.md`](AGENTES.md): **leia-o primeiro** (decisões, estado do repositório, marcos M0 a M6). Depois leia [`docs/especificacao/GUIA-DE-IMPLEMENTACAO.md`](docs/especificacao/GUIA-DE-IMPLEMENTACAO.md), que diz o que implementar, baseado em quê.

## Regras inegociáveis

1. Nenhuma mudança vale sem decisão do professor. Toda sugestão nasce `pendente`.
2. Evidência, limitações e fontes vêm de `data/rules.yaml` e `data/teorias.yaml`, nunca do texto da IA.
3. Só blocos `editavel: true` mudam. Figura, fórmula, linha de resposta e rodapé nunca.
4. Sem dados de alunos no repositório, nos logs, nos prompts ou nos testes. Fixtures são sintéticos. Materiais reais do professor ficam fora do Git (pasta `local/`, ignorada).
5. Chave de API só em variável de ambiente. Nunca em arquivo versionado, formulário ou log.
6. Em prova, toda reescrita de enunciado traz alerta de construto. Nunca resolver a atividade nem usar o item avaliado como exemplo resolvido.
7. Regras de lacuna (R-005, R-011, R-013) e qualquer adaptação sem evidência só por opção do professor, com o aviso fixo: "A evidência levantada não sustenta esta adaptação."
8. R-001 e R-006: por decisão do dono (2026-12-06), podem ser oferecidas apenas como opção explícita com o aviso fixo, nunca como padrão nem como adaptação baseada em evidência. Enquanto `rules.yaml` e os testes não forem atualizados (tarefa de M1), o motor as trata como proibição.
9. Formatos vinculados: HTML→HTML, PPTX→PPTX e DOCX→DOCX; PDF oferece PDF adaptado ou DOCX editável reconstruído. O original nunca é sobrescrito. A única integração de conteúdo possível é com o ClassAtelier, pelo HTML; os demais aplicativos não são origem nem destino.
10. Regras científicas exigem fonte primária. Por decisão do proprietário em 2026-12-15, práticas vindas de experiência real podem entrar como `pratica_experiencial`, com origem, limites e revisão docente, sem serem apresentadas como evidência científica.

## Mapa dos documentos

| Para saber | Leia |
|---|---|
| Visão geral em uma página | `docs/RESUMO-EXECUTIVO.md` |
| O que construir e em que ordem | `AGENTES.md` |
| Decisões, hipóteses, pendências e limites | `docs/design/REGISTRO-DE-DECISOES.md` |
| O que implementar, baseado em quê | `docs/especificacao/GUIA-DE-IMPLEMENTACAO.md` |
| Fluxo do professor, telas, saídas | `docs/especificacao/COMO-VAI-FUNCIONAR.md` |
| Pedido à IA e validação da resposta | `docs/especificacao/MOTOR-DE-SUGESTOES.md` |
| Teoria e limites de cada regra | `docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md` |
| O que cada regra cobre por condição | `docs/evidence/COBERTURA-POR-CONDICAO.md` |
| Adaptações possíveis por condição e barreira | `docs/evidence/ADAPTACOES-POSSIVEIS-POR-CONDICAO.md` |
| Links dos artigos por condição | `docs/evidence/LINKS-DOS-ARTIGOS.md` |
| Links de todas as fontes de regras e teorias | `README.md`, seção Fontes |
| Verificações técnicas do arquivo | `data/regras-arquivo.yaml` |
| Configurar o Claude Code | `docs/especificacao/CLAUDE-CODE-ESTRUTURA.md` |

## Regras de adaptação R-001 a R-022

| Regra | Tipo | O que faz | Nível (rules.yaml) |
|---|---|---|---|
| R-001 | não aplicar | Não escolher formato por estilo de aprendizagem | sem respaldo |
| R-002 | acessibilidade | Apoios visuais | forte, indireta |
| R-003 | instrução | Passos curtos numerados | forte, indireta |
| R-004 | instrução | Autoverificação ao fim de cada bloco | moderado, indireta |
| R-005 | lacuna | Tarefa encurtada ou reorganizada para TDAH | lacuna |
| R-006 | não aplicar | Sem fontes "para dislexia", cores ou filtros como adaptação baseada em evidência | sem respaldo |
| R-007 | aviso | Acesso não substitui instrução de leitura | forte, direta |
| R-008 | instrução | Representação visual em matemática, prescrita pelo professor | moderado, indireta |
| R-009 | instrução | Exemplo resolvido (problema paralelo; nunca em prova) | moderado, indireta |
| R-010 | aviso | Acesso não substitui intervenção em discalculia | moderado, direta |
| R-011 | lacuna | Formato de documento para discalculia | lacuna |
| R-012 | contexto | Exemplos ligados a interesses validados pelo professor | moderado, indireta |
| R-013 | lacuna | Reescrita em nível de leitura inferior | lacuna |
| R-014 | acessibilidade | Destacar pergunta, dados e comando sem dar pistas | prática experiencial |
| R-015 | instrução | Separar comandos e produtos esperados | prática experiencial |
| R-016 | linguagem | Glossário contextual, se o termo não for avaliado | prática experiencial |
| R-017 | acessibilidade | Figura, diagrama ou gráfico acessível | prática experiencial |
| R-018 | acomodação | Formas alternativas de resposta autorizadas | prática experiencial |
| R-019 | apresentação | Fórmulas e dados em blocos separados | prática experiencial |
| R-020 | apresentação | Legibilidade sem alegar fonte especial | prática experiencial |
| R-021 | acessibilidade | Equivalência textual de informação visual | prática experiencial |
| R-022 | multimídia | Imagem opcional, gerada só por solicitação do professor | prática experiencial |

Ficha completa de cada uma, com base, limites, níveis de ensino e obrigações: `docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md`.

## Comandos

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

# aplicativo local (http://127.0.0.1:5000)
python aplicativo.py
```

## Primeira tarefa

Marco M0 de `AGENTES.md`: tornar o esquema, os leitores e os testes consistentes entre si. Rode os testes antes e depois.
