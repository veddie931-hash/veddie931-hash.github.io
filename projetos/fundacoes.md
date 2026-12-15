---
layout: default
title: "Integração computacional de verificações geotécnicas"
permalink: /projetos/fundacoes/
lang: pt-BR
note: true
---

<p class="overline">Engenharia computacional · Geotecnia e fundações</p>

# Integração de dados e verificações de fundações

Estudo de uma arquitetura de cálculo que conecta carregamentos estruturais, geometria de fundações, perfis geotécnicos e critérios de verificação. O procedimento organiza dados e resultados para permitir revisão independente, comparação entre alternativas e rastreabilidade de hipóteses.

<div class="pipeline"><div>01<br><strong>Ações</strong><small>Forças, momentos e combinações</small></div><div>02<br><strong>Geometria</strong><small>Coordenadas, cotas e vínculos</small></div><div>03<br><strong>Terreno</strong><small>Perfil, sondagens e parâmetros</small></div><div>04<br><strong>Verificação</strong><small>Capacidade, envoltórias e auditoria</small></div></div>

## Organização dos dados

Cada pilar é identificado por uma chave única. Os esforços são registrados por combinação, com unidades e convenção de sinais explícitas. A posição e cota de implantação permitem associar as sondagens ao elemento de fundação. A seleção do tipo e diâmetro de estaca determina o conjunto de parâmetros a utilizar na avaliação geotécnica.

## Algoritmo de verificação

1. Validar unidades, chaves, coordenadas e cotas.
2. Calcular reações para cada combinação de esforços, respeitando as hipóteses do bloco.
3. Construir curvas de resistência em função da profundidade, separando parcelas de ponta e lateral.
4. Identificar o comprimento que satisfaz a solicitação para cada posição, sem extrapolação indevida do perfil.
5. Registrar a combinação crítica, a resistência correspondente e o índice de utilização.
6. Separar verificações geotécnicas, estruturais, deformacionais e de exequibilidade.

## Caso de teste independente

| Elemento | Solicitação crítica (kN) | Resistência compatível (kN) | Utilização |
|---|---:|---:|---:|
| E1 | 325 | 465 | 0,70 |
| E2 | 275 | 465 | 0,59 |
| E3 | 175 | 465 | 0,38 |
| E4 | 225 | 465 | 0,48 |

Os valores são do exemplo hipotético de [capacidade axial e distribuição de esforços](/notas/capacidade-estacas/). Os índices abaixo de um indicam atendimento apenas ao critério axial adotado no exemplo, não a todas as verificações de projeto.

## Generalização geométrica

A mesma arquitetura de cálculo pode receber uma base poligonal por coordenadas, calcular propriedades de área e tensões de contato e sinalizar perda de contato. O modelo de [sapatas poligonais](/notas/sapatas-poligonais/) apresenta a formulação e um exemplo de equilíbrio.

O controle de consistência é parte do cálculo: a soma das reações, a recuperação dos momentos, os limites do perfil e a distinção entre valores característicos e de cálculo devem ser verificáveis.

[Estudos de geotecnia e fundações](/notas/#fundacoes) · [Projetos computacionais](/projetos/).
