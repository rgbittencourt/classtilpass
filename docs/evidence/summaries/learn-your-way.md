# Learn Your Way (Google): o que é e o que a evidência permite concluir

## O que é

Experimento do Google Research e do Google Labs, com a equipe LearnLM. O aluno escolhe a série e interesses. O texto original é reescrito para a série informada, mantendo o escopo, e depois exemplos genéricos são trocados por exemplos ligados aos interesses ([blog do Google Research](https://research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai/)). O sistema também gera outras representações (slides narrados, áudio, mapas mentais) e quizzes interativos ([anúncio](https://blog.google/products-and-platforms/products/education/learn-your-way/)).

## Evidência do próprio Google

- Ensaio randomizado com 60 estudantes de 15 a 18 anos da região de Chicago, aprendendo um capítulo sobre desenvolvimento cerebral na adolescência, com até 40 minutos, contra um leitor digital de PDF.
- Teste imediato: 77% contra 68%. Retenção: 78% contra 67%. Diferenças significativas (p = 0,03) no relatório técnico ([arXiv 2509.13348](https://arxiv.org/html/2509.13348v3)).
- Um artigo posterior em Frontiers in Artificial Intelligence (2026, DOI 10.3389/frai.2026.1783117; autores a confirmar) relata resultado semelhante com 60 estudantes: 9,2 de 12 contra 8,2 de 12 no teste imediato, e 4,7 de 6 contra 4 de 6 na retencião.

## Limites

- O estudo testou o pacote inteiro; não se sabe qual recurso (exemplos personalizados, mapas mentais, quizzes) produziu o ganho.
- Um único capítulo, uma sessão, 60 alunos, sem alunos com deficiência ou transtornos identificados no relato lido.
- O intervalo de retenção é descrito de formas diferentes (3 a 5 dias no blog, 3 dias no relatório, 3 a 7 dias no artigo). Conferir antes de citar.
- A equipe que avaliou é a mesma que desenvolveu o produto.

## Comparação de escopo com o ClassTilpass

| Função | Learn Your Way | ClassTilpass |
|---|---|---|
| Reescrita por série | sim | opcional, como adaptação de acesso, com alerta de construto (R-013) |
| Exemplos por interesse | sim | sim, escolhidos pelo professor com o aluno (R-012) |
| Múltiplos formatos | sim | oferecer a todos, sem rótulo (R-001) |
| Quizzes e feedback | sim | fora do escopo (ClassElenchos) |
| Quem decide | o aluno | o professor valida |

## Decisão provisoria de projeto (2026-12-05)

A personalização por interesse será limitada à troca de exemplos, definida pelo professor com o aluno, com conferência de que conceito, dados e dificuldade se mantêm. A reescrita por série fica como opção separada, com alerta de construto. Sem geração de quizzes. Decisão a rever com piloto.
