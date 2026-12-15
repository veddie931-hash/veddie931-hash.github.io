---
layout: default
title: "Análise e dimensionamento de lajes"
permalink: /trabalhos/lajes/
lang: pt-BR
note: true
---

<p class="overline">Concreto Armado I · CV716 · 2026</p>

# Análise e dimensionamento de lajes maciças

**Gabriel Batista de Lima Araújo**  
FECFAU — Universidade Estadual de Campinas

## Concepção e modelo

O memorial de cálculo compreende seis painéis de lajes maciças, com condições de apoio e proporções geométricas distintas. O procedimento adotado separa os painéis de comportamento predominante unidirecional daqueles analisados em duas direções. As condições de vinculação definem os coeficientes de momento utilizados nas tabelas de Czerny.

| Painel | Vão menor (m) | Vão maior (m) | Razão | Modelo adotado |
|---|---:|---:|---:|---|
| L1 | 2,00 | 4,90 | 2,45 | Uma direção |
| L2 | 3,60 | 4,60 | 1,28 | Duas direções |
| L3 | 4,60 | 4,60 | 1,00 | Duas direções |
| L4 | 2,00 | 2,34 | 1,17 | Duas direções |
| L5 | 3,60 | 4,60 | 1,28 | Duas direções |
| L6 | 1,00 | 7,20 | 7,20 | Uma direção |

A razão geométrica é utilizada em conjunto com os vínculos. Uma laje em balanço, por exemplo, não é representada adequadamente apenas pela razão dos vãos.

## Ações e momentos: painel L3

O painel quadrado L3 tem espessura de 12 cm. O peso próprio de 3,00 kN/m² é combinado com revestimento de 1,00 kN/m², ação variável de 2,50 kN/m² e parcela de alvenaria de 1,34 kN/m², resultando em 7,84 kN/m².

<figure class="diagram"><svg viewBox="0 0 480 270" role="img" aria-label="Esquema quadrado da laje L3 de 4,60 metros em cada direção"><defs><pattern id="slab" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M12 0H0V12" stroke="#a9ac9f" stroke-width=".5" fill="none"/></pattern></defs><rect x="130" y="25" width="200" height="200" fill="url(#slab)" stroke="#465b49" stroke-width="2"/><g fill="none" stroke="#94654c"><path d="M130 239H330M130 233v12M330 233v12M111 25V225M105 25h12M105 225h12"/><path d="M230 125h58m-7-4 7 4-7 4M230 125v-58m-4 7 4-7 4 7" stroke-width="1.5"/></g><g fill="currentColor" font-size="13"><text x="230" y="256" text-anchor="middle">4,60 m</text><text x="98" y="125" transform="rotate(-90 98 125)" text-anchor="middle">4,60 m</text><text x="297" y="129">x</text><text x="234" y="63">y</text><text x="343" y="40">L3</text><text x="343" y="58">h = 12 cm</text></g></svg><figcaption>Representação geométrica do painel L3; não é uma planta de fôrmas.</figcaption></figure>

Para o caso de apoio utilizado no memorial, os coeficientes de Czerny são iguais a 22,70 nas duas direções. A conferência do momento por unidade de largura fornece

<div class="formula" markdown="0">$$m_x=m_y=\frac{q l_x^2}{22{,}70}=\frac{7{,}84(4{,}60)^2}{22{,}70}=7{,}31\ \mathrm{kN\,m/m}.$$</div>

Com o fator de ponderação de 1,4 adotado no estudo, o momento de cálculo correspondente é aproximadamente 10,23 kN·m/m. A igualdade dos momentos decorre da simetria do painel e das condições do modelo; não é uma propriedade de toda laje quadrada.

## Do momento à armadura

No modelo de seção retangular em flexão simples, utilizando largura unitária e bloco de compressão equivalente, o equilíbrio de momentos pode ser expresso por

<div class="formula" markdown="0">$$M_d=\alpha_c\eta_c f_{cd}\,b\lambda x\left(d-\frac{\lambda x}{2}\right).$$</div>

A determinação de x permite obter o braço de alavanca e, sob a hipótese de tensão conhecida na armadura tracionada,

<div class="formula" markdown="0">$$A_s=\frac{M_d}{\sigma_s(d-\lambda x/2)}.$$</div>

O memorial adota concreto C30, aço CA-50 e largura de cálculo de 100 cm. No detalhamento de L3, as áreas de aço positivas adotadas são de 2,82 e 3,08 cm²/m, nas direções x e y, respectivamente. A diferença entre as áreas, mesmo para momentos iguais, é compatível com alturas úteis distintas quando as camadas de barras se sobrepõem; essa condição precisa ser conferida na seção.

### Conferência geométrica do espaçamento

Para uma barra de diâmetro 6,3 mm, a área nominal é

<div class="formula" markdown="0">$$A_\phi=\frac{\pi (0{,}63)^2}{4}=0{,}3117\ \mathrm{cm^2}.$$</div>

Com os espaçamentos de 11 cm e 10 cm registrados no detalhamento, obtêm-se, respectivamente, 2,83 e 3,12 cm²/m de aço fornecido em uma faixa de um metro. Os valores superam as áreas adotadas no memorial para essas duas direções. Esta é uma conferência geométrica independente, não uma validação integral do dimensionamento.

## Detalhamento e verificações

A análise de lajes não termina com a determinação de áreas de aço. É necessário compatibilizar momentos nos apoios comuns, verificar armaduras mínimas, espaçamentos, ancoragem, cobrimento e condições de serviço. As áreas de aço aqui apresentadas pertencem ao estudo acadêmico e não constituem especificação executiva.

## Referências

ARAÚJO, G. B. L. *Memorial de cálculo — lajes*. CV716A, FECFAU/UNICAMP, 2026.

ALMEIDA, L. C.; TRAUTWEIN, L. M.; BUTTIGNOL, T. E. T. *Estruturas de concreto armado I: lajes armadas em duas direções*. Material didático, FECFAU/UNICAMP, 2024.

[Flexão em concreto armado](/notas/concreto-armado/) · [Trabalhos acadêmicos](/trabalhos/).
