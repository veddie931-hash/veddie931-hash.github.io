---
layout: default
title: Tensões, deformações e propriedades de seção
permalink: /notas/resistencia-materiais/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Fundamentos</p>
<p class="kicker">Nota 04</p>

# Tensões, deformações e propriedades de seção

<p class="lead">Tração, compressão, flexão, cisalhamento e inércia.</p>

## Relações constitutivas

Em regime elástico linear uniaxial, a lei de Hooke relaciona tensão normal e deformação específica:

<div class="formula" markdown="0">$$\sigma=E\varepsilon.$$</div>

Para uma barra prismática submetida a força normal centrada, a tensão média é N/A. Se N, E e A forem constantes, o alongamento é:

<div class="formula" markdown="0">$$\Delta L=\frac{NL}{EA}.$$</div>

## Flexão de vigas

Na hipótese de Euler–Bernoulli, as seções planas permanecem planas e normais ao eixo deformado. Para uma seção homogênea, com eixos principais e flexão em torno de um deles:

<div class="formula" markdown="0">$$\sigma_x(y)=\frac{N}{A}-\frac{My}{I}.$$</div>

Aqui y é medido positivamente para o lado superior da seção, e M positivo comprime esse lado. O módulo resistente elástico é W = I/c, sendo c a distância à fibra extrema considerada.

Para uma seção retangular de largura b e altura h:

<div class="formula" markdown="0">$$A=bh,\quad I=\frac{bh^3}{12},\quad W=\frac{bh^2}{6}.$$</div>

Na teoria elementar do cisalhamento em vigas prismáticas:

<div class="formula" markdown="0">$$\tau=\frac{VQ}{It}.$$</div>

Q é o momento estático da parte da seção acima ou abaixo do ponto considerado, e t é a largura local. Na seção retangular, a tensão cisalhante máxima vale 1,5V/A.

## Exemplo — seção retangular homogênea

b = 200 mm, h = 400 mm, momento M = 40 kN·m e força normal nula.

<div class="formula" markdown="0">$$I=1{,}0667\times 10^9\ \mathrm{mm^4},\qquad W=5{,}3333\times10^6\ \mathrm{mm^3}.$$</div>

<div class="formula" markdown="0">$$|\sigma_{\max}|=\frac{40\times10^6}{5{,}3333\times10^6}=7{,}5\ \mathrm{MPa}.$$</div>

O resultado representa a tensão elástica de uma seção homogênea, não o dimensionamento de concreto armado fissurado.

## Leitura complementar

Gere e Goodno, *Mechanics of Materials*; Timoshenko e Gere, *Mechanics of Materials*.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/esforcos-internos/' | relative_url }}">← Esforços internos: N, V e M</a><a href="{{ '/notas/deformadas/' | relative_url }}">Linha elástica e deslocamentos →</a></nav>
