---
layout: default
title: "Fundações profundas: esforços e capacidade de carga"
permalink: /notas/fundacoes/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Aplicações</p>
<p class="kicker">Nota 13</p>

# Fundações profundas: esforços e capacidade de carga

<p class="lead">Equilíbrio de grupos de estacas, resistência geotécnica e verificações.</p>

## Do pilar ao solo

As fundações transmitem ações da superestrutura ao terreno. Em estacas, a resistência axial geotécnica mobilizada pode ser representada, em um modelo simplificado, pelas parcelas de ponta e atrito lateral:

<div class="formula" markdown="0">$$R=R_p+R_l.$$</div>

A resistência depende do perfil geotécnico, do processo executivo, da geometria, do método de avaliação e do comportamento do solo. Resistência geotécnica e resistência estrutural da estaca são verificações distintas.

## Exemplo — distribuição axial por equilíbrio

Um bloco idealizado como rígido apoia-se em duas estacas de igual rigidez, afastadas de 2 m, nas posições x = −1 m e x = +1 m. A força vertical compressiva é N = 400 kN e o momento aplicado é M = 100 kN·m, adotado positivo quando aumenta a compressão na estaca de x positivo.

<div class="formula" markdown="0">$$N_1+N_2=400,\qquad -N_1+N_2=100.$$</div>

<div class="formula" markdown="0">$$N_1=150\ \mathrm{kN},\qquad N_2=250\ \mathrm{kN}.$$</div>

Mesmo com força vertical média de 200 kN, o momento produz solicitação diferente em cada elemento.

Para um grupo simétrico em torno de um eixo principal, estacas de rigidez axial igual e bloco rígido, a distribuição idealizada associada a um único momento pode ser escrita como:

<div class="formula" markdown="0">$$N_i=\frac{N}{n}+\frac{Mx_i}{\sum_j x_j^2}.$$</div>

## Roteiro de análise

Conferir combinações de ações, cotas de implantação, sondagens, critérios de capacidade, esforços horizontais, momentos, recalques e efeito de grupo. As hipóteses do modelo estrutural e geotécnico precisam ser compatíveis.

## Leitura complementar

Velloso e Lopes, *Fundações*; ABNT NBR 6122, na edição aplicável.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/pontes/' | relative_url }}">← Pontes: caminho de cargas e envoltórias</a><a href="{{ '/notas/' | relative_url }}">Índice →</a></nav>
