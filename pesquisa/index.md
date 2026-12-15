---
layout: default
title: "Pesquisa"
permalink: /pesquisa/
lang: pt-BR
---

<p class="meta">Iniciação científica · PIBIC/CNPq · 2025–2026</p>

# Análise espacial e roteirização de operações de última milha

**Gabriel Batista de Lima Araújo** · Orientador: Prof. Dr. Luciano Aparecido Barbosa · FECFAU/UNICAMP.

## Pergunta de pesquisa

Como incorporar a distribuição espacial de roubo e furto de cargas às decisões de roteirização, de modo a avaliar o compromisso entre eficiência logística e exposição ao risco?

## Metodologia

A pesquisa empregou dados georreferenciados de ocorrências, rede viária do OpenStreetMap e ferramentas de SIG, com destaque para o QGIS. A densidade de Kernel (KDE) permitiu representar uma superfície contínua de concentração de ocorrências, posteriormente associada a segmentos viários. Foram estudadas penalizações lineares e exponenciais da velocidade atribuída às vias, criando diferentes cenários de impedância para o roteamento.

O esquema a seguir resume o fluxo: ocorrência → superfície de risco → associação à rede → custo de percurso → comparação de rotas. A penalização é um parâmetro de modelagem, não uma alteração real da velocidade regulamentada.

## Modelo ilustrativo

Em uma formulação genérica, pode-se representar a velocidade de cálculo por v(r)=v₀ exp(−αr), com risco adimensional r e parâmetro de aversão α≥0. O custo temporal de um segmento de comprimento L é L/v(r). O exemplo expressa o mecanismo de penalização, sem reproduzir os parâmetros exatos da pesquisa.

## Resultados e limites

Os resultados dos cenários analisados indicam que CT_EXP20 e CT_EXP50 apresentaram respostas espaciais consistentes, enquanto CT_EXP100 produziu ganho marginal reduzido frente ao CT_EXP50. A interpretação é baseada nos cenários experimentais e não demonstra redução causal de crimes reais. A comparação de alternativas precisa manter as condições de origem/destino e separar tempo estimado, extensão e exposição.

## Divulgação

Apresentação como autor/expositor no XXXIV Congresso de Iniciação Científica da Unicamp, de 21 a 23 de outubro de 2026, com o trabalho *Análise espacial e roteirização para mitigação do risco de roubo de cargas em operações de última milha*.

## Documentação e referências

- ARAÚJO, G. B. L. *Análise espacial e roteirização para mitigação do risco de roubo de cargas em operações de última milha*. Relatório de iniciação científica, FECFAU/UNICAMP, 2026.
- [QGIS](https://qgis.org/), [OpenStreetMap](https://www.openstreetmap.org/) e [Currículo Lattes](https://lattes.cnpq.br/8862434046998188).

O projeto de iniciação científica ocorreu entre setembro de 2025 e agosto de 2026.
