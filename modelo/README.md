# Modelo interno do material (rascunho 0.1)

Esquema JSON do modelo descrito em [`docs/arquitetura/ENTRADA-E-INTEGRACOES.md`](../docs/arquitetura/ENTRADA-E-INTEGRACOES.md) e [`HOSPEDAGEM-E-FUNCIONAMENTO.md`](../docs/arquitetura/HOSPEDAGEM-E-FUNCIONAMENTO.md).

| Arquivo | Para que serve |
|---|---|
| `material.schema.json` | esquema (JSON Schema 2020-12) |
| `exemplos/atividade-fracoes.json` | material de exemplo, com dados fictícios |
| `validar.py` | valida o esquema e confere referências entre blocos e mudanças |
| `test_validar.py` | testes do esquema e das conferências |

## Como usar

```
pip install jsonschema
python modelo/validar.py modelo/exemplos/atividade-fracoes.json
python modelo/test_validar.py
```

## O que o esquema garante

- Origem só `pdf`, `classatelier` ou `classelenchos`. O ClassAuthor não é origem aceita.
- Figuras e fórmulas são blocos não editáveis.
- Bloco lido por OCR exige confiança.
- Decisão aceita, editada ou rejeitada exige quem validou e a data.
- Nenhum campo fora da lista é aceito, então não há onde gravar diagnóstico ou nome de aluno.
- O validador confere ids repetidos e mudanças que apontam para bloco inexistente ou não editável.

## O que não garante

- Não confere se `regra_id` existe em `data/rules.yaml`.
- Não foi testado com leitura de PDF real. O esquema muda quando isso for feito.
- A lista de tipos de bloco e de níveis de ensino é provisória.
