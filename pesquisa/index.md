---
layout: default
title: "Análise espacial e roteirização"
permalink: /pesquisa/
lang: pt-BR
---

<p class="overline">Iniciação científica · PIBIC/CNPq · 2025–2026</p>

# Análise espacial e roteirização para mitigação do risco de roubo de cargas em operações de última milha

**Gabriel Batista de Lima Araújo**  
Orientador: Prof. Dr. Luciano Aparecido Barbosa  
FECFAU — Universidade Estadual de Campinas

## Resumo

A pesquisa investiga a inclusão do risco de roubo e furto de cargas na função de custo de uma rede viária. O problema foi estudado na Região Metropolitana de São Paulo mediante geoprocessamento e comparação de rotas com diferentes níveis de aversão ao risco.

<div class="facts"><div><strong>340.483</strong><span>Segmentos viários</span></div><div><strong>75%</strong><span>Segmentos com índice de risco</span></div><div><strong>9</strong><span>Cenários de roteirização</span></div></div>

## Metodologia

A rede do OpenStreetMap foi compatibilizada com ocorrências geocodificadas de roubo e furto de cargas. A superfície de densidade Kernel foi produzida em QGIS com raio de 8 km e células de 20 × 20 m. A estatística máxima do raster foi associada aos segmentos por meio de v.rast.stats. A normalização da variável de risco foi definida por

<div class="formula" markdown="0">$$R_{\mathrm{norm}}=\frac{R}{R_{\max}},\qquad 0\leq R_{\mathrm{norm}}\leq 1.$$</div>

Nos segmentos sem velocidade válida, atribuiu-se 30 km/h. Seja \(\widetilde V\) a velocidade-base tratada. O cenário linear utiliza

<div class="formula" markdown="0">$$V_{80}=\widetilde V(1-0{,}8R_{\mathrm{norm}}),$$</div>

e os cenários de potência são definidos por

<div class="formula" markdown="0">$$V_n=\max\left\{1,\widetilde V(1-R_{\mathrm{norm}})^n\right\},\quad n\in\{2,5,10,20,50,100\}.$$</div>

O limite inferior de 1 km/h impede custos infinitos no modelo. A velocidade virtual é uma impedância de roteamento, não uma previsão da velocidade efetiva do tráfego. Para um trecho de extensão L, em quilômetros, o tempo de cálculo em horas é L/V. O algoritmo de Dijkstra foi utilizado na ferramenta Shortest Path (point to point), com origem e destino fixos. As duas rotas de referência (menor distância e menor tempo) completam os nove cenários.

## Resultados

A mediana da velocidade-base corrigida foi 30 km/h. Nas vias selecionadas, a velocidade média não penalizada permaneceu aproximadamente entre 41 e 44 km/h. Os indicadores de redução da velocidade média penalizada e custo relativo são apresentados a seguir, conforme a Tabela 1 do relatório final.

| Cenário | Custo relativo | Redução de velocidade |
|---|---:|---:|
| 80% | 0,64 | 2,29% |
| Exp 2 | 0,70 | 4,80% |
| Exp 5 | 0,76 | 13,30% |
| Exp 10 | 0,86 | 9,07% |
| Exp 20 | 1,00 | 15,21% |
| Exp 50 | 1,41 | 21,43% |
| Exp 100 | 2,46 | 32,20% |

