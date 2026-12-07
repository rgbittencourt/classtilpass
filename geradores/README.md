# Geradores no formato original

Os geradores trabalham sobre uma cópia e nunca sobrescrevem o arquivo original. Somente mudanças com decisão `aceita` ou `editada` são aplicadas; `pendente` e `rejeitada` são ignoradas e registradas no relatório.

Antes de alterar, o gerador confere se o trecho original ainda corresponde ao conteúdo revisado. Se o arquivo mudou depois da revisão, a exportação é recusada sem criar uma saída parcial.

## DOCX → DOCX

```bash
python geradores/gerar_docx.py original.docx material.json adaptado.docx --relatorio relatorio.json
```

- reescreve texto preservando a formatação do primeiro trecho do parágrafo;
- adiciona novo parágrafo depois do bloco de referência;
- remove somente o parágrafo aprovado;
- tabelas, figuras, fórmulas e rodapés continuam protegidos nesta etapa.

## HTML → HTML

```bash
python geradores/gerar_html.py original.html material.json adaptado.html --relatorio relatorio.json
```

- localiza elementos por `id` ou pelo localizador estrutural produzido pelo leitor;
- preserva CSS, JavaScript e elementos que não foram alvo da adaptação;
- reescritas mantêm a estrutura de marcação interna sempre que possível;
- parágrafos adicionados recebem `data-classtilpass-regra` para auditoria;
- a saída é uma nova serialização HTML e precisa ser testada com um pacote real do ClassAtelier antes de ser considerada compatível com todos os seus recursos.

## PPTX → PPTX

```bash
python geradores/gerar_pptx.py original.pptx material.json adaptado.pptx --relatorio relatorio.json
```

- localiza a caixa textual pelo identificador interno da forma preservado pelo leitor;
- reescreve o texto usando a formatação principal da caixa original;
- adiciona uma nova caixa abaixo da caixa de referência somente quando há espaço seguro no slide;
- preserva as demais formas, imagens e slides;
- recusa a exportação se o texto original mudou depois da revisão;
- registra avisos de layout no relatório, pois encaixe, quebras de linha e sobreposição exigem conferência visual no PowerPoint ou equivalente.

## PDF → PDF

```bash
python geradores/gerar_pdf.py original.pdf material.json adaptado.pdf --relatorio relatorio.json
```

- funciona somente em PDF com texto selecionável;
- remove realmente o texto original antes de inserir a versão adaptada, evitando conteúdo oculto duplicado;
- mantém o texto novo selecionável;
- recusa reescritas que não cabem na caixa original;
- só adiciona texto quando detecta espaço livre antes do próximo bloco;
- preserva páginas e elementos não selecionados, mas fundos complexos e tipografia exigem conferência visual;
- recusa a exportação se o texto original mudou depois da revisão.

## PDF → DOCX editável reconstruído

```bash
python geradores/gerar_docx_de_pdf.py original.pdf material.json adaptado.docx --relatorio relatorio.json
```

- reconstrói o texto em um novo DOCX, organizado por página;
- aplica somente mudanças aceitas ou editadas;
- mantém títulos, questões, listas, tabelas textuais e linhas de resposta em estruturas editáveis;
- não incorpora automaticamente as figuras extraídas do PDF e deixa um aviso no ponto correspondente;
- não promete preservar fontes, fundos, composição visual ou número de páginas;
- inclui no próprio documento um aviso para comparação com o PDF original.

## Limites desta versão

- o fluxo funcional liga leitura, revisão e exportação para os quatro formatos;
- alterações em partes com formatação muito variada dentro do mesmo parágrafo podem exigir revisão visual;
- o relatório é JSON e ainda não possui apresentação amigável para o professor.
