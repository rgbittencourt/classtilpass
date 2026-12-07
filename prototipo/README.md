# Protótipo de interface do ClassTilpass (0.3.0)

Cinco páginas estáticas que mostram o fluxo descrito em [`docs/design/INTERFACE.md`](../docs/design/INTERFACE.md):

| Página | Etapa |
|---|---|
| `index.html` | Entrada: abrir PDF, HTML, PPTX ou DOCX |
| `material.html` | 1. Confirmar o que foi lido do arquivo |
| `barreiras.html` | 2. Marcar barreiras e ver sugestões com base teórica e base empírica |
| `revisao.html` | 3. Revisar as mudanças e validar |
| `historico.html` | Registro das adaptações |

- Abrir `index.html` no navegador. Precisa de internet para as fontes do Google e para as imagens do rodapé (IFSC e INOVALAB), como no exemplo do padrão.
- **Dados fictícios.** Não há leitura real de arquivo, lógica de adaptação, dados de alunos nem chamada a serviço de IA.
- Em `barreiras.html`, o painel de fonte da primeira sugestão abre já aberto, para mostrar o conteúdo. Cada botão "Ver base teórica e fontes" abre e fecha o painel dentro do cartão.
- O texto das sugestões e dos painéis vem de `data/rules.yaml` (R-002, R-003 e R-012) e de `data/teorias.yaml`, e precisa de revisão por especialistas.

## Origem dos arquivos oficiais

Cópias sem alteração, do repositório [`ecossistema-class-marcas`](https://github.com/rgbittencourt/ecossistema-class-marcas), lidas em 2026-12-05:

| Arquivo aqui | Origem | Tamanho |
|---|---|---:|
| `assets/tokens.css` | `padroes/interface/tokens.css` | 979 bytes |
| `assets/class-shell.css` | `padroes/interface/class-shell.css` | 8227 bytes |
| `assets/classtilpass-icone.svg` | `ecossistema/classtilpass/classtilpass-icone.svg` (versão revista, blob 0351ad23) | 964 bytes |

Os estilos próprios ficam em `assets/tilpass.css`, que usa os tokens oficiais. Se o padrão ou a marca mudarem, atualizar as cópias e registrar a versão. O protótipo usa só o ícone SVG como favicon; a aplicação real deve usar o pacote completo de `ecossistema/classtilpass/`.

## Decisões a testar neste protótipo

- Selo de evidência com texto, pontos e tipo de borda, sem usar verde.
- Base teórica e base empírica em linhas separadas, e "Ainda não levantada" quando não há teoria com fonte lida.
- Painel de fonte dentro do cartão, no lugar de tooltip flutuante: o tooltip aberto cobria o botão do cartão seguinte.
- Informação de evidência com 12 px ou mais e `#4A5263`, por causa do contraste.
- O subtítulo da assinatura (9 px, `#7E8998`) e o rótulo dourado (`#9B793E`) seguem o padrão, mas ficam abaixo de AA para texto pequeno. Aguardam decisão.

## Limites

O layout foi conferido em navegador de teste, em 1280 e 390 px de largura, sem rolagem horizontal. As telas de revisão e histórico foram conferidas antes da consolidação do CSS e não foram renderizadas de novo. Não foram feitos teste com leitor de tela, teste de contraste automático da página inteira, nem teste com professores.
