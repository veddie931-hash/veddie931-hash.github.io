---
layout: default
title: "Sapatas: contato, excentricidade e geometria poligonal"
permalink: /notas/sapatas-poligonais/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Fundações</p>

# Sapatas: contato, excentricidade e geometria poligonal

## 1. Equilíbrio e propriedades geométricas

A distribuição de pressões de contato sob uma base rígida, completamente comprimida e submetida a força vertical e momentos, pode ser aproximada por um campo linear. Para coordenadas centroidais x,y, eixos principais e sinais de momento definidos para produzir compressão nas coordenadas positivas:

<div class="formula" markdown="0">$$q(x,y)=\frac{N}{A}+\frac{M_x}{I_x}y+\frac{M_y}{I_y}x.$$</div>

Essa hipótese não representa qualquer interação solo–estrutura: é um modelo de equilíbrio com contato integral e pressão linear. Se os eixos não forem principais, deve-se considerar I_xy.

## 2. Base retangular

Considere B=2 m (direção x), L=3 m (direção y), N=600 kN, M_x=120 kN·m e M_y=60 kN·m, já referidos à base. A=6 m², I_x=4,5 m⁴ e I_y=2 m⁴. As pressões extremas são

<div class="formula" markdown="0">$$q_{\max}=100+40+30=170\ \mathrm{kPa},\qquad q_{\min}=100-40-30=30\ \mathrm{kPa}.$$</div>

A base permanece comprimida no modelo. Para um limite de pressão ilustrativo de 180 kPa na mesma base de segurança, o índice de utilização da pressão máxima é 0,944. Isso não equivale à aprovação do projeto.

## 3. Polígono arbitrário

Para uma base poligonal simples, com vértices ordenados em sentido anti-horário, sejam c_i=x_i y_{i+1}−x_{i+1}y_i. A área e o centroide são:

<div class="formula" markdown="0">$$A=\frac12\sum_i c_i,\quad \bar{x}=\frac{\sum_i(x_i+x_{i+1})c_i}{6A},\quad \bar{y}=\frac{\sum_i(y_i+y_{i+1})c_i}{6A}.$$</div>

Os momentos de inércia de área em relação à origem são

<div class="formula" markdown="0">$$I_{x,O}=\frac1{12}\sum_i(y_i^2+y_i y_{i+1}+y_{i+1}^2)c_i,\quad I_{y,O}=\frac1{12}\sum_i(x_i^2+x_i x_{i+1}+x_{i+1}^2)c_i.$$</div>
<div class="formula" markdown="0">$$I_{xy,O}=\frac1{24}\sum_i(2x_i y_i+x_i y_{i+1}+x_{i+1}y_i+2x_{i+1}y_{i+1})c_i.$$</div>

Pelo teorema dos eixos paralelos, obtêm-se os valores centroidais, incluindo I_xy=I_xy,O−A x̄ ȳ. O algoritmo deve rejeitar áreas nulas, autointerseções e contornos inválidos.

Adotando q=N/A+a x+b y, as condições de equilíbrio são

<div class="formula" markdown="0">$$\begin{bmatrix}I_y&I_{xy}\\I_{xy}&I_x\end{bmatrix}\begin{bmatrix}a\\b\end{bmatrix}=\begin{bmatrix}M_y\\M_x\end{bmatrix}.$$</div>

Uma função afim atinge os extremos nos vértices do polígono. Isso permite avaliar q_min e q_max sem uma malha de pontos. Se q_min<0, a hipótese de contato integral não é admissível para solo sem resistência à tração. Não basta truncar pressões negativas: deve-se resolver novamente o equilíbrio sobre a área comprimida.

## 4. Recalques e verificações

A pressão de contato não é suficiente para estimar deformação. Para solos granulares, uma formulação baseada no método de Schmertmann integra deformações por camadas, com fatores de profundidade e tempo:

<div class="formula" markdown="0">$$s=C_1 C_2\,\Delta q\sum_i\frac{I_{z,i}\Delta z_i}{E_{s,i}}.$$</div>

A escolha de I_z, E_s e fatores depende da geometria e dos parâmetros do método. Para argilas compressíveis, a análise de adensamento é tratada separadamente. A avaliação final contempla recalques diferenciais, punção, flexão, cisalhamento, estabilidade e detalhamento.

[Geotecnia: tensões e adensamento](/notas/adensamento/).

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
