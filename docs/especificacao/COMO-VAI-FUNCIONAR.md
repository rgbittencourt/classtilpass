# Como vai funcionar (especificação 0.4, 2026-12-07)

O que aparece como testado foi testado em ambiente temporário com LibreOffice, nunca no Word ou no PowerPoint.

## 1. Fluxo do professor

1. **Enviar o arquivo.** PDF, HTML gerado pelo ClassAtelier, PPTX ou DOCX. Arquivo protegido, PDF digitalizado sem OCR confiável e PDF de slides são recusados com mensagem clara.
2. **Preencher o contexto.** Tipo do material; nível de ensino (fundamental, médio, superior, pós-graduação, outro); disciplina; ano ou período; **objetivo de aprendizagem** (opcional, mas recomendado; em branco preserva conservadoramente o objetivo identificado no material); e **conhecimento prévio da turma** (primeiro contato, conhecimentos básicos ou domínio dos conceitos principais; obrigatório, porque muda quais apoios se aplicam). Objetivos anteriores podem ser reutilizados por disciplina e HTMLs do ClassAtelier podem fornecer o objetivo.
3. **Informar barreiras.** Marcar barreiras cadastradas ou descrever outra barreira. Texto livre nunca autoriza uma adaptação nova: ele apenas ativa correspondências já catalogadas; sem correspondência, registra-se uma lacuna.
3. **Escolher a necessidade.** O professor pode marcar condições/perfis (TDAH, autismo, dislexia, discalculia etc.) ou barreiras observadas (leitura, visão, atenção, instruções, matemática etc.). Perfis apenas pré-selecionam barreiras, que aparecem para confirmação. Opção separada: "incluir sugestões sem evidência direta" (regras de lacuna).
4. **Conferir o que foi lido.** Lista de blocos por página ou slide, com o que é editável e o que não é. O professor corrige o que foi lido errado, por exemplo qual texto é o título do slide.
5. **Receber sugestões.** O motor (ver `MOTOR-DE-SUGESTOES.md`) devolve mudanças pendentes.
6. **Decidir.** Para cada mudança: aceitar, editar e aceitar, ou rejeitar. Ao exportar, pede nome de quem validou e data.
7. **Baixar.** HTML, PPTX e DOCX conservam o formato. Para PDF, o professor escolhe PDF adaptado ou DOCX editável reconstruído. O arquivo traz somente mudanças aceitas e vem acompanhado de relatório de auditoria e alertas de fidelidade.

## 2. Telas

- **Início:** envio, contexto, barreiras. Aviso fixo: o texto do material vai ao provedor de IA escolhido; não envie dados de alunos.
- **Leitura:** blocos por página ou slide; diagnóstico do arquivo (seção 6).
- **Revisão:** um cartão por mudança, lado a lado antes e depois, com a regra (ex.: R-003) e o nível de evidência em texto e ícone, nunca só cor; a aplicabilidade (direta ou indireta) e a limitação da regra, resumida; "Por quê" (texto da IA, rotulado como tal) e "Base" (do `rules.yaml` e das fichas teóricas, com links); os alertas (construto em prova, números diferentes, regra sem evidência direta); e os botões Aceitar, Editar e aceitar, Rejeitar. Filtros por regra e por decisão.
- **Exportação:** formato, avisos pendentes, nome e data de quem validou.

Interface em português do Brasil, acessível por teclado e leitor de tela, com contraste AA nas telas novas.

## 3. O que acontece por dentro

```
arquivo -> leitor (PDF, HTML, PPTX ou DOCX) -> material (modelo interno, validado no esquema)
  -> professor confere a leitura -> motor (regras + IA) -> mudanças pendentes
  -> professor decide -> mudanças aceitas -> gerador do formato -> arquivo + relatório
```

O modelo interno (`modelo/material.schema.json`) é neutro. Cada bloco tem tipo, ordem, texto, se é editável e posição na origem. As mudanças ficam separadas do conteúdo, com antes, depois, regra, versão das regras, decisão, quem validou e data.

## 4. Entradas

| Entrada | Leitor | Observações testadas |
|---|---|---|
| PDF de prova | `leitor_pdf.py` | Prova de 4 páginas: 10 questões somando 10,0 pontos, 11 subitens, 6 opções, 14 linhas de resposta, 3 tabelas e 1 figura, todos reconhecidos |
| PDF de aula | `leitor_pdf.py` | Duas aulas (33 e 27 páginas) lidas depois de dois ajustes; ainda há falsos títulos (linhas com fórmula, legendas) |
| PPTX | `leitor_pptx.py` | Dois conjuntos de 58 slides: 1 título, 58 notas, rodapés e figuras com texto alternativo por slide |
| HTML | a construir | Upload de HTML, principalmente o pacote gerado pelo ClassAtelier; preservar CSS, mídia, scripts permitidos e estrutura |
| DOCX | a construir | Exercícios, atividades e avaliações; editar uma cópia preservando estilos e estrutura |
| ClassAtelier | integração de conteúdo opcional | Única integração prevista; também deve funcionar por upload do HTML exportado |
| Imagem escaneada | fora do escopo | Exige OCR; bloco por OCR precisa de `confianca` |

