---
layout: default
title: "Energia de deformação e teorema de Castigliano"
permalink: /notas/energia-deformacao/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Estruturas</p>

# Energia de deformação e teorema de Castigliano

## 1. Trabalho e energia

Para materiais elásticos lineares e pequenos deslocamentos, o trabalho das forças externas aplicadas gradualmente é armazenado como energia de deformação. Em uma barra prismática, as contribuições desacopladas de força normal N, flexão M e torção T podem ser escritas:

<div class="formula" markdown="0">$$U=\int_0^L\left(\frac{N^2}{2EA}+\frac{M^2}{2EI}+\frac{T^2}{2GJ}\right)dx.$$</div>

Em um modelo de viga com deformação cisalhante, acrescenta-se a contribuição V²/(2κGA), com κ associado à distribuição de cisalhamento. A expressão pressupõe constituição linear e os modelos de seção correspondentes.

## 2. Dedução de um deslocamento

O teorema de Castigliano, para energia complementar em regime elástico linear, fornece o deslocamento associado à força generalizada P por derivação:

<div class="formula" markdown="0">$$\delta_P=\frac{\partial U}{\partial P}=\int_0^L\frac{M}{EI}\frac{\partial M}{\partial P}\,dx.$$</div>

Considere um balanço de comprimento L com força descendente P na extremidade. Medindo x desde o engaste, o módulo do momento é P(L−x). Logo

<div class="formula" markdown="0">$$U=\frac{P^2}{2EI}\int_0^L(L-x)^2dx=\frac{P^2L^3}{6EI},\qquad \delta_P=\frac{PL^3}{3EI}.$$</div>

Para P=12 kN, L=3 m e EI=18 000 kN·m², resulta δ=0,006 m=6 mm e U=0,036 kN·m. O produto Pδ/2 fornece o mesmo valor da energia, verificando o teorema de Clapeyron.

## 3. Reciprocidade e compatibilidade

Em um sistema linear conservativo com vínculos fixos, a reciprocidade de Maxwell–Betti estabelece que o deslocamento generalizado em i devido à carga unitária em j é igual ao deslocamento em j devido à carga unitária em i. Essa propriedade está associada à simetria das matrizes de flexibilidade e rigidez.

Para uma redundante X e deslocamento prescrito Δ, a condição ∂U/∂X=Δ determina a compatibilidade quando X é adotada com direção conjugada ao deslocamento. Com Δ=0, recupera-se a condição de energia estacionária do método das forças.

## 4. Aplicações

Os métodos de energia permitem conferir deslocamentos, formular soluções hiperestáticas e estudar estabilidade. A simples positividade da energia de deformação elástica não assegura estabilidade sob cargas compressivas: é necessário analisar a energia potencial total e sua segunda variação.

[Método das forças](/notas/metodo-das-forcas/) · [Estabilidade elástica](/notas/estabilidade-elastica/).

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
