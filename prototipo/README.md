# Protótipo de interface do ClassTilpass

Página estática que mostra as telas de **barreiras** e **revisão** descritas em [`docs/design/INTERFACE.md`](../docs/design/INTERFACE.md), com o selo de evidência e o tooltip de fonte.

- Abrir `index.html` no navegador. Precisa de internet para as fontes do Google e para as imagens do rodapé (IFSC e INOVALAB), como no exemplo do padrão.
- **Dados fictícios.** Não há lógica de adaptação, nem dados de alunos, nem chamada a serviço externo de IA.
- O tooltip da primeira sugestão abre já aberto, para mostrar o conteúdo. Fecha com Esc ou pelo botão `Ver fonte`.
- O texto das sugestões e dos tooltips vem de `data/rules.yaml` (R-002, R-003 e R-012) e precisa de revisão por especialistas.

## Origem dos arquivos oficiais

Cópias sem alteração, do repositório [`ecossistema-class-marcas`](https://github.com/rgbittencourt/ecossistema-class-marcas), lidas em 2026-12-05:

| Arquivo aqui | Origem | Tamanho |
|---|---|---:|
| `assets/tokens.css` | `padroes/interface/tokens.css` | 979 bytes |
| `assets/class-shell.css` | `padroes/interface/class-shell.css` | 8227 bytes |
| `assets/classtilpass-icone.svg` | `ecossistema/classtilpass/classtilpass-icone.svg` (versão revista, blob 0351ad23) | 964 bytes |

O ícone foi revisado no repositório de marcas depois da primeira versão deste protótipo (704 bytes), e a cópia foi atualizada. Os estilos próprios ficam em `assets/tilpass.css`, que usa os tokens oficiais. Se o padrão ou a marca mudarem, atualizar as cópias e registrar a versão.

O protótipo usa só o ícone SVG como favicon. A aplicação real deve usar o pacote completo de `ecossistema/classtilpass/` (`favicon.ico`, PNG de 16, 32 e 48 px e ícones de 48 a 512 px).

## Decisões a testar neste protótipo

- Selo de evidência com texto, pontos e tipo de borda, sem usar verde.
- Informação de evidência com 12 px ou mais e `#4A5263`, por causa do contraste.
- O subtítulo da assinatura (9 px, `#7E8998`) e o rótulo dourado (`#9B793E`) seguem o padrão, mas ficam abaixo de AA para texto pequeno. Aguardam decisão.
- Tooltip aberto por botão (foco, Enter e toque), não por mouse.

## Limites

O layout foi conferido em navegador de teste, em 1280 e 390 px de largura, sem rolagem horizontal. Não foram feitos teste com leitor de tela, teste de contraste automático da página inteira, nem teste com professores.
