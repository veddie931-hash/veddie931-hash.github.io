---
layout: default
title: "Tensões efetivas e adensamento dos solos"
permalink: /notas/adensamento/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Geotecnia</p>

# Tensões efetivas e adensamento dos solos

## 1. Estado de tensões

A tensão vertical total resulta do peso das camadas e das ações superficiais. Em solo saturado, a tensão efetiva é a parcela que governa, em grande parte, a deformação e a resistência do esqueleto granular. Para condições hidrostáticas:

<div class="formula" markdown="0">$$\sigma_v(z)=\sum_i\gamma_i h_i,\qquad u=\gamma_w(z-z_{NA}),\qquad \sigma'_v=\sigma_v-u.$$</div>

A expressão de u vale abaixo do nível d'água (NA), sem excesso de poropressão. Acima dele, o tratamento de sucção depende das hipóteses do problema. Para uma camada saturada, o peso específico submerso é γ'=γsat−γw.

## 2. Exemplo de perfil estratificado

Considere o perfil hipotético abaixo, com nível d'água a 2 m, peso específico da água de 10 kN/m³ e ausência de sucção.

| Camada | Espessura (m) | Peso específico (kN/m³) |
|---|---:|---:|
| Areia acima do NA | 2 | 18 |
| Argila saturada | 4 | 19 |
| Areia saturada | 3 | 20 |

<figure class="diagram"><svg viewBox="0 0 520 270" role="img" aria-label="Perfil de solos estratificados e nível d'água"><rect x="60" y="25" width="170" height="48" fill="#d8c6a3"/><rect x="60" y="73" width="170" height="96" fill="#b6b5a2"/><rect x="60" y="169" width="170" height="72" fill="#cbb996"/><g fill="currentColor" font-size="13"><text x="82" y="52">Areia · 18 kN/m³</text><text x="82" y="123">Argila · 19 kN/m³</text><text x="82" y="210">Areia · 20 kN/m³</text><text x="24" y="30">0 m</text><text x="24" y="77">2 m</text><text x="24" y="172">6 m</text><text x="24" y="245">9 m</text><text x="262" y="70">NA</text><text x="270" y="20">σ′v (kPa)</text><text x="287" y="77">36</text><text x="340" y="172">72</text><text x="393" y="245">102</text></g><path d="M50 73H260" stroke="#496d72" stroke-width="2" stroke-dasharray="5 4"/><path d="M270 25V241M270 25L324 73L378 169L423 241" stroke="#465b49" stroke-width="2" fill="none"/></svg><figcaption>Perfil hipotético. O diagrama à direita indica o crescimento da tensão efetiva com a profundidade.</figcaption></figure>

No centro da argila (z=4 m), σv=18×2+19×2=74 kPa; u=10×2=20 kPa. Logo σ′v=54 kPa. Na base da argila, σ′v=72 kPa.

## 3. Compressibilidade e história de tensões

A curva e × log σ′ de um ensaio edométrico permite estimar a tensão de pré-adensamento σ′p, o índice de compressão Cc e o índice de recompressão Cr. A razão de sobreadensamento é OCR=σ′p/σ′0.

Quando a tensão final ultrapassa σ′p, o recalque primário unidimensional é calculado por parcelas:

<div class="formula" markdown="0">$$s=\frac{H}{1+e_0}\left[C_r\log_{10}\frac{\sigma'_p}{\sigma'_0}+C_c\log_{10}\frac{\sigma'_f}{\sigma'_p}\right].$$</div>

Se a tensão final permanecer abaixo de σ′p, utiliza-se somente o ramo de recompressão. Para solo normalmente adensado, utiliza-se o ramo de compressão virgem desde σ′0.

### Exemplo

Adote H=4 m, e₀=0,90, σ′0=54 kPa, σ′p=90 kPa, σ′f=120 kPa, Cr=0,05 e Cc=0,30. O OCR inicial é 1,67. As parcelas de recompressão e compressão virgem resultam aproximadamente em 23,4 mm e 78,9 mm, respectivamente. O recalque primário é 102 mm. Os valores pressupõem tensões representativas constantes na camada; uma integração por subcamadas é indicada se a distribuição variar sensivelmente.

## 4. Evolução temporal

Na teoria unidimensional de adensamento:

<div class="formula" markdown="0">$$T_v=\frac{c_v t}{H_d^2}.$$</div>

H_d é o maior caminho de drenagem. Para a camada de 4 m, dupla drenagem implica H_d=2 m. Com c_v=2×10⁻⁷ m²/s, o tempo aproximado para 50% do adensamento (T_v=0,197) é 3,94×10⁶ s, ou 45,6 dias. Se houver drenagem por apenas uma face, o tempo quadruplica.

## 5. Interpretação de projeto

Recalque total, diferencial e velocidade de deformação são verificações distintas. O SPT auxilia a caracterização do perfil, mas não substitui ensaios de compressibilidade. O comportamento previsto depende do nível d'água, história de tensões, sequência executiva e distribuição das ações.

## Leitura complementar

Consolidação unidimensional, ensaio edométrico, métodos de Casagrande e Taylor, e resistência efetiva dos solos. Os números deste capítulo são exemplos didáticos independentes.

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
