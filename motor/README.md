# Motor de sugestões

O motor separa responsabilidades:

1. o código seleciona regras reais a partir das barreiras e do contexto;
2. o provedor recebe somente blocos editáveis e as regras selecionadas;
3. o código valida cada proposta devolvida;
4. toda proposta válida nasce `pendente`;
5. evidência, fontes, aplicabilidade e limitações continuam vindo dos dados do repositório.

## Implementado

- cruzamento entre barreiras e `barreiras_sugeridas` das regras;
- regras de lacuna somente com opção explícita;
- restrições R-001 e R-006 sempre disponíveis ao pedido;
- avisos R-007 e R-010 quando leitura ou matemática são afetadas;
- familiaridade avançada desliga R-002, R-003 e R-009;
- provas não recebem R-004 nem R-009 por padrão;
- R-008 somente em contexto matemático;
- R-012 somente quando há interesse informado e validado;
- provedor simulado, local e sem rede;
- validação de JSON, bloco, editabilidade, operação, regra e conteúdo;
- alerta quando números mudam;
- alerta de construto em toda reescrita de prova;
- descarte de texto que pareça fornecer resposta ou gabarito;
- validação de que cada `regra_id` existe no catálogo real.

## Ainda não implementado

- provedor OpenAI ou Anthropic;
- interface para confirmar barreiras e revisar sugestões;
- análise semântica completa para detectar respostas disfarçadas;
- processamento em lotes de páginas ou slides;
- persistência do histórico.

O provedor simulado existe para fechar o processo e os testes antes de qualquer envio de material a um serviço externo.
