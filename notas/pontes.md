---
layout: default
title: "Pontes: caminho de cargas e envoltórias"
permalink: /notas/pontes/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="{{ '/notas/' | relative_url }}">Caderno de engenharia</a> / Aplicações</p>
<p class="kicker">Nota 12</p>

# Pontes: caminho de cargas e envoltórias

<p class="lead">Tabuleiro, longarinas, transversinas e distribuição de esforços.</p>

## Caminho de cargas

As ações incidentes sobre o tabuleiro são transferidas por lajes e elementos transversais às longarinas, e destas aos aparelhos de apoio e à infraestrutura. A distribuição depende da geometria, rigidez, continuidade, posição transversal da carga e modelo de análise.

O estudo de uma longarina pode empregar linhas de influência longitudinais associadas a uma distribuição transversal obtida de um modelo adequado. A força de uma roda não deve ser confundida com a força total do eixo.

## Exemplo — modelo longitudinal simplificado

Considere uma única longarina idealizada como viga biapoiada de 20 m. Uma força concentrada de 100 kN é aplicada em x = 8 m, já representando a parcela atribuída a essa longarina.

<div class="formula" markdown="0">$$R_A=100\frac{20-8}{20}=60\ \mathrm{kN},\qquad R_B=40\ \mathrm{kN}.$$</div>

Na seção central, x = 10 m, o momento é:

<div class="formula" markdown="0">$$M(10)=60(10)-100(10-8)=400\ \mathrm{kN\,m}.$$</div>

Se a mesma força ocupar o centro do vão, o momento central será 500 kN·m. Para um veículo com vários eixos, a posição crítica deve ser pesquisada respeitando seus espaçamentos.

## Combinações de ações

As envoltórias de solicitações são obtidas a partir dos casos de carga e das combinações pertinentes aos estados-limites, com coeficientes e critérios da norma aplicável. O exemplo acima trata apenas uma ação estática isolada.

## Leitura complementar

Martha, *Análise de Estruturas: Conceitos e Métodos Básicos*; ABNT NBR 7187 e ABNT NBR 7188, nas edições aplicáveis.

<nav class="note-nav" aria-label="Notas relacionadas"><a href="{{ '/notas/estruturas-metalicas/' | relative_url }}">← Estruturas metálicas: instabilidade e flambagem</a><a href="{{ '/notas/fundacoes/' | relative_url }}">Fundações profundas: esforços e capacidade de carga →</a></nav>
