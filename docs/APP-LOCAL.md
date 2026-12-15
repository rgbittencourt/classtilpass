# Aplicativo local do ClassTilpass

## O que esta versão entrega

A versão 0.23.5 liga as peças já existentes em um fluxo funcional para o professor, mantém as barras superior e inferior visíveis, preserva todas as escolhas quando um provedor externo falha, exige da Anthropic uma resposta JSON validada e processa materiais grandes com Haiku 5.5 em lotes pequenos e paralelos, priorizando uma adaptação relevante por bloco:

1. envio de PDF, HTML, PPTX ou DOCX, com limite de 25 MB;
2. registro do tipo de material, nível, objetivo de aprendizagem, disciplina, período e familiaridade da turma;
3. escolha direta de barreiras observadas ou de perfis sugeridos (TDAH, autismo, dislexia e discalculia);
4. escolha entre provedor simulado local, OpenAI ou Anthropic;
5. revisão de cada proposta como aceita, editada ou rejeitada;
6. registro do responsável e da data da validação;
7. exportação de uma cópia adaptada e de um relatório de auditoria;
8. histórico guardado somente no computador em `local/trabalhos/`.
9. conferência textual pós-geração, com hashes do original e da saída, confirmações e alertas no relatório.
10. base de acessibilidade estrutural para navegação por teclado e tecnologias assistivas.
11. objetivo opcional, enviado efetivamente à OpenAI ou Anthropic e usado como restrição pedagógica;
12. três níveis reais de conhecimento prévio, com retirada progressiva dos apoios;
13. reutilização, no navegador, do último objetivo e dos objetivos já usados por disciplina;
14. barreira livre com correspondência segura: somente regras existentes podem ser ativadas.
15. tela inicial reorganizada em uma área de trabalho ampla, com arquivo, contexto e objetivo distribuídos em blocos responsivos, sem a antiga coluna estreita e excessivamente longa.

Perfis são atalhos editáveis para barreiras. Eles não diagnosticam o estudante e não aplicam adaptações automaticamente. O professor continua responsável por confirmar as barreiras e decidir cada mudança.

### Objetivo, conhecimento prévio, interesses e barreira livre

O **objetivo de aprendizagem é opcional**, mas recomendado. Quando preenchido, ele vai no contexto estruturado do provedor e funciona como restrição: a proposta não pode rebaixar o que deve ser aprendido, trocar a intenção pedagógica, desalinhavar um exemplo ou mudar silenciosamente o que uma prova mede. Se o campo ficar vazio, o ClassTilpass usa a instrução conservadora “preservar o objetivo e a intenção pedagógica identificados no próprio material”. Isso permite continuar, mas oferece menos informação para a conferência pedagógica. O navegador guarda localmente até 20 objetivos por disciplina e o último objetivo; eles não são enviados ao servidor até que o professor escolha usá-los. HTMLs do ClassAtelier podem fornecer o objetivo por metadado ou pelo JSON pedagógico incorporado.

O campo antes chamado “familiaridade” agora pergunta pelo **conhecimento prévio da turma**. “Primeiro contato” permite apoios completos; “já possui conhecimentos básicos” retira exemplos totalmente resolvidos e pede apoios mais concisos; “já domina os conceitos principais” também retira passos e apoios introdutórios. Essa diferenciação regula andaimes, não reduz objetivo nem dificuldade curricular.

**Interesses** só são usados quando há pelo menos um interesse, quando foi marcada a barreira “Baixo interesse na tarefa” ou “Dificuldade de conectar conteúdo a experiências” e quando o provedor é OpenAI ou Anthropic. O Simulado local não personaliza exemplos. Mesmo ativos, os interesses só podem contextualizar exemplos pela R-012; não podem mudar conceito, números, resposta, dificuldade ou objetivo. Campo vazio significa nenhuma personalização por interesse.

Em **Outra barreira observada**, o professor escreve livremente. Um mapeador determinístico procura somente barreiras cadastradas. Se houver correspondência, as regras existentes relacionadas entram normalmente; se não houver, a descrição fica registrada como lacuna e nenhuma adaptação ou evidência é inventada.

### Controle docente de qualidade — desabilitado

