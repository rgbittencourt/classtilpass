# Entrada de materiais e integrações (rascunho 0.1)

Estado em 2026-12-05. Documento de decisão de arquitetura, sem código.

## 1. Decisão sobre a entrada

- O ClassTilpass recebe **PDF** enviado pelo professor: aula, atividade, exercícios ou prova.
- **Não** recebe material do ClassAuthor. Essa decisão é definitiva, por orientação do responsável pelo projeto.
- ClassAtelier e ClassElenchos **podem** ser origem de material no futuro. Nada disso está definido.
- Na saída, o primeiro formato é um PDF novo; o original não é alterado.

## 2. Modelo interno neutro

Para não amarrar o núcleo ao PDF, o ClassTilpass trabalha com um modelo interno de material, e cada origem tem um importador.

| Parte | Conteúdo |
|---|---|
| Material | id local, tipo (aula, atividade, exercícios, prova), disciplina, etapa, objetivo de aprendizagem informado pelo professor |
| Blocos | título, parágrafo, questão, alternativa, figura, fórmula, tabela, lista; ordem; origem (página e posição); confiança da leitura; se é editável |
| Mudanças | bloco afetado, operação (adicionar, remover, reescrever), antes, depois, regra (id e versão), decisão (aceita, editada, rejeitada), quem validou, data |

Figuras e fórmulas entram como blocos **não editáveis** na primeira versão. O núcleo (barreiras, regras, revisão, histórico) só conhece esse modelo.

## 3. Importadores e exportadores

| Item | Situação |
|---|---|
| Importador de PDF | primeiro a construir |
| Importador do ClassAtelier | possível no futuro; contrato a definir com a ferramenta |
| Importador do ClassElenchos | possível no futuro; contrato a definir com a ferramenta |
| ClassAuthor | não será origem |
| Exportador de PDF | primeiro a construir |

Fazer o importador de uma ferramenta nova significa converter o material dela para o modelo interno, sem mexer no resto.

## 4. Riscos conhecidos da entrada por PDF

- PDF digitalizado (imagem) exige reconhecimento de texto (OCR), com erros. O professor precisa conferir.
- A ordem de leitura de PDFs com colunas, tabelas e caixas pode sair errada.
- Fórmulas, frações e figuras não são texto simples. Na primeira versão, ficam como estão.
- Gerar um PDF novo e acessível a partir do texto extraído tem limites; a qualidade precisa ser testada.
- Material de terceiros (por exemplo, páginas de livro didático) pode ter direitos autorais. A responsabilidade pelo uso é do professor; a interface deve lembrar disso.
- O PDF pode conter dados de alunos. A interface pede que não se envie (LGPD, art. 14).

## 5. Decisões pendentes

- Onde o PDF é processado: no navegador do professor ou em servidor.
- Qual serviço de IA gera as propostas de adaptação, com que chave e quais dados são enviados.
- Por quanto tempo arquivos e histórico são guardados e onde.
- Se haverá outro formato de saída além do PDF.
- Como o ClassClavis (acesso e licenças) se encaixa no uso do ClassTilpass.
