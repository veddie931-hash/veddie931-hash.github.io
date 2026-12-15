---
layout: default
title: "Viga escorada: compatibilidade e rigidez"
permalink: /notas/viga-escorada/
lang: pt-BR
note: true
---

<p class="overline">Análise estrutural · Estudo comparativo</p>

# Viga engastada e escorada

Considere uma viga prismática de comprimento L=4 m, engastada em A e apoiada verticalmente em B, com rigidez EI constante e carga distribuída q=8 kN/m. A solução por dois métodos independentes permite verificar a compatibilidade e a recuperação de esforços.

<figure class="diagram"><svg viewBox="0 0 520 160" role="img" aria-label="Viga engastada e escorada sob carga uniforme"><g stroke="currentColor" fill="none" stroke-width="1.5"><path d="M55 35V110M55 45l-11 10m11 0-11 10m11 0-11 10m11 0-11 10m11 0-11 10M55 78H460M460 78l-12 17h24zM445 105H475M55 18H460"/><circle cx="453" cy="100" r="3"/><circle cx="467" cy="100" r="3"/><path d="M55 18v50m-4-7 4 7 4-7"/><path d="M100 18v50m-4-7 4 7 4-7"/><path d="M145 18v50m-4-7 4 7 4-7"/><path d="M190 18v50m-4-7 4 7 4-7"/><path d="M235 18v50m-4-7 4 7 4-7"/><path d="M280 18v50m-4-7 4 7 4-7"/><path d="M325 18v50m-4-7 4 7 4-7"/><path d="M370 18v50m-4-7 4 7 4-7"/><path d="M415 18v50m-4-7 4 7 4-7"/><path d="M460 18v50m-4-7 4 7 4-7"/><path d="M55 134H460M55 129v10M460 129v10"/></g><g fill="currentColor" font-size="13"><text x="220" y="12">q = 8 kN/m</text><text x="50" y="124">A</text><text x="456" y="124">B</text><text x="240" y="153">L = 4 m</text></g></svg><figcaption>Modelo estrutural.</figcaption></figure>

## 1. Método das forças

A reação vertical em B é a redundante X. A estrutura principal é um balanço. Adotando deslocamentos verticais positivos para cima:

<div class="formula" markdown="0">$$\delta_{B,q}=-\frac{qL^4}{8EI},\qquad f_{BB}=\frac{L^3}{3EI}.$$</div>

A compatibilidade impõe deslocamento nulo:

<div class="formula" markdown="0">$$\delta_{B,q}+f_{BB}X=0\quad\Rightarrow\quad X=\frac{3qL}{8}=12\ \mathrm{kN}.$$</div>

Pelo equilíbrio, a reação vertical em A é 20 kN e o momento de reação é 16 kN·m, anti-horário.

## 2. Método dos deslocamentos

No elemento de Euler–Bernoulli, com deslocamentos positivos para cima e rotações positivas anti-horárias, o vetor de graus de liberdade é [v_A, θ_A, v_B, θ_B]. A matriz local é

<div class="formula" markdown="0">$$\mathbf{k}=\frac{EI}{L^3}\begin{bmatrix}12&6L&-12&6L\\6L&4L^2&-6L&2L^2\\-12&-6L&12&-6L\\6L&2L^2&-6L&4L^2\end{bmatrix}.$$</div>

Para carga q descendente, as forças nodais equivalentes são

<div class="formula" markdown="0">$$\mathbf{f}=\begin{bmatrix}-qL/2\\-qL^2/12\\-qL/2\\qL^2/12\end{bmatrix}.$$</div>

Os vínculos impõem v_A=θ_A=v_B=0. A única incógnita é θ_B:

<div class="formula" markdown="0">$$\frac{4EI}{L}\theta_B=\frac{qL^2}{12}\quad\Rightarrow\quad\theta_B=\frac{qL^3}{48EI}.$$</div>

Por r=ku−f obtêm-se R_A=5qL/8=20 kN, R_B=3qL/8=12 kN e M_A=qL²/8=16 kN·m. O momento nodal livre em B é nulo.

## 3. Diagramas e pontos críticos

Com x medido desde A e momento interno sagente positivo:

<div class="formula" markdown="0">$$V(x)=20-8x,\qquad M(x)=-16+20x-4x^2.$$</div>

O cortante se anula em x=2,5 m. O momento máximo positivo é 9 kN·m. O momento se anula em x=1 m e x=4 m.

| x (m) | V (kN) | M (kN·m) |
|---:|---:|---:|
| 0 | 20 | −16 |
| 1 | 12 | 0 |
| 2,5 | 0 | 9 |
| 4 | −12 | 0 |

## 4. Verificação

O equilíbrio vertical fornece 20+12=8×4. O equilíbrio de momentos em A fornece 16+12×4−32×2=0. Os deslocamentos nos apoios e a rotação em A são nulos; o momento interno em B é nulo. A concordância das reações obtidas pelos dois métodos permite utilizar o exemplo como teste de um programa de análise estrutural.

## Referências

MARTHA, L. F. *Análise de estruturas: conceitos e métodos básicos*. HIBBELER, R. C. *Structural Analysis*.

[Formulação matricial](/notas/analise-matricial/) · [Método dos deslocamentos](/notas/metodo-deslocamentos/).
