---
layout: default
title: "Concreto armado: flexão e equilíbrio de seção"
permalink: /notas/concreto-armado/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Materiais e dimensionamento</p>
<p class="kicker">Nota 09</p>

# Concreto armado: flexão e equilíbrio de seção

<p class="lead">Compatibilidade, resultantes internas e braço de alavanca.</p>

## Comportamento à flexão

O concreto armado combina concreto, com resistência à compressão, e armaduras que resistem às solicitações de tração e também podem participar da resistência à compressão. A aderência permite representar a compatibilidade de deformações entre os materiais.

Em uma seção sob flexão simples, sem força axial e com armadura tracionada, o equilíbrio interno exige:

<div class="formula" markdown="0">$$C=T,\qquad M_R=Tz=Cz.$$</div>

C e T são as resultantes de compressão e tração; z é a distância entre suas linhas de ação.

Se forem adotadas seções planas e deformação máxima de compressão εc na fibra superior, para linha neutra à profundidade x e armadura a profundidade d:

<div class="formula" markdown="0">$$\varepsilon_s=\varepsilon_c\frac{d-x}{x}.$$</div>

A lei constitutiva permite relacionar deformações às tensões. No dimensionamento real, as propriedades de cálculo, limites de deformação, modelo de compressão e critérios de detalhamento dependem da norma aplicável.

## Exemplo — equilíbrio de resultantes

Admitindo, apenas para ilustrar o equilíbrio, uma resultante de tração T = 250 kN e braço de alavanca z = 0,45 m:

<div class="formula" markdown="0">$$M_R=250(0{,}45)=112{,}5\ \mathrm{kN\,m}.$$</div>

Se a tensão efetiva de tração adotada no exemplo for 400 MPa:

<div class="formula" markdown="0">$$A_s=\frac{250\,000}{400}=625\ \mathrm{mm^2}.$$</div>

Isso não constitui um dimensionamento completo: o braço z e a tensão da armadura devem ser obtidos de um modelo compatível, e os demais estados-limites devem ser verificados.

## Roteiro de estudo

1. Determinar solicitações de cálculo e geometria.
2. Formular compatibilidade de deformações e equilíbrio de forças e momentos.
3. Resolver a posição da linha neutra e a área de aço.
4. Verificar deformações, fissuração, cisalhamento, ancoragem e detalhamento segundo os critérios aplicáveis.

## Leitura complementar

Carvalho e Figueiredo Filho, *Cálculo e Detalhamento de Estruturas Usuais de Concreto Armado*; ABNT NBR 6118, na edição aplicável ao projeto.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/linhas-influencia/' | relative_url }}">← Linhas de influência e cargas móveis</a><a href="{{ '/notas/concreto-protendido/' | relative_url }}">Concreto protendido: força, excentricidade e tensões →</a></nav>
