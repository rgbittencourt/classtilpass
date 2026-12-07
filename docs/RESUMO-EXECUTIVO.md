# Resumo executivo: ClassTilpass (2026-12-06)

## O que é
O ClassTilpass adapta materiais, atividades e avaliações **já existentes** a barreiras de aprendizagem. Cada mudança mostra o que mudou, por quê e em qual fonte se baseia. A ferramenta não cria conteúdo, não avalia e não diagnostica. Nada vale sem a decisão do professor. Atende ensino fundamental, médio e superior.

## Estado atual
- **Existe:** base de evidências (`rules.yaml` com as regras R-001 a R-013, `teorias.yaml`, `regras-arquivo.yaml`), maquete de interface, modelo interno de material, leitores de PDF e PPTX, validador de dados e testes. Os testes foram rodados só em ambiente temporário.
- **Não existe:** aplicativo funcional, motor de sugestões, integração com IA e geradores de saída de produção.
- **Entradas:** PDF para documentos, PPTX para slides. **Saídas desejadas:** DOCX (primeiro), PPTX, PDF, XLSX e Google Drive.
- **Inconsistência conhecida:** o esquema publicado não aceita a origem `pptx` nem os tipos `rodape` e `nota`. O marco M0 corrige isso.

## Como vai funcionar
1. O professor envia o arquivo e informa nível, objetivo, familiaridade da turma e barreiras.
2. O leitor extrai os blocos e o professor confere a leitura.
3. O motor (regras mais IA) propõe mudanças pendentes.
4. O professor aceita, edita ou rejeita cada uma e exporta, informando nome e data.

## Princípios inegociáveis
- Adaptar por **barreira**, não por rótulo.
- Adaptar o acesso sem rebaixar o currículo. Em prova, avisar quando a mudança altera o que se mede.
- Evidência, limites e fontes vêm do repositório, nunca do texto da IA.
- Sem dados de alunos. Chave de API só em variável de ambiente. A API tem custo à parte da assinatura do ChatGPT ou do Claude.
- Opções sem evidência são permitidas, mas trazem o aviso fixo: "A evidência levantada não sustenta esta adaptação."

## Base de evidência
- **Cobertas por regra:** autismo (R-002, R-003), TDAH (R-004, com lacuna em R-005), dislexia (R-006, R-007, com lacuna em R-013), discalculia (R-008 a R-011) e qualquer aluno (R-001, R-012).
- **Levantadas, sem regra cadastrada:** deficiência visual, auditiva e intelectual, altas habilidades, transtornos de linguagem, ansiedade e estudantes multilíngues. Têm tabela de adaptações possíveis e links dos artigos.
- **Limite central:** nenhuma regra tem evidência direta de adaptação de documento feita por IA. A maior parte da evidência vem de ensino e de programas, em grande parte de crianças, e as fontes foram lidas só em resumo ou trecho.

## Documentação no repositório
| Para | Arquivo |
|---|---|
| Instruções ao agente de código | `AGENTS.md`, `AGENTES.md`, `CLAUDE.md` |
| O que implementar, baseado em quê | `docs/especificacao/GUIA-DE-IMPLEMENTACAO.md` |
| Fluxo, telas e saídas | `docs/especificacao/COMO-VAI-FUNCIONAR.md` |
| Configurar o Claude Code | `docs/especificacao/CLAUDE-CODE-ESTRUTURA.md` |
| Teoria por regra | `docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md` |
| Cobertura por condição | `docs/evidence/COBERTURA-POR-CONDICAO.md` |
| Adaptações possíveis e links dos artigos | `docs/evidence/ADAPTACOES-POSSIVEIS-POR-CONDICAO.md`, `docs/evidence/LINKS-DOS-ARTIGOS.md` |
| Decisões, hipóteses e pendências | `docs/design/REGISTRO-DE-DECISOES.md` |
| Lista de fontes | `README.md` |

## Pendências e decisões do dono do projeto
1. Escolher provedor e modelo de IA e confirmar o envio de materiais a uma API externa (LGPD e consentimento).
2. Definir hospedagem e escopos do Google Drive.
3. Cadastrar as barreiras novas no `rules.yaml` e aceitar que R-001 e R-006 passem de proibição a opção com aviso.
4. Ler as fontes primárias antes de qualquer afirmação pública. Reconciliar o efeito de R-008 (0,47 contra 0,54).
5. Atualizar as linhas desatualizadas de `ADAPTACOES-POSSIVEIS-POR-CONDICAO.md` (ver seção de correções de `LINKS-DOS-ARTIGOS.md`).
6. Validar a ferramenta com piloto controlado antes de afirmar que funciona.

## Próximo passo técnico
Executar o marco M0 com o Codex ou o Claude Code: tornar esquema, leitores e testes consistentes, rodando os testes antes e depois.