## 5. Saídas

### Regra comum de saída

PPTX, DOCX e HTML são alterados sobre uma cópia do original. PDF pode continuar PDF ou gerar um DOCX textual reconstruído. A opção DOCX prioriza editabilidade e precisa advertir que layout, figuras, fórmulas e paginação podem não ser preservados. Não há exportação XLSX ou Google Drive no escopo aprovado.

### DOCX reconstruído de PDF

Reconstruído a partir dos blocos, não copiado: muda o desenho da página, não o conteúdo nem a ordem.

- Título 1 para o primeiro título; os seguintes em Título 2, e numeração do tipo 1.1 em Título 3. Cada questão é Título 2 formatado como o corpo (negrito, preto).
- Idioma pt-BR e propriedade título do documento.
- Parágrafo comum para texto; recuo para subitem e opção; recuo de primeira linha quando o original tinha.
- Linhas de resposta: um parágrafo por linha com tabulação e guia sublinhada, e não sequência de sublinhados nem parágrafo vazio. **Não testado com leitor de tela.**
- Tabelas: linha de cabeçalho marcada quando todas as células da primeira linha têm texto; caso contrário, aviso. Células vazias geram aviso.
- Figuras recortadas do PDF de origem pela posição guardada. O texto alternativo vem do modelo; se vazio, aviso para o professor descrever ou marcar como decorativa. Nunca inventar a descrição.
- Só mudanças `aceita` e `editada` entram. `pendente` e `rejeitada` são ignoradas. Opção de destacar o texto alterado.
- Avisos devolvidos: sem Título 1, tabela sem cabeçalho, células vazias, figura sem texto alternativo, linhas de resposta não verificadas.
- Teste de aceite: palavras do modelo e do DOCX idênticas e na mesma ordem (782 e 782 na prova real); semelhança de palavras com o texto do PDF original acima de 98% (obtido 98,8%, diferenças só de pontuação e da ordem da legenda de uma tabela); páginas na renderização iguais às do original (4 e 4).

### PPTX

**Editar o arquivo original no lugar**, não reconstruir: cada conjunto de slides testado tinha cerca de 700 formas desenhadas.

- O bloco precisa guardar `origem.forma_id` para achar a forma. Hoje o modelo guarda só a caixa.
- Reescrever texto: troca o texto parágrafo a parágrafo e conserva a formatação do primeiro trecho; formatação variada dentro do parágrafo se perde. Medir estouro: no teste, o texto de um cartão passou de 268 para 290 de altura num cartão que termina em 297.
- Teste feito: reescrita em um cartão alterou só o slide 4 (57 slides idênticos na renderização).
- Ordem de leitura: mover o título para primeiro mudou o visual de 3 de 58 slides, porque o método escolheu como título um cartão de número em destaque, que foi para trás de outro painel. Por isso a reordenação só ocorre depois que o professor confirma o título, e a renderização é conferida de novo.
- Marcar o título como marcador de título do PowerPoint: não feito; só com teste no PowerPoint.
- Aceite: nenhum slide fora do esperado muda na renderização acima do ruído (até 0,02% dos pixels).

### HTML

Editar uma cópia do pacote HTML. Preservar estrutura, CSS, mídia e comportamento que não seja alvo da adaptação. As alterações devem ser identificáveis por bloco e não podem quebrar os contratos usados pelo ClassAtelier.

### PDF

PDF: devolver um novo PDF. PDFs com texto e estrutura recuperáveis podem ser adaptados; arquivos digitalizados, protegidos, com várias colunas ou composição impossível de preservar exigem conferência ou recusa. PDF acessível etiquetado ainda não foi verificado.

## 6. Diagnóstico técnico do arquivo

Independe de barreira. Resultado do PPTX testado: 58 de 58 slides sem marcador de título; o título não é o primeiro na ordem de leitura em 57 de 58; 73% dos trechos com tamanho explícito abaixo de 18 pt (menor fonte 10 pt); figuras com texto alternativo útil. Regras em `data/regras-arquivo.yaml`. A correção é sempre proposta, nunca silenciosa.

## 7. Falhas previstas

Arquivo protegido ou sem texto selecionável; PDF de slides; resposta da IA que não é JSON; resposta que cita bloco ou regra inexistente; estouro de texto no PPTX; chave ou modelo ausente; limite do provedor. Cada falha tem mensagem em português e nunca perde decisões já tomadas.

## 8. Privacidade e histórico

Histórico inicialmente local. Sem dados de alunos. Interesses só se o professor informar, com o mínimo. O texto do material sai para o provedor escolhido; avisar antes de enviar. Logs sem texto de material e sem chaves.

## 9. Fora do escopo

Criar conteúdo completo, avaliar alunos, diagnosticar, gerar imagens (primeira versão), converter livremente entre formatos além de PDF→DOCX ou integrar conteúdo com qualquer aplicativo diferente do ClassAtelier.
