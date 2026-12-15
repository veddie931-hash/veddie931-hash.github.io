---
layout: default
title: "Mecânica: movimento, energia e oscilações"
permalink: /notas/dinamica-oscilacoes/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Física</p>

# Mecânica: movimento, energia e oscilações

## 1. Equações de movimento

Para uma partícula de massa constante, a segunda lei de Newton associa força resultante à aceleração: F=ma. Em movimento unidimensional, o trabalho da resultante corresponde à variação da energia cinética.

<div class="formula" markdown="0">$$\int_{x_1}^{x_2}F(x)\,dx=\frac12m(v_2^2-v_1^2).$$</div>

O trabalho de forças conservativas pode ser representado pela variação negativa de uma energia potencial. Quando apenas forças conservativas realizam trabalho, a energia mecânica permanece constante.

## 2. Oscilador harmônico

Uma massa ligada a uma mola linear de rigidez k, sem amortecimento, satisfaz

<div class="formula" markdown="0">$$m\ddot x+kx=0,\qquad \omega_n=\sqrt{k/m}.$$</div>

A solução geral é x=A cos(ω_nt)+B sen(ω_nt), com A=x(0) e B=v(0)/ω_n. A energia total é a soma das parcelas cinética e potencial elástica.

### Exemplo

m=2 kg, k=200 N/m, x(0)=0,05 m e v(0)=0. A frequência angular é 10 rad/s, o período é 0,6283 s e o deslocamento é 0,05 cos(10t) m. A energia é 0,25 J e a velocidade máxima tem módulo 0,50 m/s.

## 3. Amortecimento

Para força viscosa proporcional à velocidade, a equação torna-se

<div class="formula" markdown="0">$$m\ddot x+c\dot x+kx=0,\qquad \zeta=\frac{c}{2\sqrt{km}}.$$</div>

No regime subamortecido, 0<ζ<1, a frequência angular amortecida é ω_d=ω_n√(1−ζ²) e a envoltória decai exponencialmente. Para os valores do exemplo e c=4 N·s/m, ζ=0,10 e ω_d≈9,95 rad/s.

## 4. Aplicação estrutural

A formulação de um grau de liberdade é útil para estudar vibrações de estruturas idealizadas, desde que a massa e a rigidez equivalentes correspondam ao modo de movimento analisado. Em sistemas de vários graus de liberdade, a massa e a rigidez tornam-se matrizes. A resposta a forças dependentes do tempo exige também definir as condições iniciais e o amortecimento.

[Matemática aplicada](/notas/algebra-numerica/) · [Energia de deformação](/notas/energia-deformacao/).

[Voltar aos estudos](/notas/).
