# ClassTilpass

Adaptação de materiais, atividades e avaliações **já existentes** por barreiras de aprendizagem, com cada adaptação ligada a uma fonte científica ou normativa.

Parte do **Ecossistema Digital de Aprendizagem Class** (INOVALAB · IFSC).

> Status (2026-12-06): base de evidências, protótipo de interface (maquete), modelo interno e leitores de PDF e PPTX. **O aplicativo ainda não existe**; está especificado para ser construído por um agente de código. Comece por [`AGENTES.md`](AGENTES.md).

## O que é

O professor entrega um material (aula, atividade, exercícios ou prova). O ClassTilpass devolve uma versão adaptada e, para cada mudança, informa **o que mudou, por quê e com base em qual fonte**. A ferramenta **não cria conteúdo do zero** e **não avalia**. Nada vale sem a decisão do professor.

| Ferramenta | Papel |
|---|---|
| ClassAuthor | cria (nunca será integrado ao ClassTilpass) |
| **ClassTilpass** | **adapta** |
| ClassElenchos | avalia (avaliação socrática) |
| ClassSaga | relata a trajetória |

Entrada: PDF para documentos e PPTX para slides. Saídas desejadas: DOCX, PPTX, PDF, XLSX e formatos do Google Drive. Atende ensino fundamental, médio e superior.

## Origem do nome

*Tilpass* vem do norueguês *tilpasse* ("adaptar"). A *tilpasset opplæring* (educação adaptada) é um princípio da escola norueguesa: o ensino deve ser adaptado às capacidades e condições de cada aluno, por meio de variação e adaptações dentro do grupo, com inclusão como princípio fundamental. Ver [Udir](https://www.udir.no/laring-og-trivsel/tilpasset-opplaring/) e [Udir, parte geral do currículo](https://www.udir.no/lk20/overordnet-del/3.-prinsipper-for-skolens-praksis/3.2-undervisning-og-tilpasset-opplaring/).

## Princípios de projeto

1. **Adaptar por barreira, não por rótulo.** A entrada principal é a barreira observada pelo professor. Perfis por condição são atalhos que sugerem barreiras prováveis; o professor confirma, remove ou acrescenta. Laudo é entrada opcional. A política nacional de educação especial inclusiva dispensa laudo para matrícula e apoio; ver [Brasil de Fato](https://www.brasildefato.com.br/2025/10/24/decreto-que-dispensa-laudo-medico-para-inclusao-nas-escolas-elimina-barreira-historica-diz-pedagoga/) e [MEC](https://www.gov.br/mec/pt-br/assuntos/noticias/2026/dezembro/conheca-as-acoes-do-mec-para-garantir-educacao-inclusiva). Numeração e texto legais devem ser conferidos nas fontes oficiais.
2. **Adaptar o acesso, não rebaixar o currículo.** Toda adaptação é de *acesso* (mesma habilidade avaliada, outro formato) ou *curricular* (muda o que se avalia). A ferramenta avisa quando uma mudança altera o que a questão mede.
3. **Toda regra tem fonte.** Nenhuma adaptação entra sem referência e nível de evidência (ver `docs/evidence/POLITICA.md`). O embasamento mostrado vem dos dados do repositório, nunca da IA.
4. **Sem estilos de aprendizagem.** Classificar alunos como visuais, auditivos ou cinestésicos para escolher o formato não tem respaldo em evidência e fica fora da ferramenta.
5. **Professor no circuito.** Nada é aplicado sem revisão e aprovação docente.
6. **Privacidade.** Dados de saúde são sensíveis (LGPD). Dados de alunos não ficam neste repositório.

## Três eixos de adaptação

- **Acessibilidade:** remover obstáculos sem reduzir o conteúdo.
- **Instrução (andaimes):** exemplos resolvidos, etapas explícitas, prática com feedback.
- **Engajamento:** exemplos ligados aos interesses do aluno.

Somam-se verificações técnicas do arquivo (títulos, ordem de leitura, texto alternativo, tabelas, tamanho de fonte), em `data/regras-arquivo.yaml`.

## Fundamentos

- Base teórica por adaptação: [`docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md`](docs/evidence/BASE-TEORICA-POR-ADAPTACAO.md).
- Política de evidências e fontes: `docs/evidence/`.
- **Learn Your Way (Google Research):** reescrita por série e interesses, e múltiplas representações do mesmo conteúdo. [Google Research](https://research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai/) e [arXiv 2509.13348](https://arxiv.org/abs/2509.13348). O estudo randomizado relatado tem amostra pequena e comparador passivo; não prova eficácia em outros contextos.

## Limite honesto da evidência

Há evidência para **práticas pedagógicas específicas**. Não há, nas fontes levantadas, estudo que teste uma ferramenta de IA como esta, com adaptação por barreira, em alunos com TDAH, dislexia, TEA ou discalculia e com resultados de aprendizagem controlados. Essa validação é uma etapa do projeto (piloto com grupo controle e testes de retenção). Nenhuma fonte do levantamento atual foi lida na íntegra; ver a seção de limites da base teórica.

## Estrutura

```
AGENTES.md           instruções para agentes de código
/docs/especificacao  como vai funcionar; motor de sugestões
/docs/evidence       política de evidências, fontes, base teórica
/docs/normas         normas
/docs/design         decisões de projeto e interface
/docs/arquitetura    hospedagem e integrações
/data                rules.yaml, teorias.yaml, regras-arquivo.yaml, normas.yaml
/modelo              esquema do material, leitores de PDF e PPTX, validador, testes
/ferramentas         verificação de consistência dos dados
/prototipo           maquete da interface (HTML estático)
```

## Próximos passos

Ver o plano M0 a M6 em [`AGENTES.md`](AGENTES.md).
