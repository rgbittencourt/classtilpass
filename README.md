# ClassTilpass

Adaptação de materiais, atividades e avaliações **já existentes** por barreiras de aprendizagem, com cada adaptação ligada a uma fonte científica ou normativa.

Parte do **Ecossistema Digital de Aprendizagem Class** (INOVALAB · IFSC).

> Status: fase de planejamento. Ainda não há código. Este repositório guarda, primeiro, a base de evidências.

## O que é

O professor entrega um material (texto, exercício, prova). O ClassTilpass devolve uma versão adaptada e, para cada mudança, informa **o que mudou, por quê e com base em qual fonte**. A ferramenta **não cria conteúdo do zero** e **não avalia**.

| Ferramenta | Papel |
|---|---|
| ClassAuthor | cria |
| **ClassTilpass** | **adapta** |
| ClassElenchos | avalia (avaliação socrática) |
| ClassSaga | relata a trajetória |

## Origem do nome

*Tilpass* vem do norueguês *tilpasse* ("adaptar"). A *tilpasset opplæring* (educação adaptada) é um princípio da escola norueguesa: o ensino deve ser adaptado às capacidades e condições de cada aluno, por meio de variação e adaptações dentro do grupo, com inclusão como princípio fundamental. Ver [Udir](https://www.udir.no/laring-og-trivsel/tilpasset-opplaring/) e [Udir, parte geral do currículo](https://www.udir.no/lk20/overordnet-del/3.-prinsipper-for-skolens-praksis/3.2-undervisning-og-tilpasset-opplaring/).

## Princípios de projeto

1. **Adaptar por barreira, não por rótulo.** A entrada principal é a barreira observada pelo professor (por exemplo, dificuldade de decodificar texto longo). Perfis por condição (TDAH, dislexia, TEA, discalculia, etc.) são apenas atalhos que *sugerem* barreiras prováveis; o professor confirma, remove ou acrescenta. Laudo é entrada opcional. A política nacional de educação especial inclusiva dispensa laudo para matrícula e apoio; ver [Brasil de Fato](https://www.brasildefato.com.br/2025/10/24/decreto-que-dispensa-laudo-medico-para-inclusao-nas-escolas-elimina-barreira-historica-diz-pedagoga/) e [MEC](https://www.gov.br/mec/pt-br/assuntos/noticias/2026/dezembro/conheca-as-acoes-do-mec-para-garantir-educacao-inclusiva). Numeração e texto legais devem ser conferidos nas fontes oficiais.
2. **Adaptar o acesso, não rebaixar o currículo.** Toda adaptação é classificada como *de acesso* (mesma habilidade avaliada, outro formato) ou *curricular* (muda o que se avalia). A ferramenta avisa quando uma mudança altera o que a questão mede.
3. **Toda regra tem fonte.** Nenhuma adaptação entra sem referência e nível de evidência (ver `docs/evidence/POLITICA.md`). O mesmo dado alimenta os tooltips da interface.
4. **Sem estilos de aprendizagem.** Classificar alunos como visuais, auditivos ou cinestésicos para escolher o formato não tem respaldo em evidência e fica fora da ferramenta. Vários formatos podem ser oferecidos a todos.
5. **Professor no circuito.** Nada é aplicado sem revisão e aprovação docente.
6. **Privacidade.** Dados de saúde são sensíveis (LGPD). Dados de alunos não ficam neste repositório; se existirem, ficam em repositório privado separado.

## Três eixos de adaptação

- **Acessibilidade:** remover obstáculos sem reduzir o conteúdo (leitura em voz alta, instruções em passos, apoio visual, tempo estendido, tarefa em blocos).
- **Instrução (andaimes):** exemplos resolvidos, etapas explícitas, prática com feedback.
- **Engajamento:** exemplos ligados aos interesses do aluno.

## Fundamentos que inspiram o projeto

- **Learn Your Way (Google Research):** reescrita por série e interesses, e múltiplas representações do mesmo conteúdo. Descrição em [Google Research](https://research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai/) e artigo [arXiv 2509.13348](https://arxiv.org/abs/2509.13348). O estudo randomizado relatado tem amostra pequena e comparador passivo; não prova eficácia em outros contextos.
- Resumo e limites das demais fontes: `docs/evidence/fontes.md`.

## Limite honesto da evidência

Há evidência para **práticas pedagógicas específicas**. Não há, nas fontes levantadas até agora, estudos que testem uma ferramenta de IA como esta, com adaptação por barreira, em alunos com TDAH, dislexia, TEA ou discalculia e com resultados de aprendizagem controlados. Essa validação é uma etapa do projeto (piloto com grupo controle e testes de retenção).

## Estrutura prevista

```
/docs/evidence   política de evidências e fontes
/docs/legal      normas (decreto, portarias, PEI)
/docs/design     decisões de projeto e perfis
/data            rules.yaml e profiles.yaml (regras com fonte e nível)
/src             código
/tests
```

## Próximos passos

1. Consolidar `sources.bib` e `docs/evidence/fontes.md` com revisão das fontes primárias.
2. Definir o esquema de `rules.yaml` (id, adaptação, barreira, nível, fontes, limitações, data de revisão).
3. Escrever as primeiras regras, cada uma com fonte.
4. Protótipo de fluxo (barreiras e/ou perfis) com justificativa e tooltips.
5. Piloto com avaliação de efeito.
