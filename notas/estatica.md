---
layout: default
title: Equilíbrio, vínculos e estabilidade
permalink: /notas/estatica/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Fundamentos</p>
<p class="kicker">Nota 02</p>

# Equilíbrio, vínculos e estabilidade

<p class="lead">Diagramas de corpo livre, reações, isostaticidade e mecanismos.</p>

## Modelo estrutural

O primeiro passo de uma análise consiste em isolar a estrutura e representar ações externas, vínculos e suas reações. Um apoio móvel ideal em um plano restringe uma translação; um apoio articulado restringe duas; um engaste restringe duas translações e uma rotação.

Para um corpo rígido plano em equilíbrio estático:

<div class="formula" markdown="0">$$\sum F_x=0,\qquad \sum F_y=0,\qquad \sum M_O=0.$$</div>

Essas equações são independentes para um corpo rígido no plano. Contar incógnitas e equações é um primeiro teste, mas não substitui a análise geométrica dos vínculos. Três reações paralelas, por exemplo, não impedem necessariamente o movimento horizontal.

## Exemplo — viga biapoiada

Uma viga de 6 m recebe uma força vertical de 12 kN situada a 2 m do apoio A. O apoio B está a 6 m de A.

<figure class="diagram"><svg viewBox="0 0 500 175" role="img" aria-label="Viga de seis metros, força vertical de doze quilonewtons a dois metros do apoio esquerdo"><path d="M45 80H455 M45 80l-15 22h30z M455 80l-15 22h30z M20 110h50 M430 110h50" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="447" cy="107" r="4" fill="none" stroke="currentColor"/><circle cx="463" cy="107" r="4" fill="none" stroke="currentColor"/><path d="M182 20V70m-7 -12 7 12 7 -12" fill="none" stroke="currentColor" stroke-width="2"/><g font-size="13" fill="currentColor"><text x="150" y="15">12 kN</text><text x="36" y="132">A</text><text x="450" y="132">B</text><text x="105" y="158">2 m</text><text x="307" y="158">4 m</text></g><path d="M45 145H455M45 140v10M182 140v10M455 140v10" stroke="currentColor" fill="none"/></svg><figcaption>Figura 1 — Modelo e posição da carga.</figcaption></figure>

Tomando momentos em A:

<div class="formula" markdown="0">$$6R_B-12(2)=0\quad\Rightarrow\quad R_B=4\ \mathrm{kN}.$$</div>

Pelo equilíbrio vertical:

<div class="formula" markdown="0">$$R_A=12-4=8\ \mathrm{kN}.$$</div>

A reação horizontal é nula. Como verificação, os momentos em B também se anulam: 8 × 6 = 12 × 4.

## Questões de estudo

- O que acontece se os dois apoios impedirem apenas deslocamentos verticais?
- Uma articulação interna transmite momento fletor? No modelo ideal, não; transmite as forças compatíveis com o vínculo.

## Leitura complementar

Hibbeler, *Structural Analysis*; Beer e colaboradores, *Vector Mechanics for Engineers: Statics*.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/analise-matricial/' | relative_url }}">← Formulação matricial da análise estrutural</a><a href="{{ '/notas/esforcos-internos/' | relative_url }}">Esforços internos: N, V e M →</a></nav>
