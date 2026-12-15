---
layout: default
title: "Transmissão de energia: potência, perdas e redes"
permalink: /notas/transmissao-energia/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Energia</p>

# Transmissão de energia: potência, perdas e redes

## 1. Geração, transmissão e distribuição

O sistema elétrico conecta fontes de geração, redes de transporte, subestações e consumidores. Transformadores permitem elevar a tensão para transporte e reduzi-la na distribuição. A definição da tensão envolve perdas, isolamento, distâncias, equipamentos, confiabilidade e custo.

## 2. Potência trifásica

Em regime senoidal equilibrado, com tensão eficaz entre fases V_LL e corrente eficaz de linha I:

<div class="formula" markdown="0">$$P=\sqrt3 V_{LL} I\cos\varphi,\quad Q=\sqrt3 V_{LL} I\sin\varphi,\quad S=\sqrt{P^2+Q^2}.$$</div>

P é potência ativa (W), Q reativa (var) e S aparente (VA). Para uma linha com resistência R por fase, a perda Joule é

<div class="formula" markdown="0">$$P_{\mathrm{perda}}=3I^2R.$$</div>

## 3. Exemplo de comparação

Considere transmissão de P=30 MW, fator de potência 0,95 e resistência de 5 Ω por fase. Compare tensões de 69 e 138 kV, mantendo os demais parâmetros exclusivamente para isolar o efeito da tensão.

| Tensão (kV) | Corrente (A) | Perda Joule (kW) |
|---:|---:|---:|
| 69 | 264,2 | 1047 |
| 138 | 132,1 | 262 |

Dobrar a tensão reduz a corrente à metade e a perda resistiva a um quarto. A comparação não inclui reatância, potência reativa ao longo da linha, corona, perdas dos transformadores ou custo do isolamento; não basta para selecionar a tensão de um empreendimento.

## 4. Infraestrutura física

Condutores devem combinar baixa resistência elétrica, capacidade mecânica, durabilidade e viabilidade econômica. Torres, isoladores, cabos e fundações compõem um sistema eletromecânico. As ações de vento, peso próprio, tração de cabos e condições do terreno conectam o projeto elétrico à engenharia estrutural e geotécnica.

## 5. Planejamento e operação

O balanço de potência deve satisfazer geração, demanda e perdas. Frequência, tensão, contingências e limites de equipamentos condicionam a operação. Em um sistema interligado, conhecer a topologia não basta para determinar fluxos: é necessário resolver o estado da rede sob condições específicas.

## 6. Energia e armazenamento

Uma instalação de potência constante de 2 MW durante 3 h entrega 6 MWh. Uma unidade de armazenamento com eficiência de ciclo de 85% precisa receber cerca de 7,06 MWh para entregar essa energia, sob a hipótese de eficiência global constante. Potência nominal (MW) e capacidade energética (MWh) são especificações distintas.

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
