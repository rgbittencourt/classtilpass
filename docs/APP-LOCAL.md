# Aplicativo local do ClassTilpass

## O que esta versão entrega

A versão 0.19.0 liga as peças já existentes em um fluxo funcional para o professor:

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
11. rubrica docente de qualidade pedagógica, registrada no relatório antes da exportação.

Perfis são atalhos editáveis para barreiras. Eles não diagnosticam o estudante e não aplicam adaptações automaticamente. O professor continua responsável por confirmar as barreiras e decidir cada mudança.

### Controle docente de qualidade

Na revisão, depois de decidir cada proposta, o professor avalia o conjunto em dez dimensões: fidelidade, cobertura, ênfase, engajamento, carga cognitiva, aprendizagem ativa, metacognição, motivação, adaptabilidade e alinhamento ao objetivo. A escala permite “Atende”, “Atende parcialmente”, “Não atende” e “Não se aplica”. Se Fidelidade, Cobertura ou Objetivo forem reprovados, as decisões são salvas, mas a exportação é interrompida para correção. A avaliação, o responsável, a data, a versão da rubrica e a fonte ficam no relatório.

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

O teste `test_aplicativo.py` cobre HTML, DOCX, PPTX, PDF→PDF e PDF→DOCX, recusa de extensão não permitida, objetivo obrigatório sem resíduos, identificadores inválidos, bloqueio pelos critérios críticos da rubrica e integração da conferência pós-geração. `test_qualidade.py` cobre a estrutura, o preenchimento e as reprovações críticas da rubrica. `geradores/test_verificar_saida.py` cobre confirmações textuais, alertas e hashes. A integração contínua executa esses testes junto com os validadores, leitores, geradores e motor.

O teste `test_acessibilidade.py` verifica a presença do atalho **Pular para o conteúdo principal**, destino de foco em todas as telas funcionais, rótulos associados aos campos, regiões de status e alerta anunciáveis, legenda e cabeçalhos da tabela de histórico e nomes acessíveis dos controles de revisão. O foco de teclado usa contorno sólido de alto contraste. Essa cobertura evita regressões estruturais, mas não substitui a navegação manual com VoiceOver ou NVDA, nem constitui certificação de conformidade WCAG.

Em 7 de dezembro de 2026, a interface foi inspecionada no Chrome em tela larga e com viewport de 390 × 844 px. A validação confirmou a disposição em uma coluna no celular e levou à correção do rodapé para quebrar linhas sem ultrapassar a largura da tela. A capa também passou a explicar explicitamente que uma entrada PDF pode gerar PDF conservador ou DOCX editável reconstruído.
