---
layout: default
title: "Esforços internos: N, V e M"
permalink: /notas/esforcos-internos/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Fundamentos</p>
<p class="kicker">Nota 03</p>

# Esforços internos: N, V e M

<p class="lead">Relações diferenciais, saltos e construção de diagramas.</p>

## Método das seções

Ao cortar uma barra, os esforços internos são determinados por equilíbrio de uma das partes. No plano, as resultantes usuais são força normal N, força cortante V e momento fletor M.

Adotando x crescente da esquerda para a direita, carga distribuída q positiva para baixo e momento positivo de flexão sagente:

<div class="formula" markdown="0">$$\frac{dV}{dx}=-q(x),\qquad \frac{dM}{dx}=V(x).$$</div>

Uma força concentrada descendente produz salto negativo em V. Um momento concentrado produz uma descontinuidade em M, com sinal definido pela convenção adotada. Em trecho descarregado, V é constante e M varia linearmente.

## Exemplo — carregamento uniforme

Viga biapoiada, L = 6 m e q = 10 kN/m em todo o vão.

<div class="formula" markdown="0">$$R_A=R_B=\frac{qL}{2}=30\ \mathrm{kN}.$$</div>

Para 0 ≤ x ≤ 6 m:

<div class="formula" markdown="0">$$V(x)=30-10x,\qquad M(x)=30x-5x^2.$$</div>

O máximo de M ocorre onde V = 0, isto é, em x = 3 m:

<div class="formula" markdown="0">$$M_{\max}=45\ \mathrm{kN\,m}.$$</div>

<figure class="diagram"><svg viewBox="0 0 520 240" role="img" aria-label="Diagrama cortante linear e diagrama de momento parabólico"><g stroke="currentColor" fill="none" stroke-width="1.3"><path d="M50 65H470 M50 190H470"/><path d="M50 30L470 100" stroke-width="2"/><path d="M50 190Q260 70 470 190" stroke-width="2"/></g><g fill="currentColor" font-size="13"><text x="5" y="68">V</text><text x="5" y="193">M</text><text x="55" y="22">+30</text><text x="435" y="115">−30</text><text x="245" y="122">45</text><text x="45" y="210">0</text><text x="460" y="210">6 m</text></g></svg><figcaption>Figura 1 — Diagramas com ordenadas positivas para cima; V em kN e M em kN·m.</figcaption></figure>

## Verificação

A variação de V ao longo do vão é −60 kN, igual à resultante negativa do carregamento distribuído. A integral de V em todo o vão é zero, coerente com M nulo nas duas extremidades.

## Exercício

Para a mesma viga, troque a carga uniforme por uma força de 60 kN no centro. As reações permanecem 30 kN, mas o momento máximo passa a 90 kN·m. A posição da carga altera a distribuição dos esforços.

## Leitura complementar

Hibbeler, *Structural Analysis*; Gere e Goodno, *Mechanics of Materials*.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/estatica/' | relative_url }}">← Equilíbrio, vínculos e estabilidade</a><a href="{{ '/notas/resistencia-materiais/' | relative_url }}">Tensões, deformações e propriedades de seção →</a></nav>