<figure class="diagram" style="max-width:680px"><svg viewBox="0 0 610 300" role="img" aria-label="Custo relativo dos sete cenários: 0,64; 0,70; 0,76; 0,86; 1; 1,41 e 2,46"><g stroke="#b9bdb0" stroke-width=".7"><path d="M54 245H590"/><path d="M54 203.5H590"/><path d="M54 162H590"/><path d="M54 120.5H590"/><path d="M54 79H590"/><path d="M54 37.5H590"/></g><g fill="#676960" font-size="11" text-anchor="end"><text x="47" y="249">0,0</text><text x="47" y="207.5">0,5</text><text x="47" y="166">1,0</text><text x="47" y="124.5">1,5</text><text x="47" y="83">2,0</text><text x="47" y="41.5">2,5</text></g><rect x="66" y="191.88" width="42" height="53.120000000000005" fill="#637565"/><text x="87" y="184.88" text-anchor="middle" font-size="12" fill="#272a25">0,64</text><text x="87" y="263" text-anchor="middle" font-size="11" fill="#272a25">80%</text><rect x="141" y="186.9" width="42" height="58.099999999999994" fill="#637565"/><text x="162" y="179.9" text-anchor="middle" font-size="12" fill="#272a25">0,70</text><text x="162" y="263" text-anchor="middle" font-size="11" fill="#272a25">Exp 2</text><rect x="216" y="181.92000000000002" width="42" height="63.08" fill="#637565"/><text x="237" y="174.92000000000002" text-anchor="middle" font-size="12" fill="#272a25">0,76</text><text x="237" y="263" text-anchor="middle" font-size="11" fill="#272a25">Exp 5</text><rect x="291" y="173.62" width="42" height="71.38" fill="#94654c"/><text x="312" y="166.62" text-anchor="middle" font-size="12" fill="#272a25">0,86</text><text x="312" y="263" text-anchor="middle" font-size="11" fill="#272a25">Exp 10</text><rect x="366" y="162" width="42" height="83" fill="#637565"/><text x="387" y="155" text-anchor="middle" font-size="12" fill="#272a25">1,00</text><text x="387" y="263" text-anchor="middle" font-size="11" fill="#272a25">Exp 20</text><rect x="441" y="127.97000000000001" width="42" height="117.02999999999999" fill="#637565"/><text x="462" y="120.97000000000001" text-anchor="middle" font-size="12" fill="#272a25">1,41</text><text x="462" y="263" text-anchor="middle" font-size="11" fill="#272a25">Exp 50</text><rect x="516" y="40.81999999999999" width="42" height="204.18" fill="#637565"/><text x="537" y="33.81999999999999" text-anchor="middle" font-size="12" fill="#272a25">2,46</text><text x="537" y="263" text-anchor="middle" font-size="11" fill="#272a25">Exp 100</text><path d="M54 162H590" stroke="#94654c" stroke-dasharray="5 4" stroke-width="1.2"/><text x="54" y="17" font-size="12" fill="#272a25">Custo relativo</text></svg><figcaption>Custo relativo dos cenários penalizados — dados do relatório final, Tabela 1. Exp 20 apresenta custo relativo igual a 1,00.</figcaption></figure>

O Exp 10 apresentou o melhor compromisso no caso avaliado, com custo relativo de 0,86 e redução de 9,07%. A resposta não é estritamente monotônica: Exp 10 reduziu menos a velocidade que Exp 5, o que pode refletir mudanças no conjunto de vias selecionado pelo algoritmo. Exp 20 marca a inflexão do custo, enquanto Exp 50 gerou o traçado de menor risco, com velocidade penalizada próxima de 33 km/h. Exp 100 atingiu custo relativo de 2,46, com velocidade penalizada próxima de 28 km/h.

## Discussão

O método altera a atratividade dos arcos sem removê-los fisicamente da rede. A escolha de uma penalização depende das métricas utilizadas e do par origem–destino. A superfície estática de risco, as limitações dos dados abertos e a imputação de velocidades são condicionantes da interpretação. Os resultados são comparações de cenários simulados; não estimam diretamente a redução de ocorrências criminais reais.

A extensão do procedimento a diferentes classes de vias, períodos de risco, condições dinâmicas de tráfego e múltiplos pares origem–destino é uma possibilidade de continuidade.

## Divulgação científica

Apresentação no XXXIV Congresso de Iniciação Científica da Unicamp, outubro de 2026.

## Referências

- ARAÚJO, G. B. L. *Análise espacial e roteirização para mitigação do risco de roubo de cargas em operações de última milha*. Relatório final de atividades de iniciação científica, FECFAU/UNICAMP, 2026.
- ARAÚJO, G. B. L.; BARBOSA, L. A. (orientador). Pôster apresentado no XXXIV Congresso de Iniciação Científica da Unicamp, 2026.
- CARDENAS, I. et al. *City logistics, urban goods distribution and last mile delivery and collection*. Competition and Regulation in Network Industries, v. 18, n. 1–2, p. 22–43, 2017.
- QUEIROZ, M. P.; SILVA, F. G. F.; ARAUJO, C. E. F. Análise espacial exploratória de roubos de cargas em rodovias federais no Estado de Minas Gerais. Revista Brasileira de Risco e Seguro, v. 4, n. 8, p. 129–144, 2008.

[QGIS](https://qgis.org/) · [OpenStreetMap](https://www.openstreetmap.org/) · [Currículo Lattes]({{ site.data.curriculo.lattes | escape }}).
