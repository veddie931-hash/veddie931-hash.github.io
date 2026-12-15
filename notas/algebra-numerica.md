---
layout: default
title: "Álgebra linear, autovalores e métodos numéricos"
permalink: /notas/algebra-numerica/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Matemática</p>

# Álgebra linear, autovalores e métodos numéricos

## 1. Sistemas de equações

A montagem de um modelo discretizado conduz frequentemente a Ax=b. A existência e unicidade dependem do posto de A e da compatibilidade de b. Em uma estrutura elástica com vínculos suficientes, a matriz de rigidez reduzida é simétrica definida positiva, sob hipóteses usuais de estabilidade.

Evita-se formar a inversa explicitamente para resolver um sistema; a fatoração é mais adequada. Em uma matriz simétrica definida positiva, Cholesky permite escrever A=LLᵀ e resolver dois sistemas triangulares.

## 2. Exemplo de rigidez discreta

<div class="formula" markdown="0">$$\begin{bmatrix}4&-2\\-2&3\end{bmatrix}\begin{bmatrix}u_1\\u_2\end{bmatrix}=\begin{bmatrix}2\\1\end{bmatrix}.$$</div>

Da primeira equação, 2u₁−u₂=1. Substituindo u₂=2u₁−1 na segunda, encontra-se u₁=1 e u₂=1. O resíduo b−Au é nulo. Se a matriz estiver em kN/mm e as forças em kN, os deslocamentos estão em mm.

## 3. Autovalores e modos

A solução de Av=λv exige det(A−λI)=0. Para a matriz anterior:

<div class="formula" markdown="0">$$\lambda^2-7\lambda+8=0,\qquad \lambda_{1,2}=\frac{7\pm\sqrt{17}}2.$$</div>

Os valores são aproximadamente 1,438 e 5,562, ambos positivos. Na dinâmica estrutural, o problema generalizado Kφ=ω²Mφ associa autovalores às frequências naturais. Na estabilidade, uma matriz geométrica pode aparecer no problema generalizado.

## 4. Resíduo, erro e condicionamento

Um resíduo pequeno não garante erro pequeno quando o sistema está mal condicionado. Para a norma euclidiana, κ₂(A)=σ_max/σ_min. A sensibilidade da solução depende dessa razão. Escalas muito diferentes, vínculos quase redundantes e mecanismos próximos podem comprometer o resultado.

## 5. Equações diferenciais e integração temporal

Considere y′=−2y, y(0)=1. A solução é e^(−2t). O método de Euler explícito fornece y_{n+1}=(1−2h)y_n. Com h=0,1, y(0,2) é aproximado por 0,64, enquanto o valor exato é 0,67032. Com h=0,05, quatro passos dão 0,6561. A redução do passo melhora esse exemplo, mas a estabilidade depende da equação e do integrador.

[Equações diferenciais](/disciplinas/ma311/) · [Análise matricial](/notas/analise-matricial/).

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
