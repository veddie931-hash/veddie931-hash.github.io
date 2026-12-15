---
layout: default
title: "Capacidade axial de estacas e análise de combinações"
permalink: /notas/capacidade-estacas/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Fundações</p>

# Capacidade axial de estacas e análise de combinações

## 1. Modelo geotécnico

A capacidade de carga axial de uma estaca depende da contribuição lateral e de ponta, do processo executivo e da estratigrafia. Para uma seção circular de diâmetro D, com resistência unitária lateral f_s,i em cada trecho e resistência de ponta q_p:

<div class="formula" markdown="0">$$R_l=\sum_i f_{s,i}\pi D\Delta L_i,\qquad R_p=q_p\frac{\pi D^2}{4},\qquad R_{\mathrm{ult}}=R_l+R_p.$$</div>

O valor último estimado não equivale à carga admissível nem à resistência de cálculo. Os coeficientes de métodos semiempíricos associados ao SPT, como Aoki–Velloso e Décourt–Quaresma, dependem do método, solo e tipo de estaca. A resistência de ponta pode variar com a profundidade. Resultados de provas de carga e os critérios da norma aplicável devem ser considerados.

## 2. Perfil e curva de capacidade

Exemplo sintético com D=0,40 m e três camadas. As resistências unitárias são hipóteses de estudo, não parâmetros obtidos por correlação com uma sondagem real.

| Intervalo (m) | f_s (kPa) | Comprimento na camada (m) |
|---|---:|---:|
| 0–4 | 25 | 4 |
| 4–8 | 45 | 4 |
| 8–12 | 70 | 4 |

Para q_p=1800 kPa a 12 m, R_l=π×0,40×(100+180+280)=703,7 kN e R_p=226,2 kN. Logo R_ult=929,9 kN. Admitindo exclusivamente neste exemplo um divisor global de 2, obtém-se 465 kN como limite ilustrativo. O critério real não deve ser escolhido arbitrariamente.

A curva de resistência por comprimento é construída repetindo a soma lateral e recalculando a ponta em cada cota candidata. O comprimento é medido a partir da cota efetiva de início da estaca, não necessariamente da boca da sondagem. Um mesmo comprimento pode alcançar camadas distintas em diferentes posições da obra.

## 3. Esforços no grupo

Para bloco rígido, estacas verticais com mesma rigidez axial, eixos centroidais principais e convenção definida para os momentos:

<div class="formula" markdown="0">$$N_i=\frac{N}{n}+\frac{M_x y_i}{\sum y_j^2}+\frac{M_y x_i}{\sum x_j^2}.$$</div>

Os sinais de M_x e M_y acima foram definidos para aumentar compressão nas coordenadas positivas correspondentes; em um sistema de momentos vetoriais, deve-se converter a convenção.

Grupo de quatro estacas em x=±1 m e y=±1 m, submetido a N=1000 kN, M_x=200 kN·m e M_y=100 kN·m:

| x (m) | y (m) | N_i (kN) |
|---:|---:|---:|
| +1 | +1 | 325 |
| −1 | +1 | 275 |
| −1 | −1 | 175 |
| +1 | −1 | 225 |

A soma é 1000 kN. Os momentos recuperados pelas coordenadas são 200 e 100 kN·m. Para cada combinação, deve-se calcular todas as reações simultaneamente e então obter a envoltória por estaca. Não se combinam máximos independentes de N, M_x e M_y de casos incompatíveis.

## 4. Integração do cálculo

Um fluxo computacional de verificação pode ser organizado em quatro conjuntos de dados: sondagens e cotas; geometria e tipo de estaca; cargas por combinação; resultados e critérios. Para cada posição, procura-se a primeira profundidade admissível cuja resistência atende à solicitação, considerando a eventual não monotonicidade da resistência de ponta. Se nenhuma profundidade atender, o resultado é não atendido, sem extrapolação automática.

O índice de utilização η=solicitação/resistência só é significativo quando os dois termos usam a mesma base de segurança. Tração, flexão, esforço horizontal, efeito de grupo, recalques, resistência estrutural e exequibilidade exigem verificações próprias.

[Blocos sobre estacas](/notas/blocos-estacas/) · [Estudo de integração de verificações](/projetos/fundacoes/).

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
