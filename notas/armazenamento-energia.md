---
layout: default
title: "Armazenamento de energia: modelos e dimensionamento preliminar"
permalink: /notas/armazenamento-energia/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Energia</p>

# Armazenamento de energia: modelos e dimensionamento preliminar

## 1. Potência e capacidade energética

Uma instalação de armazenamento desloca energia entre instantes de geração e consumo. A potência limita a taxa de carregamento e descarga; a capacidade energética limita a quantidade acumulada. A duração nominal de descarga, em horas, corresponde à razão entre energia utilizável em MWh e potência em MW.

Se E representa a energia interna armazenada e as potências são medidas no lado da rede, o balanço discreto é

<div class="formula" markdown="0">$$E_{k+1}=E_k+\eta_cP_c\Delta t-\frac{P_d\Delta t}{\eta_d}.$$</div>

As eficiências de carregamento e descarga são distintas; o produto ηcηd fornece a eficiência de ciclo quando as demais perdas são desprezadas. O estado de energia deve permanecer entre os limites de operação definidos.

## 2. Exemplo — deslocamento de demanda

Uma unidade recebe 4 MW durante 3 h. Com ηc=0,95, a energia interna aumenta em 11,4 MWh. Se ηd=0,90, pode entregar 10,26 MWh à rede; a 3 MW, a duração é 3,42 h. O modelo supõe espaço disponível para armazenar essa energia, potência admissível e ausência de perdas em espera.

## 3. Usinas hidrelétricas reversíveis

A energia potencial gravitacional associada à diferença de níveis H é

<div class="formula" markdown="0">$$E_p=\rho g V H.$$</div>

Para H=100 m e volume útil de 50 000 m³, adotando densidade da água de 1000 kg/m³ e g=9,81 m/s², a energia potencial é 49,05 GJ, ou 13,625 MWh. Com rendimento de geração de 0,90, a energia elétrica disponível é aproximadamente 12,26 MWh. A energia de bombeamento é superior à energia potencial acumulada devido às perdas. O cálculo supõe queda constante; em operação real a queda varia com os níveis e as perdas hidráulicas.

## 4. Tecnologias e aplicações

| Sistema | Grandeza física dominante | Aspecto de projeto |
|---|---|---|
| Hidrelétrica reversível | Energia potencial gravitacional | Volume, queda e perdas hidráulicas |
| Bateria | Energia eletroquímica | Estado de carga, potência e ciclos |
| Volante de inércia | Energia cinética de rotação | Momento de inércia e velocidade |
| Ar comprimido | Energia associada à compressão | Pressão, volume e gestão térmica |
| Hidrogênio | Energia química | Conversão, armazenamento e uso final |

A seleção depende da duração do serviço, frequência de ciclos, resposta requerida, infraestrutura, perdas e custo. Armazenamento não é geração primária: consome energia para disponibilizá-la posteriormente.

[Transmissão e redes elétricas](/notas/transmissao-energia/).

[Voltar aos estudos](/notas/).
