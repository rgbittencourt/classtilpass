# Como configurar o Claude Code para este repositório (2026-12-06)

Baseado na documentação do [Claude Code sobre memória](https://code.claude.com/docs/en/memory) e em guias de terceiros ([bighatgroup](https://www.bighatgroup.com/blog/claude-md-agents-md-cursorrules-configuration-strategy/), [Flavio Copes](https://flaviocopes.com/ai-glossary/claude-md/)). Os guias de terceiros são fonte secundária. A sintaxe de regras por escopo não foi verificada aqui; conferir na documentação antes de usar.

## 1. Passos

1. Clone o repositório e abra o terminal **na raiz**. O Codex monta as instruções da raiz do repositório para baixo.
2. Defina a chave de API no terminal, em variável de ambiente (`OPENAI_API_KEY` ou `ANTHROPIC_API_KEY`). Nunca em arquivo versionado. Crie um `.gitignore` com `.env` se usar arquivo local.
3. Inicie o Claude Code. Rode `/context all` e confirme que `CLAUDE.md` aparece em arquivos de memória, com `AGENTS.md` e `AGENTES.md` incluídos pelo import. `/memory` lista os arquivos carregados.
4. Primeiro pedido: "Leia AGENTS.md, AGENTES.md, docs/especificacao/GUIA-DE-IMPLEMENTACAO.md e a ficha de cada regra em docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md. Execute o marco M0 e rode os testes antes e depois."

## 2. Árvore

```
classtilpass/
├─ CLAUDE.md                 importa @AGENTS.md e @AGENTES.md; notas só do Claude Code
├─ AGENTS.md                 regras inegociáveis, mapa, tabela R-001 a R-013 (Codex lê direto)
├─ AGENTES.md                plano M0 a M6, decisões, estado do repositório
├─ README.md                 o que é, princípios, lista de fontes em links
├─ .claude/
│  └─ rules/                 opcional: regras por tipo de arquivo (ainda vazio)
├─ docs/
│  ├─ especificacao/         guia de implementação, como vai funcionar, motor, este guia
│  └─ evidence/              política, fontes, base teórica, cobertura por condição
├─ data/                     rules.yaml, teorias.yaml, regras-arquivo.yaml, normas.yaml
├─ modelo/                   esquema, leitores, validador, testes
├─ ferramentas/              validar_dados.py
└─ prototipo/                maquete da interface
```

## 3. Imports

`@caminho` num CLAUDE.md importa outro arquivo; o caminho é relativo ao arquivo que importa. O guia de terceiros diz que o import vai até quatro níveis e que o arquivo não é lido duas vezes. Por isso `CLAUDE.md` começa com `@AGENTS.md`: sem isso, a existência de um `CLAUDE.md` faz o Claude Code deixar de ler o `AGENTS.md`.

## 4. Regras por escopo (sugestão, ainda não criadas)

O Claude Code aceita regras modulares em `.claude/rules/`. Sugestão de três arquivos, a criar só depois de conferir a sintaxe de escopo:

- `data/`: nunca editar `rules.yaml` sem o dono do projeto; rodar `ferramentas/validar_dados.py` antes de commit.
- `modelo/`: testes com arquivos sintéticos; nunca incluir material de professor.
- `prototipo/`: verificar em 390 px e em tela larga; manter a versão igual em todas as telas.

## 5. Memória automática

O Claude Code pode gravar notas próprias fora do repositório, em `~/.claude/projects/<projeto>/memory/MEMORY.md` (segundo guia de terceiros). Não dependa disso: decisões duradouras vão para `AGENTES.md` e `docs/`, que são versionados e valem para qualquer agente.

## 6. Limites e cuidados

- Manter `CLAUDE.md` curto (a documentação recomenda cerca de 200 linhas). O Codex limita as instruções a 32 KiB por padrão.
- A configuração de ler `CLAUDE.md` e `AGENTS.md` juntos, em `/config`, só vale nas configurações do usuário e não pode ser versionada. O import `@AGENTS.md` resolve sem configuração.
- Em sessões que não conseguem ler o `AGENTS.md`, o import via `CLAUDE.md` é o caminho.
- Em qualquer agente: peça plano antes dos marcos M2 a M5 e revise o diff antes de aceitar.
