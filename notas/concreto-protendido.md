---
layout: default
title: "Concreto protendido: força, excentricidade e tensões"
permalink: /notas/concreto-protendido/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Materiais e dimensionamento</p>
<p class="kicker">Nota 10</p>

# Concreto protendido: força, excentricidade e tensões

<p class="lead">Protensão centrada e excêntrica, perdas e estados-limites.</p>

## Protensão como solicitação de seção

A introdução de uma força de compressão pode reduzir tensões de tração produzidas pelos carregamentos. Quando a linha de ação da protensão é excêntrica, há também um momento de protensão.

Adotando tensão de tração positiva, P positivo como módulo da compressão, e positivo para excentricidade abaixo do centroide, e M positivo sagente, para seção homogênea não fissurada e y positivo para cima:

<div class="formula" markdown="0">$$\sigma(y)=-\frac{P}{A}-\frac{(M-Pe)y}{I}.$$</div>

Para a borda inferior, y = −c_i; para a borda superior, y = c_s.

## Exemplo — tensões nas bordas

Seção retangular b = 0,30 m, h = 0,60 m. P = 400 kN, e = 0,15 m e M = 80 kN·m.

<div class="formula" markdown="0">$$A=0{,}18\ \mathrm{m^2},\quad I=0{,}0054\ \mathrm{m^4},\quad W=0{,}018\ \mathrm{m^3}.$$</div>

O momento líquido sagente é 80 − 400 × 0,15 = 20 kN·m.

<div class="formula" markdown="0">$$\sigma_s=-\frac{400}{0{,}18}-\frac{20}{0{,}018}=-3333{,}3\ \mathrm{kPa}.$$</div>

<div class="formula" markdown="0">$$\sigma_i=-\frac{400}{0{,}18}+\frac{20}{0{,}018}=-1111{,}1\ \mathrm{kPa}.$$</div>

Ambas as bordas estão comprimidas neste modelo elástico simplificado.

## Estados de análise

As tensões devem ser estudadas nas etapas de aplicação da protensão, transferência e serviço, considerando as forças efetivas em cada etapa. Perdas imediatas e progressivas alteram P ao longo do tempo.

No estado-limite último, é necessário formular equilíbrio e compatibilidade considerando concreto, armadura ativa e armaduras passivas, inclusive a pré-deformação do aço de protensão. A análise elástica anterior não substitui essa verificação.

## Leitura complementar

Hanai, *Fundamentos do Concreto Protendido*; ABNT NBR 6118, na edição aplicável.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/concreto-armado/' | relative_url }}">← Concreto armado: flexão e equilíbrio de seção</a><a href="{{ '/notas/estruturas-metalicas/' | relative_url }}">Estruturas metálicas: instabilidade e flambagem →</a></nav>
