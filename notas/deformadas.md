---
layout: default
title: Linha elástica e deslocamentos
permalink: /notas/deformadas/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Fundamentos</p>
<p class="kicker">Nota 05</p>

# Linha elástica e deslocamentos

<p class="lead">Curvatura, condições de contorno e rigidez à flexão.</p>

## Equação da linha elástica

Sob pequenas rotações, material elástico linear e hipóteses de Euler–Bernoulli, com deslocamento v positivo para cima e momento sagente positivo:

<div class="formula" markdown="0">$$EI\,v''(x)=M(x).$$</div>

Para EI constante, a combinação com o equilíbrio resulta em EI v'''' = −q, se q for positivo para baixo.

Em um engaste, v e v' são prescritos (usualmente zero). Em apoios simples sem recalque, v = 0; a rotação não é necessariamente nula.

## Exemplo — viga biapoiada sob carga uniforme

Considere L = 4 m, q = 5 kN/m e EI = 20 000 kN·m². O momento é qx(L−x)/2. Integrações sucessivas, com v(0) = v(L) = 0, dão:

<div class="formula" markdown="0">$$v(x)=\frac{q}{24EI}(2Lx^3-x^4-L^3x).$$</div>

No meio do vão:

<div class="formula" markdown="0">$$v(L/2)=-\frac{5qL^4}{384EI}=-0{,}0008333\ \mathrm{m}.$$</div>

A flecha descendente tem módulo de 0,833 mm.

## Trabalho virtual

Para estruturas elásticas, a contribuição de flexão ao deslocamento associado a uma carga virtual unitária é:

<div class="formula" markdown="0">$$\delta=\int_0^L\frac{M(x)m(x)}{EI(x)}\,dx.$$</div>

M é o momento devido ao carregamento real e m o momento devido à carga virtual unitária. Dependendo do modelo, somam-se contribuições axial, cisalhante e torsional.

## Leitura complementar

Hibbeler, *Structural Analysis*; Gere e Goodno, *Mechanics of Materials*.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/resistencia-materiais/' | relative_url }}">← Tensões, deformações e propriedades de seção</a><a href="{{ '/notas/metodo-das-forcas/' | relative_url }}">Hiperestaticidade e método das forças →</a></nav>
