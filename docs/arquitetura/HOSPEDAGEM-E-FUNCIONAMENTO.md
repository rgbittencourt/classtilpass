# Hospedagem, formatos de saída e funcionamento (rascunho 0.1)

Estado em 2026-12-05. Decisões provisórias, a confirmar pelo responsável. Complementa [`ENTRADA-E-INTEGRACOES.md`](ENTRADA-E-INTEGRACOES.md), cujo item sobre outros formatos de saída fica superado por este documento.

## 1. Escopo

- Níveis de ensino: fundamental, médio, superior e pós-graduação (confirmado pelo responsável em 2026-12-05).
- A aplicabilidade das regras de `data/rules.yaml` ao ensino superior **não foi levantada**. O selo continua mostrando "Evidência indireta". Para o nível superior, a interface deve acrescentar o aviso "Aplicabilidade ao ensino superior não levantada" nos cartões em que isso valer.
- Revisões sobre UDL no ensino superior (só resumos lidos): uma de 2025 com 20 estudos e 5.293 estudantes relata melhora em aprendizagem, participação e acessibilidade ([Teaching in Higher Education, 2025](https://www.tandfonline.com/doi/full/10.1080/13562517.2025.2465994)); uma revisão sobre estudantes neurodivergentes diz que o efeito foi muitas vezes minado pela falta de conhecimento dos docentes ([Macquarie University](https://researchers.mq.edu.au/en/publications/universal-design-for-learning-in-higher-education-and-its-impact-/)). Isso apoia o marco UDL, não regras específicas.
- A tela de material passa a ter o campo "Nível de ensino" (fundamental, médio, superior, pós-graduação, outro).

## 2. Formatos de saída

A entrada continua sendo PDF. A saída é montada a partir do modelo interno (ver `ENTRADA-E-INTEGRACOES.md`), **não** por conversão do PDF original, e o layout original não é preservado. Por isso o modelo precisa de unidades além da página: slide e planilha com células.

| Formato | Como se gera | Observação |
|---|---|---|
| Word (.docx) | do modelo interno, com estilos de título e lista | formato principal proposto: editável e melhor base para acessibilidade |
| PDF | do modelo interno | saída secundária; não promete conformidade com PDF/UA |
| PowerPoint (.pptx) | conteúdo reorganizado em slides | o professor confere o resultado |
| Excel (.xlsx) | para conteúdo tabular | o professor confere o resultado |
| Documento, Apresentação e Planilha Google | gera o arquivo Office e importa no Drive, que converte no envio ([documentação](https://developers.google.com/workspace/drive/api/guides/manage-uploads)) | exige autorização da conta Google do professor; escopos a definir |

O Drive também exporta arquivos Google para docx, xlsx, pptx e PDF ([tipos de exportação](https://developers.google.com/workspace/drive/api/guides/ref-export-formats)).

### Acessibilidade das saídas

Um arquivo gerado a partir de texto não é acessível por padrão: tags, ordem de leitura e texto alternativo exigem revisão humana, e a remediação por IA erra em tabelas, várias colunas e páginas escaneadas ([Nutrient](https://www.nutrient.io/blog/pdf-remediation/); [Apex CoVantage](https://www.apexcovantage.com/resources/blog/limits-of-ai-pdf-remediation-for-ada-compliance)). A Universidade do Arizona recomenda considerar Word ou HTML antes do PDF ([guia](https://accessibility.arizona.edu/documents-media/pdf-remediation)). A interface avisa que nenhum formato garante acessibilidade completa e pede verificação com leitor de tela antes de distribuir.

## 3. Hospedagem

| Opção | Serve para | Limite |
|---|---|---|
| GitHub Pages | interface e processamento no navegador | só arquivos estáticos; sem código de servidor e sem segredos; site até 1 GB, banda de 100 GB por mês (limite flexível); não é permitido para SaaS comercial ([limites](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)) |
| Página estática mais proxy serverless | guardar a chave do serviço de IA fora do navegador | exige outro provedor |
| Servidor institucional (IFSC) | controle total dos dados | não sei se existe; depende do IFSC |

**Proposta:** fase 1 no GitHub Pages, com o PDF lido no navegador (o arquivo não sai do computador do professor). A etapa de IA não roda assim, porque uma chave não pode ficar numa página estática. Na fase 2, um proxy pequeno guarda a chave e repassa as chamadas.

### Dados e LGPD

Se o provedor de IA ficar no exterior, enviar o material é transferência internacional de dados (LGPD, art. 33). A Resolução CD/ANPD nº 19/2024 aprovou cláusulas-padrão para isso ([notícia](https://www.baguete.com.br/noticias/o-custo-oculto-da-ia-gratuita)). A confirmar em fonte primária e com assessoria jurídica. O material de terceiros tem direitos autorais, e a responsabilidade pelo uso é do professor.

## 4. Como funciona

1. O professor envia o PDF, lido no navegador (OCR se for digitalizado).
2. O texto vira o modelo interno; o professor confirma o que foi lido, o nível de ensino e o objetivo de aprendizagem.
3. O professor marca as barreiras; as regras de `rules.yaml` decidem quais sugestões aparecem, com base teórica e empírica.
4. Uma IA propõe as reescritas; cada mudança aparece como antes e depois. Esta é a única etapa que exige servidor.
5. O professor aceita, edita ou rejeita; o histórico registra a decisão.
6. O sistema gera os formatos escolhidos ou envia ao Drive.

O histórico fica primeiro no navegador, sem contas.

## 5. Decisões pendentes

- Confirmar o GitHub Pages para a fase 1.
- Escolher o serviço de IA, onde fica a chave e quem paga.
- Decidir onde o histórico fica guardado depois do navegador.
- Definir os escopos de acesso ao Google Drive e se a verificação do aplicativo pelo Google será necessária.
- Testar a fidelidade das bibliotecas de leitura e geração de arquivos com materiais reais.
- Atualizar `INTERFACE.md` (campo de nível, painel de saída) e `ENTRADA-E-INTEGRACOES.md`.