A rubrica docente criada na versão 0.19.0 está preservada no código e nos testes, mas foi retirada do fluxo por decisão do proprietário na versão 0.19.1. Ela não aparece na revisão, não exige preenchimento, não bloqueia a exportação e não entra no relatório. A configuração `CLASSTILPASS_QUALITY_RUBRIC` permanece `false` por padrão e também está explicitamente desligada no `render.yaml`.

A rubrica foi adaptada do relatório técnico *Towards an AI-Augmented Textbook* (LearnLM Team, 2025), no qual especialistas a usaram para avaliar componentes do sistema Learn Your Way. Isso não significa que o artigo tenha validado o ClassTilpass ou cada adaptação isolada. O estudo testou um pacote completo com 60 estudantes, um capítulo, uma sessão e um leitor de PDF como controle.

## Formatos e limites atuais

| Entrada | Leitura e revisão | Saída disponível |
|---|---:|---:|
| HTML, inclusive do ClassAtelier | sim | sim |
| DOCX | sim | sim |
| PDF com texto selecionável | sim | PDF conservador ou DOCX editável reconstruído |
| PPTX | sim | sim, com conferência visual obrigatória |

No PPTX, reescritas preservam a formatação principal da caixa e inserções criam uma nova caixa abaixo da original; o relatório sempre pede conferência de quebras de linha, sobreposição e encaixe. No PDF, o professor escolhe entre duas saídas. O PDF conservador remove de fato o texto original antes de inserir o adaptado, recusa texto que não cabe e novas inserções sem espaço livre. O DOCX editável reconstrói a ordem textual, aplica as mudanças aprovadas e facilita ajustes posteriores, mas não preserva integralmente layout, figuras, fórmulas ou paginação. As duas opções exigem comparação com o PDF original. PDF digitalizado sem texto selecionável continua fora do escopo. O arquivo original nunca é sobrescrito.

## Como executar

Requer Python 3.11 ou mais recente. Na raiz do repositório:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python aplicativo.py
```

Abra `http://127.0.0.1:5000`. O servidor é de desenvolvimento e deve permanecer acessível apenas no computador local; ele não é uma implantação de produção.

Opcionalmente, defina `CLASSTILPASS_SECRET_KEY` no ambiente antes de iniciar. Se ela não for definida, o aplicativo gera uma chave aleatória a cada processo. As chaves dos provedores externos são opcionais: sem elas, o modo simulado local continua funcionando.

## Preparação para homologação hospedada

O repositório inclui `render.yaml` para um serviço Python gratuito executado com Gunicorn e verificação em `/saude`. O diretório temporário pode ser alterado por `CLASSTILPASS_DATA_DIR`. A configuração usa um único processo com quatro threads porque cada trabalho permanece temporariamente em arquivos locais durante o fluxo; aumentar o número de processos exigiria outro mecanismo de coordenação.

As chaves OpenAI e Anthropic devem ser cadastradas como variáveis secretas no painel da hospedagem, nunca gravadas no repositório. O arquivo `.env.local` deste computador não é enviado.

**A presença das chaves dos provedores não autoriza uma publicação aberta.** A hospedagem somente é segura com `CLASSCLAVIS_ENFORCE=true`.

Desde a versão 0.15.3, a portaria do ClassClavis está implementada. Em hospedagem, o endereço direto mostra **Validando seu acesso…**, troca a concessão curta entregue pelo ClassAtrium por uma sessão própria em cookie `HttpOnly` e revalida a licença no ClassClavis antes de cada rota funcional. A sessão do único proprietário é permanente; as demais seguem o prazo devolvido pelo ClassClavis. No desenvolvimento local, a proteção fica desligada por padrão.

### Estrutura local escolhida pelo professor

Em Chrome ou Edge, sob HTTPS, o professor escolhe um diretório pai e o aplicativo cria automaticamente:

```text
ClassTilpass/
├── LEIA-ME.txt
└── trabalhos/
    └── ANO/
        └── DATA_material_identificador/
            ├── original/
            │   └── arquivo enviado
            ├── adaptado/
            │   └── cópia adaptada
            ├── relatorios/
            │   └── relatorio-classtilpass.json
            └── registro.json
```

O navegador só grava nessa árvore depois da autorização explícita do professor. O original é copiado antes do envio. Ao final, o botão **Guardar pacote na pasta ClassTilpass** busca a adaptação e o relatório, grava ambos no computador e solicita ao servidor a eliminação da cópia temporária. Se o navegador não oferecer a API de diretórios ou a permissão for recusada, os downloads separados continuam disponíveis.

