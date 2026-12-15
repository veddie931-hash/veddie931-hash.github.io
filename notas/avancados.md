---
layout: default
title: "Leituras avançadas em estruturas"
permalink: /notas/avancados/
lang: pt-BR
note: true
---

# Leituras avançadas em estruturas

## Dinâmica estrutural

Para um sistema de um grau de liberdade, a equação de movimento é:

<div class="formula" markdown="0">$$m\ddot{u}+c\dot{u}+ku=p(t).$$</div>

Em vibração livre não amortecida, a frequência natural é a raiz de k/m. Para m=200 kg e k=80 000 N/m, ω=20 rad/s e f≈3,18 Hz. Em sistemas com múltiplos graus de liberdade, modos naturais são determinados pelo problema de autovalores Kφ=ω²Mφ.

## Método dos elementos finitos

A ideia central é aproximar o campo desconhecido com funções de interpolação. Na elasticidade linear, a matriz elementar pode ser escrita como:

<div class="formula" markdown="0">$$K_e=\int_{\Omega_e}B^\mathsf{T}DB\,d\Omega.$$</div>

B relaciona deslocamentos nodais a deformações; D representa o modelo constitutivo. A discretização precisa ser verificada por convergência de malha, equilíbrio e comparação com soluções de referência.

## Placas, cascas e instabilidade

Placas apresentam comportamento predominantemente bidimensional; cascas associam geometria curva a esforços de membrana e flexão. Em problemas de instabilidade, a geometria deformada e as imperfeições podem modificar o equilíbrio e o modo crítico.

## Referências

- [Notas de elementos finitos e análise matricial — Luiz Fernando Martha](https://web.tecgraf.puc-rio.br/~lfm/).
- [MIT OpenCourseWare — Solid Mechanics](https://ocw.mit.edu/courses/1-050-solid-mechanics-fall-2004/).

[Voltar ao caderno](/notas/).
