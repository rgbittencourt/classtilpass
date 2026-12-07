# Escopo aprovado do ClassTilpass

Estado: decisão do responsável pelo projeto em 2026-12-07.

## Finalidade

O ClassTilpass recebe um material didático existente, aplica adaptações escolhidas pelo professor e devolve uma cópia. HTML, PPTX e DOCX mantêm o formato; PDF pode permanecer PDF ou virar um DOCX textual editável reconstruído. Ele não é uma ferramenta de autoria do zero, diagnóstico ou avaliação.

| Material recebido | Formato | Material devolvido |
|---|---|---|
| Aula ou outro documento fechado | PDF | PDF adaptado ou DOCX editável reconstruído |
| Aula exportada pelo ClassAtelier | HTML | HTML adaptado |
| Apresentação de slides | PPTX | PPTX adaptado |
| Exercícios, atividades ou avaliações editáveis | DOCX | DOCX adaptado |

Não há conversão livre entre formatos. A única exceção é PDF→DOCX, oferecida quando a editabilidade for mais importante que a fidelidade visual. O relatório de alterações pode ser baixado separadamente, mas não substitui o arquivo adaptado.

## Como o professor informa a necessidade

Há duas entradas equivalentes:

1. **Por condição ou perfil:** TDAH, autismo, dislexia, discalculia e outros perfis cadastrados.
2. **Por barreira observada:** dificuldade de leitura, baixa visão ou outra dificuldade visual, dificuldade para manter a atenção, compreender instruções, organizar etapas, interpretar representações matemáticas e outras barreiras cadastradas.

Escolher uma condição **não é um diagnóstico e não aplica uma receita automática**. A condição funciona como atalho para pré-selecionar barreiras prováveis. Antes do processamento, o professor vê essas barreiras e pode incluir, retirar ou corrigir qualquer uma.

O motor combina:

- formato e estrutura do arquivo;
- tipo do material e objetivo de aprendizagem;
- nível de ensino e familiaridade da turma;
- condições e/ou barreiras confirmadas;
- regras de adaptação e acessibilidade cadastradas;
- limites de evidência de cada regra.

## Resultado e controle docente

O aplicativo pode preparar todas as alterações aplicáveis, mas nenhuma alteração é silenciosa. O professor recebe uma comparação do antes e depois, com justificativa, evidência, limitações e alertas. Pode revisar individualmente ou usar uma ação em lote, mantendo a possibilidade de desfazer ou editar antes da exportação.

Em atividade ou avaliação, a ferramenta nunca resolve a questão. Mudanças capazes de alterar o objetivo ou o construto avaliado exigem aviso explícito.

## Integrações

A única integração de conteúdo prevista é com o **ClassAtelier**, por meio do HTML que ele gera. O ClassTilpass também aceita esse HTML por upload, sem exigir integração direta.

Não haverá integração de conteúdo com ClassAuthor, ClassElenchos, ClassAcervo, Google Drive ou outros aplicativos. Eventuais serviços comuns do Ecossistema Class para identidade, licenciamento, catálogo ou lançamento não transformam esses aplicativos em origem ou destino de conteúdo do ClassTilpass.

## Requisitos de preservação

- O formato de saída é igual ao de entrada, exceto pela opção explícita PDF→DOCX editável.
- O original nunca é sobrescrito; o resultado é um novo arquivo.
- Somente partes explicitamente editáveis podem mudar.
- Elementos não alterados devem conservar conteúdo, ordem e, na medida tecnicamente possível, aparência, estilos, mídia, metadados e acessibilidade.
- PPTX, DOCX e HTML devem ser editados sobre uma cópia do original, preservando sua estrutura.
- PDF requer tratamento próprio: preservar formato não significa que todo PDF seja estruturalmente editável. O aplicativo deve detectar PDF digitalizado, protegido ou cuja reconstrução segura não seja possível e pedir revisão, em vez de prometer fidelidade inexistente.
- O relatório registra o que mudou, por qual regra, quem validou e quando.

## Fora do escopo

- criar conteúdo completo do zero;
- diagnosticar ou armazenar laudo de estudante;
- escolher adaptação apenas pelo nome de uma condição;
- avaliar ou atribuir nota;
- entregar respostas de exercícios;
- converter livremente entre formatos, além da opção controlada PDF→DOCX;
- integrar conteúdo com aplicativos diferentes do ClassAtelier.