## OpenAI e Anthropic

As chaves ficam somente em `.env.local`, ignorado pelo Git. Nunca são colocadas no formulário, no histórico, no material ou nos relatórios.

```bash
# A chave OpenAI pode ser criada pelo fluxo seguro do Codex.
# Para gravar uma chave Anthropic já criada, sem exibi-la no terminal:
python configurar_chave_anthropic.py
```

Modelos são configuração, não regra fixa no código. Os padrões atuais estão documentados em `.env.example` e podem ser substituídos por `OPENAI_MODEL` e `ANTHROPIC_MODEL`.

Na etapa Barreiras, o professor escolhe:

- **Simulado local:** não envia conteúdo, não consome API e é a opção padrão;
- **OpenAI:** envia o pedido estruturado à Responses API;
- **Anthropic:** envia o pedido estruturado à Messages API.

Para OpenAI ou Anthropic, o professor precisa autorizar naquela execução o envio do texto reconhecido, contexto pedagógico, barreiras e interesses informados. O aplicativo não envia o arquivo binário. O provedor gera somente propostas; o motor local valida identificadores, operações, regras, respostas indevidas e alterações numéricas antes de mostrá-las. Evidências, fontes e limitações continuam vindo dos arquivos versionados do ClassTilpass.

O uso das APIs pode gerar cobrança na conta do proprietário. Consulte a [documentação oficial da OpenAI](https://platform.openai.com/docs/overview) e a [documentação oficial da Anthropic](https://docs.anthropic.com/en/api/messages).

Em 7 de dezembro de 2026, as duas integrações foram autenticadas e testadas com o mesmo pedido sintético, sem material real de professor ou estudante. Cada uma devolveu uma proposta estruturada aceita pelo contrato do motor.

## Prazos e permanência dos dados

O histórico permanente fica no diretório `ClassTilpass` escolhido pelo professor e não possui expurgo automático: originais, resultados e relatórios permanecem no computador até que o professor os apague. Em hospedagem, o servidor usa somente uma cópia temporária para processar o trabalho; a rota de finalização elimina essa cópia depois que o pacote é guardado localmente. A portaria do ClassClavis protege o acesso, mas não substitui o consentimento explícito exigido antes de enviar conteúdo a um provedor externo de IA.

## Verificação

O teste `test_aplicativo.py` cobre HTML, DOCX, PPTX, PDF→PDF e PDF→DOCX, recusa de extensão não permitida, objetivo opcional com fallback, barreira livre correspondida e não correspondida, identificadores inválidos, rubrica ausente por padrão e integração da conferência pós-geração. Os testes do motor confirmam que os três níveis de conhecimento prévio selecionam apoios distintos e que o objetivo chega ao pedido do provedor. `test_qualidade.py` preserva a cobertura da rubrica desabilitada, e um teste isolado confirma seu comportamento somente quando a configuração é ligada explicitamente. `geradores/test_verificar_saida.py` cobre confirmações textuais, alertas e hashes. A integração contínua executa esses testes junto com os validadores, leitores, geradores e motor.

O teste `test_acessibilidade.py` verifica a presença do atalho **Pular para o conteúdo principal**, destino de foco em todas as telas funcionais, rótulos associados aos campos, regiões de status e alerta anunciáveis, legenda e cabeçalhos da tabela de histórico e nomes acessíveis dos controles de revisão. O foco de teclado usa contorno sólido de alto contraste. Essa cobertura evita regressões estruturais, mas não substitui a navegação manual com VoiceOver ou NVDA, nem constitui certificação de conformidade WCAG.

Em 7 de dezembro de 2026, a interface foi inspecionada no Chrome em tela larga e com viewport de 390 × 844 px. A validação confirmou a disposição em uma coluna no celular e levou à correção do rodapé para quebrar linhas sem ultrapassar a largura da tela. A capa também passou a explicar explicitamente que uma entrada PDF pode gerar PDF conservador ou DOCX editável reconstruído.
Além das propostas textuais, o professor pode permitir sugestões de apoio visual. A descrição e o texto alternativo são revisados primeiro. A geração do PNG usa a OpenAI somente após um segundo consentimento, guarda o arquivo na pasta local do trabalho e não o insere automaticamente no material.
