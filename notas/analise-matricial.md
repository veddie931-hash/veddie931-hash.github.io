---
layout: default
title: Formulação matricial da análise estrutural
permalink: /notas/analise-matricial/
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Análise estrutural</p>
<p class="kicker">Nota 01</p>

# Formulação matricial da análise estrutural

<p class="subtitle">Método dos deslocamentos em estruturas reticuladas planas</p>

## 1. Equilíbrio global

Para um sistema estrutural linear elástico, sob hipótese de pequenos deslocamentos, a equação global de equilíbrio pode ser representada por:

<div class="formula" markdown="0">$$\mathbf{K}\mathbf{u}=\mathbf{f}+\mathbf{r}$$</div>

em que:

- **K** é a matriz de rigidez global;
- **u** é o vetor de deslocamentos e rotações nodais;
- **f** é o vetor de forças e momentos nodais equivalentes;
- **r** é o vetor das reações de apoio.

## 2. Condições de contorno

Separando os graus de liberdade livres (l) dos prescritos (p), obtém-se o sistema reduzido, para graus livres sem reações:

<div class="formula" markdown="0">$$\mathbf{K}_{ll}\mathbf{u}_l=\mathbf{f}_l-\mathbf{K}_{lp}\mathbf{u}_p$$</div>

Para uma estrutura estável e adequadamente vinculada, a solução desse sistema fornece os deslocamentos desconhecidos. As reações são recuperadas pelo equilíbrio nos graus de liberdade prescritos:

<div class="formula" markdown="0">$$\mathbf{r}_p=\mathbf{K}_{pl}\mathbf{u}_l+\mathbf{K}_{pp}\mathbf{u}_p-\mathbf{f}_p$$</div>

## 3. Procedimento de análise

1. Definir a geometria, as propriedades dos elementos, os apoios e os carregamentos.
2. Montar as matrizes de rigidez elementares e transformá-las para o sistema global.
3. Montar o sistema de equilíbrio e aplicar as condições de contorno.
4. Resolver os deslocamentos, recuperar reações e esforços elementares.
5. Verificar equilíbrio, compatibilidade e coerência dos resultados.

## 4. Exemplo de montagem — duas molas em série

Duas molas de rigidez k₁ = 10 kN/mm e k₂ = 20 kN/mm ligam três nós. O nó 1 é fixo e o nó 3 recebe uma força de 10 kN. O sistema reduzido é:

<div class="formula" markdown="0">$\begin{bmatrix}30&-20\\-20&20\end{bmatrix}\begin{bmatrix}u_2\\u_3\end{bmatrix}=\begin{bmatrix}0\\10\end{bmatrix}$</div>

Resultam u₂ = 1 mm e u₃ = 1,5 mm. A força em cada mola tem módulo de 10 kN e a reação em 1 é −10 kN. Esse teste simples permite conferir montagem, condições de contorno e recuperação de reações.

## Leitura complementar

Martha, *Análise de Estruturas: Conceitos e Métodos Básicos*; McGuire, Gallagher e Ziemian, *Matrix Structural Analysis*.

[Voltar ao índice](/notas/) · [Elemento de pórtico plano](/notas/metodo-deslocamentos/).
