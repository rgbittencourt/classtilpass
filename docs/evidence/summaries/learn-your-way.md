# Learn Your Way (Google): o que é e o que a evidência permite concluir

## O que é

Experimento do Google Research e do Google Labs, com a equipe LearnLM. O aluno escolhe a série e interesses. O texto original é reescrito para a série informada, mantendo o escopo, e depois exemplos genéricos são trocados por exemplos ligados aos interesses ([blog do Google Research](https://research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai/)). O sistema também gera outras representações (slides narrados, áudio, mapas mentais) e quizzes interativos ([anúncio](https://blog.google/products-and-platforms/products/education/learn-your-way/)).

## Evidência do próprio Google

- Ensaio randomizado com 60 estudantes de 15 a 18 anos da região de Chicago, aprendendo um único capítulo sobre desenvolvimento cerebral na adolescência durante 20 a 40 minutos, contra o Adobe Acrobat Reader.
- Teste imediato: 77% contra 68%. Retenção três dias depois: 78% contra 67%. As duas diferenças foram significativas (p = 0,03) no relatório técnico ([arXiv 2509.13348](https://arxiv.org/html/2509.13348v3)); 58 dos 60 participantes completaram a retenção.
- Um artigo posterior em Frontiers in Artificial Intelligence (2026, DOI 10.3389/frai.2026.1783117; autores a confirmar) relata resultado semelhante com 60 estudantes: 9,2 de 12 contra 8,2 de 12 no teste imediato, e 4,7 de 6 contra 4 de 6 na retenção.

## Limites

- O estudo testou o pacote inteiro; não se sabe qual recurso (exemplos personalizados, mapas mentais, quizzes) produziu o ganho.
- Um único capítulo, uma sessão, 60 alunos, sem alunos com deficiência ou transtornos identificados no relato lido.
- O relatório técnico informa envio da avaliação de retenção três dias depois e prazo adicional de quatro dias para respondê-la. Não converter isso em um intervalo uniforme sem explicar o procedimento.
- A equipe que avaliou é a mesma que desenvolveu o produto.
- O artigo não isolou o efeito da reescrita por série, da personalização por interesse, das representações, das perguntas nem dos quizzes.

## Rubrica pedagógica do artigo

Três especialistas avaliaram cada componente gerado em dez dimensões: fidelidade/exatidão, cobertura, ênfase, engajamento, carga cognitiva, aprendizagem ativa, metacognição, motivação e curiosidade, adaptabilidade/personalização e clareza do objetivo e dos critérios de sucesso. A escala era atende, parcial/neutro, não atende, além de não se aplica ou não foi possível avaliar.

O ClassTilpass adotou uma versão resumida e redigida em linguagem própria dessa rubrica em `data/rubrica-qualidade.yaml`. Trata-se de um controle docente e de auditoria, não de uma nova regra de adaptação nem de evidência de eficácia. Fidelidade, cobertura e alinhamento ao objetivo são critérios de liberação: uma reprovação interrompe a exportação até que as propostas sejam corrigidas ou rejeitadas.

## Comparação de escopo com o ClassTilpass

| Função | Learn Your Way | ClassTilpass |
|---|---|---|
| Reescrita por série | sim | opcional, como adaptação de acesso, com alerta de construto (R-013) |
| Exemplos por interesse | sim | sim, escolhidos pelo professor com o aluno (R-012) |
| Múltiplos formatos | sim | o formato de saída acompanha a entrada; opções internas de adaptação são oferecidas sem “estilo de aprendizagem” (R-001) |
| Quizzes e feedback | sim | fora do escopo (ClassElenchos) |
| Quem decide | o aluno | o professor valida |

## Decisão de projeto (2026-12-11)

A personalização por interesse permanece limitada à troca de exemplos, definida pelo professor com o aluno, com conferência de que conceito, dados e dificuldade se mantêm. A reescrita por série continua como opção separada e sem evidência direta isolada, com alerta de construto. Quizzes e feedback estudantil pertencem ao ClassElenchos, não ao ClassTilpass. A rubrica pedagógica passa a integrar a revisão e o relatório de auditoria.
