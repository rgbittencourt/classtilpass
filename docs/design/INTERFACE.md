# Interface do ClassTilpass (rascunho 0.4.0)

Escopo funcional atualizado em 2026-12-07: PDF→PDF ou DOCX editável; HTML→HTML, PPTX→PPTX e DOCX→DOCX. A única integração de conteúdo possível é com o ClassAtelier. Ver `docs/especificacao/ESCOPO-DO-PRODUTO.md`.

Fontes de design lidas em 2026-12-05:

- [Padrão de interface do Ecossistema Class 1.4.0](https://github.com/rgbittencourt/ecossistema-class-marcas/blob/main/docs/PADRAO-DE-INTERFACE.md)
- [Referência de design do ClassAuthor 1.25.2](https://github.com/rgbittencourt/ecossistema-class-marcas/blob/main/docs/REFERENCIA-DESIGN-CLASSAUTHOR.md)
- [`tokens.css`](https://github.com/rgbittencourt/ecossistema-class-marcas/blob/main/padroes/interface/tokens.css)

O ClassAuthor é referência do **sistema visual** (cores, famílias, pesos, tamanhos, densidade, campos, botões, cabeçalho), não da distribuição das telas. A arquitetura das telas abaixo é própria do ClassTilpass. Um [protótipo HTML estático](../../prototipo/) aplica este desenho. A entrada de materiais e as integrações futuras estão em [`ENTRADA-E-INTEGRACOES.md`](../arquitetura/ENTRADA-E-INTEGRACOES.md).

## 1. Marca

Arquivos oficiais em [`ecossistema/classtilpass/`](https://github.com/rgbittencourt/ecossistema-class-marcas/tree/main/ecossistema/classtilpass), conferidos em 2026-12-05: `classtilpass-icone.svg`, `classtilpass-simbolo.svg`, `classtilpass-favicon.svg`, `classtilpass-favicon.ico`, PNG de favicon de 16, 32 e 48 px, ícones PNG de 48, 96, 192 e 512 px e `classtilpass-logo-horizontal` (SVG e PNG).

Do mínimo exigido pelo padrão (seção 6.1), **ainda não vi** o `apple-touch-icon` de 180 px e as versões `maskable` de 192 e 512 px (estas valem se houver manifesto PWA). Conferir se vão para o pacote da ferramenta.

Usar o ícone oficial de 38 × 38 px na assinatura do cabeçalho. Não redesenhar, recolorir nem esticar. Em capas e cartões de catálogo, usar o logotipo horizontal.

## 2. Especificação visual por elemento

Valores de `tokens.css` e do padrão 1.4.0. Onde a referência do ClassAuthor diverge, ver seção 5.

| Elemento | Família | Tamanho | Peso | Entrelinha | Cor |
|---|---|---:|---:|---:|---|
| `Class` na assinatura | Inter | 22 px, tracking -0,045 em | 800 | 1 | `#14213D` |
| Sufixo *Tilpass* | Georgia Itálico | 22 px | 400 | 1 | `#BF4C34` |
| Subtítulo da assinatura | Inter | 9 px | 400 | 1,3 | `#7E8998` (ver seção 5) |
| Título de tela | Georgia | 32 px (29 a 42) | 400 | 1,1 | `#14213D` |
| Título da capa | Georgia | clamp(46px, 4.3vw, 68px) | 400 | 1,06 | `#14213D` |
| Expressão em itálico da capa | Georgia Itálico | igual ao título | 400 | 1,06 | `#9A7941` |
| Eyebrow | DM Mono | 11 px, caixa-alta, tracking .17 em | 500 | 1,2 | `#9B793E` (ver seção 5) |
| Título de painel | Inter | 14 px (13 a 16) | 600 | 1,2 | `#14213D` |
| Texto introdutório | Inter | 15 px | 400 | 1,75 | `#677383` |
| Texto funcional | Inter | 13 px (12 a 14) | 400 | 1,6 | `#27384C` |
| Rótulo de campo | Inter | 11 px | 700 | 1,35 | `#27384C` |
| Texto de apoio essencial | Inter | 12 px | 400 | 1,6 | `#4A5263` |
| Botão | Inter | 12 px | 700 | 1 | primário: branco sobre `#14213D`; secundário: `#14213D` sobre branco |
| ID de regra | DM Mono | 11 px | 500 | 1,2 | `#4A5263` |

### Superfícies e formas

| Elemento | Especificação |
|---|---|
| Fundo de trabalho | `#F4F5F6`, sem gradiente |
| Cabeçalho | branco, 68 px, filete inferior de 1 px em `#D3B56E` |
| Painéis e cartões | branco, borda 1 px `#DFE4EA`, raio 12 px (`--class-raio`), preenchimento de 20 a 24 px |
| Campos | altura 44 px, fundo `#FBFCFD`, borda 1 px `#DFE4EA`, raio 6 px |
| Botões | altura 44 px, raio 6 px |
| Foco de teclado | contorno de 3 px em coral a 35% e deslocamento de 2 px (como em `class-shell.css`) |
| Sombras | `--class-sombra` só em modal; ausentes em áreas densas |
| Largura máxima | 1180 px (`--class-largura`) |
| Rodapé | fixo, 38 px, `#14213D`, filete superior de 2 px em `#D3B56E`, conforme o padrão |

O verde (`#27866D`) comunica estado de sessão ou etapa concluída, e **não** é usado nos selos de evidência, para não sugerir aprovação.

## 3. Fluxo em cinco telas

As três etapas aparecem numa barra no topo das telas de trabalho: `01 Material`, `02 Barreiras`, `03 Revisão`. A etapa atual tem filete superior de 3 px em marinho; as concluídas trazem "concluída" em texto, não só cor.

### 3.1 Entrada

Capa do padrão: coluna editorial à esquerda e cartão funcional de 360 px à direita, com espaçamento de 70 px, respiro superior de 72 px e inferior de 52 px. Abaixo de 900 px, uma coluna. Título: "Adapte o material, *sem mudar o que ele ensina.*" O cartão aceita **PDF, HTML, PPTX ou DOCX**, identifica o formato e pede o tipo. HTML, PPTX e DOCX mantêm o formato; PDF oferece PDF ou DOCX editável na revisão. Nota: "Não envie arquivo com nome ou dados de alunos." O HTML pode vir por upload ou, futuramente, do ClassAtelier.

### 3.2 Material

Duas colunas. À esquerda, pré-visualização esquemática do PDF com os blocos detectados (questões, figura). À direita: tipo, disciplina e etapa, e o campo **"O que este material quer que o aluno aprenda?"**, escrito e confirmado pelo professor, usado para avisar quando uma mudança alterar o objetivo ou o que a questão mede. Lista "O que foi lido" (texto, questões, frações e fórmulas, figuras) com estado: lido, conferir ou mantida como está. Aviso de que PDF digitalizado usa OCR e exige conferência. Se o tipo for **prova**, aparece de imediato o aviso de que mudanças podem alterar o que a questão mede.

### 3.3 Necessidades e barreiras (tela central)

Grade de duas colunas: lista de barreiras (360 px) e cartões de adaptação sugerida (flexível), com intervalo de 24 px. Abaixo de 900 px, uma coluna, com as sugestões depois da lista.

- Sem campo de diagnóstico. O professor escolhe por **condições/perfis** ou diretamente por **barreiras observadas**.
- Condições/perfis (autismo, TDAH, dislexia, discalculia e outros cadastrados) usam caixas combináveis e apenas pré-selecionam barreiras prováveis. A interface mostra `Sugestões para confirmar`, e nenhuma adaptação é ativada só pelo rótulo.
- Barreiras usam caixas de seleção agrupadas por leitura e linguagem, visão e percepção, atenção e funções executivas, matemática e organização da tarefa, além de campo livre.
- Cada cartão de adaptação: título, o que muda, **base teórica e base empírica** (seção 4), selo de evidência, chave `Aplicar` e `Ver base teórica e fontes`.
- Seção recolhida e desligada por padrão: `Opções sem evidência direta` (R-005, R-011, R-013).
- Regras do tipo "não aplicar" (R-001, R-006) viram avisos, não cartões.

### 3.4 Revisão

O original não é alterado. Duas colunas iguais, original e adaptado, com intervalo de 16 px. A lista de alterações fica abaixo.

| Marca de diferença | Símbolo | Tratamento |
|---|---|---|
| Adicionado | `+` antes do item | fundo `#E4F1ED` |
| Removido | `−` antes do item | texto tachado em `#4A5263` |
| Reescrito | `~` antes do item | borda esquerda de 3 px em `#D3B56E` |

Cada item tem `Aceitar`, `Editar` e `Rejeitar`. O painel `Currículo e construto` lista o que pode alterar o objetivo informado ou o que a questão mede. O painel `Saída` informa o formato detectado; para PDF, permite escolher PDF conservador ou DOCX reconstruído, com as diferenças explicadas. Oferece relatório separado e uma referência local opcional ao plano pedagógico, sem nome do estudante.

### 3.5 Histórico

Tabela com data, material, barreiras marcadas, regras aplicadas (IDs e versão), decisões (aceitas, editadas, rejeitadas) e quem validou (N-003). Não guarda diagnóstico nem nome de aluno.

## 4. Base teórica, base empírica e selo

Cada cartão de adaptação mostra duas linhas separadas, porque dizem coisas diferentes:

- **Base teórica:** explica por que a adaptação *poderia* funcionar (`data/teorias.yaml`). Não prova que funciona. Quando a ligação entre teoria e regra é inferência do projeto, o cartão diz "Relação feita pelo projeto". Quando não há teoria com fonte lida, diz "Ainda não levantada" (em itálico, sem inventar justificativa).
- **Base empírica:** o que estudos encontraram, em quem e com que limites (`data/rules.yaml`).

### Selo de evidência

O selo tem texto, medidor e ícone. Altura de 24 px, raio de 6 px, texto Inter 600 de 12 px em `#14213D`, borda de 1 px.

| Nível na regra | Rótulo | Medidor e borda |
|---|---|---|
| forte | Evidência forte | três pontos cheios, borda marinho contínua |
| moderado | Evidência moderada | dois pontos cheios, borda marinho contínua |
| preliminar | Evidência preliminar | um ponto cheio, borda marinho contínua |
| pratica_normativa | Norma ou diretriz | ícone de documento, borda marinho contínua |
| lacuna | Sem evidência direta | três pontos vazios, borda `#4A5263` tracejada |
| sem_respaldo | Sem respaldo: não recomendado | ícone de proibição, borda e texto em `#BF4C34` |

Um segundo rótulo, sempre visível, informa a aplicabilidade: "Evidência direta" ou "Evidência indireta (outra população ou prática)". Nunca mostrar "baseado em evidência" sem esse rótulo.

### Painel de fonte (dentro do cartão)

O detalhe abre **dentro do cartão**, empurrando o conteúdo, e não como tooltip flutuante: no teste, o tooltip aberto cobria o botão do cartão seguinte, e o conteúdo longo de teoria e evidência não cabe num tooltip. Fundo `#FBFCFD`, borda 1 px `#DFE4EA`, raio 8 px, preenchimento de 14 a 16 px, `role="region"`.

1. ID (DM Mono 11 px) e título da regra (Inter 600, 13 px).
2. **Base teórica:** nome da teoria e autores, a ideia, "Por que sugere esta adaptação" e "Limites da teoria".
3. **Base empírica:** fontes (autor, ano, link), resumo e limites do campo `limitacoes` da regra.
4. Última revisão.
5. Rodapé fixo, separado por filete: "A teoria explica por que a adaptação poderia funcionar. Não prova que funciona. A relação entre teoria e adaptação é interpretação do projeto, não afirmação dos autores. A aplicação por IA ainda não foi avaliada."

Texto em Inter 12 px, `#27384C` (limites em `#4A5263`). O botão `Ver base teórica e fontes` usa `aria-expanded` e `aria-controls`, tem alvo mínimo de 44 px e alterna com Enter, espaço ou toque.

## 5. Divergências entre os documentos e contrastes medidos

A referência do ClassAuthor avisa para não usar 9 a 10 px em conteúdo essencial. Por isso, **toda informação de evidência (limites, aplicabilidade, fontes) usa 12 px ou mais e `#4A5263`**.

| Ponto | Documentos | Decisão provisória |
|---|---|---|
| Marinho | `#14213D` (tokens e padrão) contra `#162A43` (referência) | usar `tokens.css` |
| Verde de estado | `#27866D` (tokens) contra `#347866` (referência) | usar `tokens.css` |
| Raio de painéis | 5 a 8 px (padrão 9), 12 px (token), 13 a 16 px (referência) | painéis 12 px, campos e botões 6 px |
| Texto pequeno | 9 a 10 px (padrão 3.3) contra aviso da referência | mínimo de 12 px em evidência |

Contraste calculado (WCAG, texto sobre branco / sobre `#F4F5F6`):

| Cor | Uso previsto no padrão | Branco | Canvas | AA para texto pequeno (4,5) |
|---|---|---:|---:|---|
| `#4A5263` texto-2 | texto secundário | 7,84 | 7,18 | passa |
| `#27384C` texto-ui | texto funcional | 11,96 | 10,95 | passa |
| `#BF4C34` coral de texto | sufixo da marca, alertas | 4,89 | 4,48 | passa no branco; no canvas fica no limite |
| `#27866D` sucesso | estado | 4,45 | 4,08 | não passa por pouco |
| `#9B793E` dourado do eyebrow | rótulo de 11 px | 4,04 | 3,70 | não passa |
| `#7E8998` texto-suave | ajuda e subtítulos | 3,55 | 3,25 | não passa |
| `#E76F51` coral de ação | destaque e navegação | 3,09 | 2,83 | só serve a elementos gráficos e texto grande |

Consequências para o ClassTilpass: não usar `#7E8998` nem `#E76F51` para texto essencial; indicar estado com ponto colorido mais texto em `#27384C`; o subtítulo da assinatura e o eyebrow seguem o padrão por enquanto, e **propomos à norma central** escurecer essas duas cores e registrar o ajuste como exceção ou nova versão. O padrão exige WCAG AA, então isso precisa de decisão sua.

O protótipo também sobrescreve a cor do texto dos três passos da capa (`.class-entry__step p`, `#7B8590` no `class-shell.css`) para `#4A5263`, pelo mesmo motivo.

## 6. Avisos e travas

- **Prova:** mudança que possa alterar o construto exige decisão explícita, com o selo "Pode alterar o que a questão mede".
- **Currículo:** reescrita por nível de leitura (R-013) fica em `Opções sem evidência direta`, desligada por padrão, com alerta de que pode rebaixar o currículo.
- **Interesses (R-012):** campo "Interesses indicados pelo aluno e validados por você", sem guarda persistente por padrão. A troca de exemplos aparece na revisão para conferir conceito, dados e dificuldade.
- **Fontes para dislexia e filtros de cor (R-006):** se o professor escolher uma fonte, o sistema aceita como preferência pessoal, sem selo de benefício.
- **Avisos de intervenção (R-007, R-010):** faixa discreta, não bloqueante.
- **Privacidade:** sem campo de diagnóstico, laudo ou nome completo. Aluno por apelido local ou nenhum. A entrada pede que o PDF não tenha dados de alunos.
- **Material de terceiros:** a interface lembra que o uso de páginas de livros e outros materiais é de responsabilidade do professor.
- **Professor decide:** nada é aplicado ou exportado sem ação do professor.

## 7. Acessibilidade e responsividade

Semântica (`header`, `nav`, `main`, `footer`), foco visível, estados sem depender só de cor, `prefers-reduced-motion`, zoom sem perda, alvos de 44 × 44 px, sem rodapé na impressão. Abaixo de 900 px, uma coluna; abaixo de 620 px, margens de 12 px.

## 8. Pendências

- Conferir o `apple-touch-icon` de 180 px e as versões `maskable` no pacote da marca.
- Faltam teste com leitor de tela, medição automática de contraste na página inteira e teste com professores.
- Decidir sobre os contrastes da seção 5.
- Aprofundar a leitura integral e as críticas das fontes já estruturadas para R-002, R-004 e R-008; a ligação inicial às teorias foi concluída na versão 0.16.0.
- Revisar o texto dos selos e painéis com especialistas em educação inclusiva.
- Decidir onde o PDF é processado, qual serviço de IA gera as propostas e como o resultado é exportado (ver `ENTRADA-E-INTEGRACOES.md`).

## 9. Leitura das telas de referência recebidas em 2026-12-07

As capturas `prototipo-desktop`, `tela-index`, `tela-barreiras`, `tela-barreiras-base-teorica`, `tela-barreiras-tres-abertas`, `tela-revisao` e `tela-historico` foram usadas como evidência da intenção de uso, não como especificação normativa.

Manter:

- fluxo visível `Material → Barreiras → Revisão`;
- frase central `Adapte o material, sem mudar o que ele ensina`;
- seleção de várias barreiras e descrição livre;
- base teórica e base empírica separadas;
- indicação de evidência direta ou indireta;
- detalhes de fontes abertos dentro do cartão, sem tooltip sobreposto;
- opções sem evidência direta recolhidas e desligadas;
- comparação visual entre original e adaptado;
- decisão `Aceitar`, `Editar` ou `Rejeitar` por mudança;
- aviso sobre currículo e construto;
- histórico com regra, versão, decisões, data e validador.

Corrigir na implementação:

- substituir textos e controles exclusivos de PDF pelos quatro formatos aprovados;
- retirar escolha de múltiplos formatos de saída, XLSX e Google Drive;
- substituir o seletor único de perfil por opções combináveis que pré-selecionam barreiras;
- não usar `Aplicar` já marcado como decisão final: é uma intenção para gerar proposta; a validação ocorre na revisão;
- abrir um painel longo de evidência por vez por padrão e oferecer `Fechar detalhes`;
- em telas estreitas, mostrar primeiro as necessidades/barreiras e depois as adaptações;
- evitar rodapé fixo sobre conteúdo e capturas longas;
- substituir imagens institucionais remotas por ativos locais do pacote oficial;
- remover versões divergentes entre telas e usar uma única fonte automática de versão.
