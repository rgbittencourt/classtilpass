# Interface do ClassTilpass (rascunho 0.1)

Base: [Padrão de interface do Ecossistema Class 1.4.0](https://github.com/rgbittencourt/ecossistema-class-marcas/blob/main/docs/PADRAO-DE-INTERFACE.md), com o ClassAuthor 1.25.2 como referência integral e o rodapé do ClassAtelier 1.38.2 como referência normativa.

**Marca:** os ícones e logotipos do ClassTilpass estão sendo preparados no repositório `ecossistema-class-marcas`. Até estarem lá, usar um espaço reservado de 38 × 38 px, sem desenhar ícone localmente (o padrão proíbe).

## 1. Cabeçalho e rodapé

- Cabeçalho branco de 68 px com filete inferior dourado de 1 px.
- Assinatura compacta: ícone de 38 px, `Class` em Inter ExtraBold 22 px e o sufixo *Tilpass* em Georgia Italic coral. Subtitulo provisório em 9 px: ADAPTAÇÃO DE MATERIAIS.
- Ações à direita, com rótulos de destino: `Novo material`, `Histórico`. Estado da sessão com ponto colorido e texto.
- Rodapé fixo de 38 px conforme o padrão, com IFSC, INOVALAB, autoria, versão e link do GitHub. Nada de créditos removidos.

## 2. Fluxo em cinco telas

### 2.1 Entrada

Capa do padrão (seção 4): coluna editorial à esquerda e cartão funcional de 360 px à direita. Título curto e editorial, com três etapas: 1 Material, 2 Barreiras, 3 Revisão. O cartão tem a ação real: `Abrir material` (do ClassAuthor, do ClassAtelier ou de um arquivo). Nota de rodapé do cartão: "Não registre nome nem diagnóstico do aluno."

### 2.2 Material

Importação e pré-visualização. O professor informa o tipo: texto, atividade, exercício ou prova. Se for **prova**, a interface mostra desde já o aviso de que mudanças podem alterar o que a questão mede e que cada uma exigirá decisão explícita.

### 2.3 Barreiras (tela central)

- Coluna esquerda: lista de barreiras observadas (caixas de seleção e campo livre). **Não há campo de diagnóstico.**
- Atalho opcional `Usar perfil sugerido`: autismo, TDAH, dislexia, discalculia, combináveis. Abre sugestões editáveis, rotuladas "sugestão, não regra". Nunca ativa nada sozinho.
- Coluna direita: cartões de adaptação sugerida. Cada cartão tem título, o que muda, selo de evidência, chave `Aplicar` e `Ver fonte`.
- Seção separada, recolhida e desligada por padrão: `Opções sem evidência direta` (R-005, R-011, R-013).
- Regras do tipo "não aplicar" (R-001, R-006) não viram cartão de adaptação. Aparecem como avisos quando o professor tenta algo que elas desaconselham.

### 2.4 Revisão

- Duas colunas, original e adaptado. Mudanças marcadas com símbolo e texto, não só cor.
- Lista de alterações com `Aceitar`, `Editar` e `Rejeitar` item a item.
- Painel `Currículo e construto`: lista o que pode alterar o objetivo de aprendizagem ou o que a questão mede.
- Campos opcionais: vínculo ao plano do aluno (PAEE ou PEI) e data de revisão (N-002).
- Ação principal, em azul-marinho: `Validar e exportar`. Nada sai sem esse ato do professor.

### 2.5 Histórico

Registro rastreável de cada adaptação: data, material, barreiras marcadas, regras aplicadas (IDs e versão das regras), itens aceitos, editados e rejeitados, e quem validou (N-003). O histórico não guarda diagnóstico.

## 3. Selo de evidência e tooltip

Cada adaptação mostra um selo com **texto**, medidor e ícone. A cor não é a única informação.

| Nível na regra | Rótulo no selo | Medidor |
|---|---|---|
| forte | Evidência forte | três pontos cheios |
| moderado | Evidência moderada | dois pontos cheios |
| preliminar | Evidência preliminar | um ponto cheio |
| pratica_normativa | Norma ou diretriz | ícone de documento |
| lacuna | Sem evidência direta | três pontos vazios |
| sem_respaldo | Sem respaldo: não recomendado | ícone de proibição |

Um segundo rótulo, sempre visível, informa a aplicabilidade: **"Evidência direta"** ou **"Evidência indireta (outra população ou prática)"**. Nunca mostrar "baseado em evidência" sem esse segundo rótulo.

### Conteúdo do tooltip

1. ID e título da regra, por exemplo R-008.
2. Resumo em uma ou duas frases.
3. Fontes: autor, ano e link (DOI ou PubMed).
4. Limites, vindos do campo `limitacoes` da regra.
5. Última revisão.
6. Rodapé fixo: "A evidência vale para a prática de ensino. A aplicação por IA ainda não foi avaliada."
7. Link `Ver ficha completa`, para o resumo da fonte no repositório.

### Acessibilidade do tooltip

Não abrir só ao passar o mouse. Abre com foco do teclado, Enter ou toque, fecha com Esc, mantém o foco e tem papel e nome acessíveis. Alvo de toque de no mínimo 44 × 44 px.

## 4. Avisos e travas

- **Prova:** toda mudança que possa alterar o construto exige decisão explícita, com o selo "Pode alterar o que a questão mede".
- **Currículo:** reescrita por nível de leitura (R-013) fica em `Opções sem evidência direta`, desligada por padrão, com alerta de que pode rebaixar o currículo.
- **Interesses (R-012):** rótulo do campo "Interesses indicados pelo aluno e validados por você". Nada é guardado de forma persistente por padrão. A troca de exemplos aparece na revisão para conferência de conceito, dados e dificuldade.
- **Fontes para dislexia e filtros de cor (R-006):** se o professor escolher uma fonte, o sistema aceita como preferência pessoal, sem selo de benefício.
- **Avisos de intervenção (R-007, R-010):** faixa discreta, não bloqueante, dizendo que adaptar o acesso não substitui a intervenção específica.
- **Privacidade:** nenhum campo de diagnóstico, laudo ou nome completo. Identificação do aluno por apelido local ou nenhuma.
- **Professor decide:** nenhuma adaptação é aplicada ou exportada sem a ação do professor.

## 5. Superfícies, tokens e acessibilidade

- Canvas `#F4F5F6`, painéis brancos, campos `#FBFCFD`, bordas `#DFE4EA`, raios de 5 a 8 px, sombras discretas ou ausentes.
- Tipografia: Inter para a interface, Georgia para títulos editoriais, DM Mono para rótulos curtos e IDs de regra.
- Nenhum token novo por enquanto. O selo de evidência usa marinho, texto suave, coral e amarelo existentes, mais símbolos e texto. Se for preciso um token novo, registrar finalidade na norma central.
- WCAG AA, foco visível, estados sem depender só de cor, `prefers-reduced-motion`, zoom sem perda, sem rodapé na impressão.
- Abaixo de 900 px, a tela de barreiras passa a uma coluna e as sugestões ficam abaixo da lista de barreiras.

## 6. Pendências

- Receber ícones e logotipos do repositório de marcas.
- Ler `aula-schema.js` e as exportações do ClassAuthor para definir o formato de entrada.
- Ler `tokens.css`, `class-shell.css` e `exemplo-shell.html` antes de montar um protótipo HTML estático.
- Testar o fluxo com professores reais no piloto, incluindo a compreensão dos selos.
- Revisar o texto dos selos e tooltips com especialistas em educação inclusiva.
