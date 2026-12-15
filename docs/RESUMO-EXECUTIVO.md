# Resumo executivo: ClassTilpass (2026-12-15)

## O que é
O ClassTilpass adapta materiais, atividades e avaliações **já existentes** a barreiras de aprendizagem. Cada mudança mostra o que mudou, por quê e em qual fonte se baseia. A ferramenta não cria conteúdo, não avalia e não diagnostica. Nada vale sem a decisão do professor. Atende ensino fundamental, médio e superior.

## Estado atual
- **Existe:** base de evidências e práticas experienciais (`rules.yaml` com as regras R-001 a R-022, `teorias.yaml`, `regras-arquivo.yaml`), interface funcional, modelo interno, leitores, geradores, validador e testes.
- **Aplicativo:** fluxo funcional local e homologado com ClassClavis, seleção de OpenAI ou Anthropic, revisão docente, histórico local e exportação.
- **Entradas e saídas:** HTML→HTML, DOCX→DOCX, PPTX→PPTX e PDF→PDF ou DOCX reconstruído.
- **Imagens:** sugestões visuais estruturadas e geração opcional de PNG pela OpenAI, separada do arquivo adaptado.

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
- **Cobertas por regra científica ou de lacuna:** autismo (R-002, R-003), TDAH (R-004, com lacuna em R-005), dislexia (R-006, R-007, com lacuna em R-013), discalculia (R-008 a R-011) e qualquer aluno (R-001, R-012).
- **Práticas vindas de experiência real:** R-014 a R-022 cobrem organização da informação, comandos, glossário, figuras, respostas alternativas, fórmulas, legibilidade, equivalência textual e geração opcional de imagens. O rótulo não equivale a evidência científica.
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
1. Validar as novas práticas experienciais com professores e estudantes em diferentes contextos.
2. Conferir visualmente arquivos reais nos quatro formatos e as imagens geradas.
3. Ler fontes primárias antes de qualquer afirmação pública de eficácia científica.
4. Validar a ferramenta com piloto controlado antes de afirmar resultados de aprendizagem.

## Próximo passo técnico
Executar um piloto técnico com materiais sintéticos e reais autorizados, revisar cada regra R-014 a R-022 e decidir quais imagens devem ser incorporadas manualmente aos materiais.
