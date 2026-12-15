---
layout: default
title: "Cisalhamento em concreto armado: analogia de treliça"
permalink: /notas/cisalhamento-concreto/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Estruturas</p>

# Cisalhamento em concreto armado: analogia de treliça

## 1. Mecanismo resistente

Com a fissuração inclinada da alma de uma viga, parte do fluxo de forças é representada por diagonais comprimidas de concreto e por armaduras transversais tracionadas. A analogia de treliça idealiza esse comportamento com banzos longitudinalmente comprimidos e tracionados e diagonais entre eles. Outros mecanismos de transferência, como engrenamento dos agregados e efeito de pino da armadura, podem contribuir para a resistência.

## 2. Equilíbrio da treliça

Para estribos verticais, biela com inclinação θ em relação ao eixo longitudinal, braço de alavanca z e tensão efetiva de cálculo do aço f_swd, a parcela resistente dos estribos é

<div class="formula" markdown="0">$$V_{sw}=\frac{A_{sw}}s\,z f_{swd}\cot\theta.$$</div>

A_sw é a soma das áreas das pernas efetivas de um estribo e s seu espaçamento longitudinal. A expressão resulta do equilíbrio de uma região cuja projeção horizontal é z cotθ. Não representa isoladamente toda a resistência ao cisalhamento.

## 3. Exemplo de cálculo

Adote z=450 mm, θ=45°, f_swd=435 MPa e V_sw=120 kN, como parcela previamente definida para a armadura transversal. A área por unidade de comprimento é 120000/(450×435)=0,613 mm²/mm, ou 6,13 cm²/m.

Um estribo com duas pernas de 8 mm oferece área de 100,53 mm². O espaçamento obtido apenas por equilíbrio é 164 mm. Com s=150 mm, a parcela resistente calculada pelo modelo é 131,2 kN.

## 4. Verificações independentes

A parcela resistente do concreto e o limite de compressão diagonal devem ser avaliados com um modelo normativo coerente. Também são necessárias armadura transversal mínima, espaçamentos máximos, ancoragem, geometria da seção, interação com torção e detalhes das regiões de apoio.

Aumentar a armadura transversal não resolve necessariamente um problema de esmagamento das bielas. O exemplo apresenta somente o equilíbrio da treliça, e não um dimensionamento executivo completo.

[Flexão em concreto armado](/notas/concreto-armado/) · [Blocos sobre estacas](/notas/blocos-estacas/).

[Voltar aos estudos](/notas/).
