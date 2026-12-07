# Motor de sugestões (especificação 0.3, 2026-12-06)

A IA só escreve o texto da adaptação. Todo o resto é código e dados.

## 1. Seleção de regras

- **Adaptação:** regras com `eixo` cujas `barreiras_sugeridas` cruzam com as barreiras escolhidas.
- **Lacuna** (R-005, R-011, R-013): só se o professor marcar a opção. Rotular "sem evidência direta".
- **Restrições** (R-001, R-006 `nao_aplicar`; R-007, R-010 `aviso_ao_professor`): sempre enviadas como proibições ao prompt. Os avisos aparecem ao professor quando a barreira escolhida tocar leitura (R-007) ou matemática (R-010).
- **Filtros por contexto** (a implementar): familiaridade avançada desliga por padrão R-002, R-003 e R-009; prova adiciona alerta de construto a qualquer reescrita. Ver fichas.

## 2. Pedido ao provedor, por página ou slide

Só blocos editáveis de tipos `paragrafo`, `subitem`, `opcao`, `questao`, `titulo`, `nota` e com texto. Cada bloco sai com `bloco_id`, tipo, texto e, se tiver, o texto da questão a que pertence. Contexto enviado: tipo do material, nível, objetivo de aprendizagem, barreiras, familiaridade, observação do professor. Regras enviadas: `regra_id`, o que fazer, cuidado (limitações resumidas).

Instrução de sistema, em essência: usar só as regras fornecidas; não mudar fatos, números, nomes, dados nem o que a atividade avalia; não resolver a atividade nem dar a resposta; não usar as práticas proibidas; propor mudança só onde a regra se aplica, ou lista vazia; usar só `bloco_id` e `regra_id` fornecidos; `reescrever` substitui o texto, `adicionar` cria parágrafo depois do bloco; alertar quando a mudança pode alterar o que o item avalia; responder só JSON; português do Brasil.

Contrato de resposta:

```
{"mudancas":[{"bloco_id":"","operacao":"reescrever|adicionar","depois":"","regra_id":"","justificativa":"","alertas":[""]}]}
```

## 3. Validação da resposta (tudo em código)

Descartar, com motivo registrado, a mudança que: não vem em JSON; cita bloco inexistente; cita bloco não editável ou de tipo não editável; usa operação fora de `reescrever` e `adicionar`; usa regra que não foi enviada; tem texto novo vazio; reescreve com texto igual ao antigo.

O texto `antes` é copiado do material, nunca da resposta. Na reescrita, comparar os números do texto antes e depois; se mudaram, manter a mudança com o alerta "os números do texto mudaram; confira". Toda mudança aceita nasce `pendente`, com `versao_regras`. Os campos nível de evidência, aplicabilidade, fontes e limitações são anexados na tela a partir do `rules.yaml`, nunca da resposta.

## 4. Provedores

- **OpenAI:** `POST https://api.openai.com/v1/chat/completions`, cabeçalho `Authorization: Bearer <chave>`, `response_format` do tipo `json_object`, mensagens de sistema e de usuário.
- **Anthropic:** `POST https://api.anthropic.com/v1/messages`, cabeçalhos `x-api-key` e `anthropic-version`, `system` e `messages`, `max_tokens`.
- **Simulado:** sem rede, para teste: propõe numerar as perguntas de um enunciado com duas ou mais perguntas.
- Chave só por variável de ambiente (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`). Modelo por configuração. Conferir a documentação vigente dos dois provedores antes de implementar: os formatos acima foram escritos de memória e não puderam ser testados com chamada real.
- A cobrança da API é separada da assinatura do ChatGPT e do Claude; o dono do projeto precisa de saldo na plataforma de desenvolvedor de cada um.

## 5. Testes obrigatórios (provedor simulado)

Mudança em bloco não editável é descartada; regra não enviada é descartada; resposta que não é JSON não derruba o processo; mudança pendente e rejeitada não entram no arquivo; mudança aceita entra; números alterados geram alerta; com a opção de lacuna desmarcada, nenhuma regra de lacuna é enviada; avisos aparecem; em prova o alerta de construto aparece em toda reescrita.

## 6. Limites

A qualidade pedagógica da reescrita depende do modelo e do professor. O motor garante processo, não acerto. Nenhuma fonte levantada testa adaptação feita por IA com resultados de aprendizagem; ver a base teórica.
