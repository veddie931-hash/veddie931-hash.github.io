---
layout: default
title: "Física: campos, circuitos e indução"
permalink: /notas/eletromagnetismo/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Física</p>

# Física: campos, circuitos e indução

## 1. Campo e potencial elétrico

O campo elétrico representa força por unidade de carga de prova. Para uma carga puntiforme Q, em meio homogêneo de permissividade ε:

<div class="formula" markdown="0">$$\mathbf E=\frac{Q}{4\pi\varepsilon r^2}\mathbf e_r,\qquad V(r)=\frac{Q}{4\pi\varepsilon r}.$$</div>

O potencial foi escolhido nulo no infinito. Para um campo eletrostático, E=−∇V. A lei de Gauss relaciona fluxo do campo à carga interna; a simetria da distribuição determina se é possível obter E diretamente pela integral.

## 2. Capacitância e energia

Para placas paralelas de área A, distância d e efeitos de borda desprezíveis, C=εA/d. A energia de um capacitor carregado a V é

<div class="formula" markdown="0">$$U=\frac12 CV^2.$$</div>

Um capacitor de 100 μF a 50 V armazena 0,125 J. Ao descarregar por um resistor de 20 kΩ, a constante de tempo é RC=2 s. A tensão evolui como V(t)=50e^(−t/2) V, dando 18,39 V após 2 s. A energia diminui proporcionalmente ao quadrado da tensão; não possui a mesma constante de tempo da tensão.

## 3. Circuitos

As leis de Kirchhoff expressam conservação de carga nos nós e balanço de tensão em malhas no modelo de circuitos concentrados. Para uma fonte ideal de 12 V e resistores de 4 Ω e 8 Ω em série, I=1 A, as quedas são 4 V e 8 V e a potência total dissipada é 12 W.

## 4. Indução magnética

A variação de fluxo magnético em uma espira produz força eletromotriz. Para N espiras idênticas,

<div class="formula" markdown="0">$$\mathcal E=-N\frac{d\Phi_B}{dt},\qquad\Phi_B=\int_S\mathbf B\cdot d\mathbf A.$$</div>

Considere 100 espiras, área de 0,02 m² e campo perpendicular variando uniformemente de 0,1 para 0,4 T em 0,2 s. O módulo da tensão induzida é 3 V. A polaridade depende da orientação escolhida e da lei de Lenz. Em transformadores ideais, a razão de tensões alternadas é igual à razão de espiras.

## 5. Relação com a engenharia

A descrição por campos fundamenta circuitos, máquinas e transmissão. A modelagem por leis de conservação e equações diferenciais aparece igualmente em mecânica, transferência de calor e deformação dos sólidos.

[Transmissão de energia](/notas/transmissao-energia/) · [Matemática aplicada](/notas/algebra-numerica/).

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
