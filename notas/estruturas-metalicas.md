---
layout: default
title: "Estruturas metálicas: instabilidade e flambagem"
permalink: /notas/estruturas-metalicas/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Materiais e dimensionamento</p>
<p class="kicker">Nota 11</p>

# Estruturas metálicas: instabilidade e flambagem

<p class="lead">Carga crítica de Euler, esbeltez e hipóteses de estabilidade.</p>

## Flambagem elástica

Uma barra comprimida pode perder estabilidade antes de atingir sua resistência material. Para uma coluna ideal, inicialmente reta, prismática, elástica e comprimida por carga centrada:

<div class="formula" markdown="0">$$N_{\mathrm{cr}}=\frac{\pi^2EI}{(KL)^2}.$$</div>

K é o fator de comprimento efetivo associado às condições de extremidade no modelo ideal. Para a coluna biarticulada, K = 1. O raio de giração é i = √(I/A), e a esbeltez geométrica é KL/i.

<div class="formula" markdown="0">$$\sigma_{\mathrm{cr}}=\frac{\pi^2 E}{(KL/i)^2}.$$</div>

## Exemplo

Coluna biarticulada com E = 200 GPa, I = 8 × 10⁻⁶ m⁴ em torno do eixo de menor rigidez, L = 3 m.

<div class="formula" markdown="0">$$N_{\mathrm{cr}}=\frac{\pi^2(200\times10^9)(8\times10^{-6})}{3^2}\approx 1{,}755\times10^6\ \mathrm{N}.$$</div>

A carga crítica ideal é aproximadamente 1 755 kN. Se o comprimento duplicar, mantendo as demais condições, a carga crítica passa a um quarto do valor inicial.

## Limitações físicas

A fórmula de Euler não é a resistência de cálculo de um perfil metálico real. Imperfeições geométricas, tensões residuais, escoamento, flambagem local, modos flexo-torcionais, vínculos reais e efeitos de segunda ordem podem controlar a resistência.

## Leitura complementar

Timoshenko e Gere, *Theory of Elastic Stability*; Pfeil e Pfeil, *Estruturas de Aço*; ABNT NBR 8800, na edição aplicável.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/concreto-protendido/' | relative_url }}">← Concreto protendido: força, excentricidade e tensões</a><a href="{{ '/notas/pontes/' | relative_url }}">Pontes: caminho de cargas e envoltórias →</a></nav>
