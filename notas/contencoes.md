---
layout: default
title: "Resistência ao cisalhamento e contenções"
permalink: /notas/contencoes/
lang: pt-BR
note: true
---

<p class="breadcrumb"><a href="/notas/">Caderno de engenharia</a> / Geotecnia</p>

# Resistência ao cisalhamento e contenções

## 1. Resistência do solo

O modelo de Mohr–Coulomb, em tensões efetivas, representa a resistência ao cisalhamento por

<div class="formula" markdown="0">$$\tau_f=c'+\sigma'_n\tan\phi'.$$</div>

O intercepto c′ e o ângulo φ′ devem ser determinados para condições compatíveis com o problema. A escolha entre análise drenada em tensões efetivas e análise não drenada depende da velocidade de carregamento, permeabilidade e trajetória de tensões. A resistência não drenada de argilas saturadas não deve ser confundida com c′.

## 2. Empuxos

Para terreno horizontal, solo granular sem coesão, parede vertical lisa e mobilização plena, os coeficientes de Rankine são

<div class="formula" markdown="0">$$K_a=\frac{1-\sin\phi'}{1+\sin\phi'},\qquad K_p=\frac{1+\sin\phi'}{1-\sin\phi'}.$$</div>

O empuxo em repouso corresponde a outra condição cinemática. O empuxo ativo exige deslocamento suficiente da contenção; o passivo exige deslocamento em sentido oposto. O método de Coulomb considera uma cunha de solo e permite tratar geometrias e atrito na interface sob hipóteses próprias.

## 3. Caso numérico: muro com sobrecarga

Adote H=5 m, γ=18 kN/m³, φ′=30°, c′=0, sobrecarga uniforme q=10 kPa e ausência de água atrás do muro. Obtém-se K_a=1/3. A tensão horizontal efetiva é K_a(γz+q).

<div class="formula" markdown="0">$$E_\gamma=\frac{K_a\gamma H^2}{2}=75\ \mathrm{kN/m},\qquad E_q=K_aqH=16{,}67\ \mathrm{kN/m}.$$</div>

<figure class="diagram"><svg viewBox="0 0 520 250" role="img" aria-label="Muro com empuxo triangular do solo e retangular de sobrecarga"><g fill="none" stroke="currentColor" stroke-width="2"><path d="M72 35V210H38 M72 35H220 M72 210H220"/><path d="M245 35V210H400Z" fill="#cdd6c6"/><rect x="410" y="35" width="20" height="175" fill="#d7c3a9"/></g><g stroke="#94654c" fill="none" stroke-width="1.6"><path d="M190 152H80m9-5-9 5 9 5M150 122H80m9-5-9 5 9 5"/></g><g fill="currentColor" font-size="12"><text x="86" y="20">q = 10 kPa</text><text x="86" y="105">H = 5 m</text><text x="248" y="30">0</text><text x="362" y="226">30 kPa</text><text x="398" y="239">3,33 kPa</text><text x="107" y="148">Eγ</text><text x="105" y="117">Eq</text></g></svg><figcaption>Distribuições de pressão efetiva do solo e da sobrecarga; esquema por metro de muro.</figcaption></figure>

A resultante horizontal é 91,67 kN/m. O momento solicitante em relação à base é 75×(5/3)+16,67×(5/2)=166,67 kN·m/m. A altura da resultante é 1,82 m.

Se a água se acumular, deve-se acrescentar a pressão hidrostática e recalcular a parcela efetiva do solo com peso específico adequado. Drenagem não deve ser pressuposta sem solução construtiva verificável.

## 4. Roteiro de análise de uma contenção

- Definir geometria, perfil, nível d'água, sobrecargas e condições de mobilização.
- Construir diagramas por camada; integrar forças e momentos.
- Verificar deslizamento, tombamento, tensões de contato, capacidade do terreno e estabilidade global.
- Verificar deformações, drenagem, resistência estrutural e etapas construtivas.

Para estabilidade de taludes, o equilíbrio limite considera superfícies potenciais de ruptura. O método de Bishop simplificado calcula o fator de segurança de uma superfície circular por iteração; uma única superfície não garante a obtenção do mínimo. A análise é sensível à poropressão e à geometria.

[Estudo de pressões de contato e geometria de bases](/notas/sapatas-poligonais/).

[Índice de estudos](/notas/) · [Bibliografia](/notas/bibliografia/).
