# Modelo interno do material (rascunho 0.2)

Esquema JSON do modelo descrito em [`docs/arquitetura/ENTRADA-E-INTEGRACOES.md`](../docs/arquitetura/ENTRADA-E-INTEGRACOES.md) e [`HOSPEDAGEM-E-FUNCIONAMENTO.md`](../docs/arquitetura/HOSPEDAGEM-E-FUNCIONAMENTO.md).

| Arquivo | Para que serve |
|---|---|
| `material.schema.json` | esquema (JSON Schema 2020-12) |
| `exemplos/atividade-fracoes.json` | material de exemplo, com dados fictícios |
| `validar.py` | valida o esquema e confere referências entre blocos e mudanças |
| `leitor_pdf.py` | lê um PDF com texto selecionável e gera o material |
| `leitor_pptx.py` | lê slides e preserva os identificadores das formas |
| `leitor_docx.py` | lê parágrafos, listas, tabelas, figuras e rodapés de um DOCX |
| `leitor_html.py` | lê a estrutura textual de HTML, inclusive do ClassAtelier |
| `test_validar.py` | testes do esquema e das conferências |
| `test_leitor_pdf.py` | testes do leitor, com um PDF sintético gerado na hora |

## Como usar

```
pip install jsonschema pdfplumber reportlab python-pptx python-docx pillow
python modelo/validar.py modelo/exemplos/atividade-fracoes.json
python modelo/leitor_pdf.py prova.pdf --tipo prova --nivel fundamental --objetivo "..." --saida material.json
python modelo/leitor_docx.py exercicios.docx --tipo exercicios --nivel fundamental --objetivo "..."
python modelo/leitor_html.py aula.html --tipo aula --nivel superior --objetivo "..." --classatelier
python modelo/test_validar.py
python modelo/test_leitor_pdf.py
python modelo/test_leitor_pptx.py
python modelo/test_leitor_docx.py
python modelo/test_leitor_html.py
```

## O que mudou na versão 0.2

Uma prova real de 4 páginas mostrou que o modelo 0.1 não cobria o que uma prova tem. Entraram os tipos de bloco `subitem`, `opcao` e `linha_resposta`, e os campos `numero`, `pontos` e `pai` (a questão a que o bloco pertence). A prova não está neste repositório.

## O que o esquema garante

- Origem só `pdf`, `html`, `pptx` ou `docx`. HTML pode registrar o ClassAtelier como aplicativo de origem.
- Figuras, fórmulas e linhas de resposta são blocos não editáveis.
- Toda questão tem número; todo bloco com `pai` aponta para uma questão que existe.
- Bloco lido por OCR exige confiança.
- Decisão aceita, editada ou rejeitada exige quem validou e a data.
- Nenhum campo fora da lista é aceito, então não há onde gravar diagnóstico ou nome de aluno.
- O validador confere ids repetidos e mudanças que apontam para bloco inexistente ou não editável.

## Limites

- O leitor não faz OCR: PDF digitalizado não é lido.
- Tabelas entram como texto e não são editáveis. Fórmulas não são separadas do texto. Colunas múltiplas não são tratadas.
- O leitor foi testado com uma prova real e com um PDF sintético, e não com slides, aulas, exercícios de matemática ou ensino superior.
- Não confere se `regra_id` existe em `data/rules.yaml`.
- As listas de tipos de bloco e de níveis de ensino são provisórias.
