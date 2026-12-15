---
layout: default
title: Método dos deslocamentos e elemento de pórtico
permalink: /notas/metodo-deslocamentos/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Análise estrutural</p>
<p class="kicker">Nota 07</p>

# Método dos deslocamentos e elemento de pórtico

<p class="lead">Graus de liberdade, rigidez local e transformação de coordenadas.</p>

## Formulação

No método dos deslocamentos, as incógnitas principais são deslocamentos e rotações. Em um pórtico plano, cada nó possui até três graus de liberdade: u, v e θ.

Para uma barra prismática, linear elástica, orientada no eixo local x, com vetor de graus de liberdade [u₁,v₁,θ₁,u₂,v₂,θ₂], a matriz de rigidez local de Euler–Bernoulli é:

<div class="formula" markdown="0">$$\mathbf{k}_e=\begin{bmatrix}
a&0&0&-a&0&0\\
0&b&c&0&-b&c\\
0&c&d&0&-c&e\\
-a&0&0&a&0&0\\
0&-b&-c&0&b&-c\\
0&c&e&0&-c&d
\end{bmatrix}$$</div>

<div class="formula" markdown="0">$$a=\frac{EA}{L},\quad b=\frac{12EI}{L^3},\quad c=\frac{6EI}{L^2},\quad d=\frac{4EI}{L},\quad e=\frac{2EI}{L}.$$</div>

Essa expressão adota v local positivo para cima e θ positivo anti-horário.

Se a transformação T leva deslocamentos globais a locais:

<div class="formula" markdown="0">$$\mathbf{u}_l=\mathbf{T}\mathbf{u}_g,\qquad \mathbf{k}_g=\mathbf{T}^{\mathsf T}\mathbf{k}_e\mathbf{T}.$$</div>

## Exemplo — barra axial

Uma barra de aço ideal, E = 200 000 MPa, A = 1 000 mm², L = 2 000 mm, tem um extremo fixo e recebe 20 kN de tração no outro.

<div class="formula" markdown="0">$$k=\frac{EA}{L}=100\,000\ \mathrm{N/mm},\qquad u=\frac{20\,000}{100\,000}=0{,}20\ \mathrm{mm}.$$</div>

A reação axial no extremo fixo é −20 kN. Esse problema é um teste elementar útil para verificar a implementação da parcela axial de um elemento.

## Verificação computacional

A matriz de rigidez elástica deve ser simétrica; uma matriz global reduzida singular pode indicar mecanismos, vínculos insuficientes ou graus de liberdade desconectados. Uma análise confiável exige verificar equilíbrio residual e condições de contorno, além de comparar exemplos simples.

## Continuação

[Formulação matricial da análise estrutural](/notas/analise-matricial/).

## Leitura complementar

Martha, *Análise de Estruturas: Conceitos e Métodos Básicos*; McGuire, Gallagher e Ziemian, *Matrix Structural Analysis*.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/metodo-das-forcas/' | relative_url }}">← Hiperestaticidade e método das forças</a><a href="{{ '/notas/linhas-influencia/' | relative_url }}">Linhas de influência e cargas móveis →</a></nav>
