---
layout: default
title: Hiperestaticidade e método das forças
permalink: /notas/metodo-das-forcas/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Análise estrutural</p>
<p class="kicker">Nota 06</p>

# Hiperestaticidade e método das forças

<p class="lead">Redundantes, estrutura principal e equações de compatibilidade.</p>

## Princípio do método

O método das forças toma como incógnitas os esforços redundantes. Escolhe-se uma estrutura principal estável e estaticamente determinada, obtida mediante liberação de vínculos. A compatibilidade dos deslocamentos nos vínculos liberados determina os redundantes.

Para uma redundante X, a equação linear é:

<div class="formula" markdown="0">$$\delta_{10}+f_{11}X=\Delta_1.$$</div>

O deslocamento δ₁₀ provém das ações externas; f_{11} é o deslocamento na direção da redundante devido a uma força unitária aplicada nessa direção; Δ₁ é o deslocamento prescrito.

## Exemplo — viga engastada e escorada

Viga de comprimento L = 4 m, EI constante, engastada em A e apoiada verticalmente em B, sob q = 8 kN/m. Libera-se o apoio B e considera-se a reação X positiva para cima.

No balanço correspondente:

<div class="formula" markdown="0">$$\delta_{10}=-\frac{qL^4}{8EI},\qquad f_{11}=\frac{L^3}{3EI}.$$</div>

Como não há recalque:

<div class="formula" markdown="0">$$X=\frac{3qL}{8}=12\ \mathrm{kN}.$$</div>

Logo R_A = 32 − 12 = 20 kN. Pelo equilíbrio de momentos, a reação de momento no engaste tem módulo 16 kN·m (sentido anti-horário); o momento interno junto ao engaste é −16 kN·m na convenção sagente.

## Verificação

A estrutura final deve satisfazer simultaneamente equilíbrio estático e compatibilidade. Apenas calcular reações a partir de três equações não é suficiente para a viga escorada.

## Leitura complementar

Hibbeler, *Structural Analysis*; Martha, *Análise de Estruturas: Conceitos e Métodos Básicos*.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/deformadas/' | relative_url }}">← Linha elástica e deslocamentos</a><a href="{{ '/notas/metodo-deslocamentos/' | relative_url }}">Método dos deslocamentos e elemento de pórtico →</a></nav>
