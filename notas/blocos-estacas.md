---
layout: default
title: "Blocos rígidos sobre estacas: bielas e tirantes"
permalink: /notas/blocos-estacas/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Fundações</p>

# Blocos rígidos sobre estacas: bielas e tirantes

## 1. Região de descontinuidade

A transferência de carga do pilar para as estacas ocorre por campos comprimidos de concreto, equilibrados por tirantes de aço. A hipótese de distribuição linear de deformações da teoria de vigas não é suficiente para representar toda a região D de um bloco curto. A geometria do modelo resistente deve permitir a transmissão das forças aos apoios, incluindo as zonas nodais e ancoragens.

## 2. Modelo simétrico de duas estacas

Considere duas estacas espaçadas de e=1,80 m, carga axial de cálculo N_d=800 kN, nó superior concentrado no eixo do pilar e distância vertical entre nós z=0,90 m. A meia treliça tem projeção horizontal e/2=0,90 m e ângulo θ=45° com a horizontal.

<figure class="diagram"><svg viewBox="0 0 500 255" role="img" aria-label="Modelo de bielas e tirante em bloco com duas estacas"><g stroke="currentColor" fill="none" stroke-width="1.3"><path d="M85 75H415V187H85Z"/><path d="M225 75V18H275V75M110 187V242H145V187M355 187V242H390V187"/><path d="M250 9V45m-5-9 5 9 5-9"/></g><path d="M250 66L127.5 173M250 66L372.5 173" stroke="#627863" stroke-width="9" fill="none"/><path d="M127.5 173H372.5" stroke="#a56c49" stroke-width="5"/><g fill="#272a25" font-size="13"><text x="265" y="13">Nd</text><text x="169" y="111">C</text><text x="314" y="111">C</text><text x="245" y="166">T</text><text x="104" y="251">R1</text><text x="359" y="251">R2</text></g></svg><figcaption>Treliça idealizada de duas bielas comprimidas e um tirante.</figcaption></figure>

Por equilíbrio vertical, cada reação vale R=N_d/2=400 kN. O módulo da compressão em cada biela é C=R/senθ=565,7 kN. O tirante resiste à componente horizontal:

<div class="formula" markdown="0">$$T=R\cot\theta=400\ \mathrm{kN}.$$</div>

Para tensão de cálculo do aço assumida como 435 MPa no exemplo, A_s=T/σ_s=919,5 mm², aproximadamente 9,20 cm². Essa é a área requerida pelo equilíbrio do modelo, não uma especificação de armadura.

## 3. Do equilíbrio ao dimensionamento

A posição dos nós deve representar as áreas de introdução de carga no pilar e nas estacas. A geometria de um modelo clássico com área finita de pilar pode resultar em projeções horizontais diferentes da meia distância entre estacas. Não se deve misturar tensões empíricas calibradas para um modelo com áreas efetivas de outro.

Verificar a resistência das bielas, as tensões nas regiões nodais, ancoragem dos tirantes, armaduras complementares, cobrimento e interferências. Com carga excêntrica, as reações deixam de ser iguais; a eventual tração em uma estaca altera o caminho de forças e exige modelo e detalhamento próprios.

[Distribuição de reações em grupos de estacas](/notas/capacidade-estacas/).

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
