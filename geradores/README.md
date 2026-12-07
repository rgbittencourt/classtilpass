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

## Limites desta versão

- ainda não há gerador para PDF;
- o fluxo funcional liga leitura, revisão e exportação para HTML, DOCX e PPTX;
- alterações em partes com formatação muito variada dentro do mesmo parágrafo podem exigir revisão visual;
- o relatório é JSON e ainda não possui apresentação amigável para o professor.
