---
layout: default
title: "Estabilidade elástica: equilíbrio e autovalores"
permalink: /notas/estabilidade-elastica/
lang: pt-BR
note: true
---

<p class="overline">Teoria das estruturas · Estabilidade elástica</p>

# Estabilidade de sistemas elásticos

A análise de estabilidade distingue a existência de uma configuração de equilíbrio de sua resposta a perturbações. No regime conservativo, o equilíbrio é caracterizado pela estacionariedade da energia potencial total; a estabilidade local estrita exige que a segunda variação seja positiva para as perturbações admissíveis.

## Modelo discreto

Considere uma barra rígida de comprimento L, articulada na base com mola rotacional de rigidez k_r, apoiada lateralmente no topo por uma mola horizontal de rigidez k_t e submetida a uma força vertical compressiva conservativa P. A rotação θ é medida em relação à vertical. O deslocamento horizontal do topo tem módulo L sen θ; a descida é L(1−cos θ).

<figure class="diagram"><svg viewBox="0 0 450 265" role="img" aria-label="Barra rígida vertical com mola rotacional na base, mola horizontal no topo e carga vertical P"><g fill="none" stroke="currentColor" stroke-width="1.5"><path d="M150 217V45" stroke-width="4"/><path d="M150 45h25l6-7 8 14 8-14 8 14 8-14 8 7h35m0-22v44m0-38 12-9m-12 20 12-9m-12 20 12-9m-12 20 12-9"/><circle cx="150" cy="217" r="5" fill="white"/><path d="M150 222l-14 17h28zM130 244h40M124 244l-6 7m20-7-6 7m20-7-6 7m20-7-6 7"/><path d="M150 5v28m-5-8 5 8 5-8"/><path d="M128 204a24 24 0 1 1 36 2" stroke="#94654c"/><path d="M101 45v172m-5-172h10m-10 172h10"/><path d="M150 217L216 58" stroke="#94654c" stroke-dasharray="5 4"/><path d="M150 180a37 37 0 0 1 14 3" stroke="#94654c"/></g><g fill="currentColor" font-size="13"><text x="161" y="14">P</text><text x="205" y="29">kₜ</text><text x="185" y="214">kᵣ</text><text x="87" y="135">L</text><text x="163" y="177">θ</text></g></svg><figcaption>Modelo idealizado de um grau de liberdade.</figcaption></figure>

A energia potencial do sistema, tomando a configuração vertical como referência, é

<div class="formula" markdown="0">$$\Pi(\theta)=\frac{1}{2}k_r\theta^2+\frac{1}{2}k_t L^2\sin^2\theta-PL(1-\cos\theta).$$</div>

Para pequenas rotações, a expansão até segunda ordem fornece

<div class="formula" markdown="0">$$\Pi(\theta)\simeq\frac{1}{2}(k_r+k_tL^2-PL)\theta^2.$$</div>

A configuração trivial permanece em equilíbrio. A perda de rigidez tangente ocorre quando o coeficiente quadrático se anula:

<div class="formula" markdown="0">$$P_{\mathrm{cr}}=\frac{k_r}{L}+k_tL.$$</div>

O resultado também pode ser obtido pelo equilíbrio de momentos linearizado: o momento desestabilizante PLθ é equilibrado por k_r θ e k_t L² θ.

## Exemplo

Adote L=3 m, k_r=180 kN·m/rad e k_t=20 kN/m. A carga crítica é 180/3 + 20(3)=120 kN. Abaixo desse valor, a rigidez tangente do modelo na posição vertical é positiva. Acima dele, a segunda variação é negativa. A determinação do comportamento pós-crítico exige termos de ordem superior e não decorre apenas dessa condição linearizada.

## Generalização matricial

Em um sistema com vários graus de liberdade e força de referência proporcional a P, a condição de bifurcação pode ser escrita

<div class="formula" markdown="0">$$\left(\mathbf K_e-P\mathbf K_g\right)\boldsymbol\phi=\mathbf 0.$$</div>

A matriz elástica \(\mathbf K_e\) representa a contribuição dos elementos e vínculos; \(\mathbf K_g\) é a rigidez geométrica de referência na convenção em que a compressão reduz a rigidez. O menor autovalor positivo admissível identifica a primeira carga crítica, para o padrão de carregamento e as hipóteses considerados. O autovetor fornece a forma modal, cuja escala é arbitrária.

A implementação numérica requer impor vínculos independentes, eliminar mecanismos indevidos, verificar o resíduo da equação de autovalores e interpretar fisicamente os modos. A rigidez geométrica deve ser consistente com o estado de pré-esforço do modelo.

## Referências

OLIVEIRA, H. L. *Estabilidade de sistemas elásticos*. Lista de exercícios da disciplina CV715, FECFAU/UNICAMP, 2026.

TIMOSHENKO, S. P.; GERE, J. M. *Theory of Elastic Stability*.

[Análise matricial](/disciplinas/cv715/) · [Caderno de engenharia](/notas/).
