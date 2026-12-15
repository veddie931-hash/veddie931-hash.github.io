---
layout: default
title: Linhas de influência e cargas móveis
permalink: /notas/linhas-influencia/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Análise estrutural</p>
<p class="kicker">Nota 08</p>

# Linhas de influência e cargas móveis

<p class="lead">Ordenadas de reação, cortante, momento e efeitos de trens-tipo.</p>

## Definição

Uma linha de influência fornece o valor de uma grandeza em uma seção fixa da estrutura em função da posição de uma força móvel unitária. Diferentemente de um diagrama de esforços, a seção observada é fixa e a carga se move.

Para uma viga biapoiada de comprimento L e carga unitária na posição z:

<div class="formula" markdown="0">$$\eta_{R_A}(z)=\frac{L-z}{L},\qquad \eta_{R_B}(z)=\frac{z}{L}.$$</div>

Para momento em uma seção de abscissa a:

<div class="formula" markdown="0">$$\eta_M(z)=
\begin{cases}
z(L-a)/L,&0\le z\le a,\\
a(L-z)/L,&a\le z\le L.
\end{cases}$$</div>

## Exemplo — momento em uma seção

Viga de 10 m, seção central a = 5 m. Duas forças móveis de 80 kN e 120 kN ocupam z = 3 m e z = 6 m, respectivamente.

<div class="formula" markdown="0">$$\eta_M(3)=1{,}5\ \mathrm{m},\qquad \eta_M(6)=2{,}0\ \mathrm{m}.$$</div>

<div class="formula" markdown="0">$$M=80(1{,}5)+120(2{,}0)=360\ \mathrm{kN\,m}.$$</div>

Esse valor corresponde a uma posição específica do conjunto, não necessariamente à posição crítica.

## Cargas distribuídas e envoltórias

Para uma carga distribuída q(z):

<div class="formula" markdown="0">$$S=\int q(z)\eta_S(z)\,dz.$$</div>

Para um conjunto de cargas discretas, somam-se os produtos força × ordenada. A envoltória é obtida deslocando o conjunto pelas posições admissíveis e identificando os valores extremos.

## Leitura complementar

Hibbeler, *Structural Analysis*; Martha, *Análise de Estruturas: Conceitos e Métodos Básicos*.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/metodo-deslocamentos/' | relative_url }}">← Método dos deslocamentos e elemento de pórtico</a><a href="{{ '/notas/concreto-armado/' | relative_url }}">Concreto armado: flexão e equilíbrio de seção →</a></nav>
