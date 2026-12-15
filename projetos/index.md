---
layout: default
title: Projetos
permalink: /projetos/
lang: pt-BR
---

<p class="kicker">Portfólio técnico</p>

# Projetos e desenvolvimentos



## Análise matricial de estruturas planas
{: #estrutural}

<div class="project"><span class="eyebrow">Desenvolvimento computacional · 2026</span><h3>Método dos deslocamentos</h3><p>Rotinas de análise de pórticos planos com definição de nós, barras, vínculos e carregamentos, montagem de matrizes de rigidez, cálculo de deslocamentos e recuperação de esforços e reações.</p><div class="tags"><span>Métodos matriciais</span><span>Equilíbrio</span><span>Diagramas N, V, M</span></div><a href="{{ '/notas/analise-matricial/' | relative_url }}">Ler formulação técnica →</a></div>

### Programa de análise estrutural em HP Prime

A implementação R19 organiza a resolução em três módulos: método da rigidez direta, verificação de consistência e estabilidade. A entrada contempla coordenadas nodais, barras, carregamentos, molas, deslocamentos prescritos, variações térmicas e rótulas de extremidade. Os resultados incluem matrizes, deslocamentos, reações, esforços e visualização de diagramas.

Na análise de estabilidade, o programa utiliza a convenção \(\mathbf K_t=\mathbf K_e-P\mathbf K_g\) e contempla uma rotina matricial independente e outra associada ao modelo estrutural. A interface permite inspeção dos graus de liberdade e das matrizes intermediárias. Trata-se de uma implementação acadêmica para estudo e conferência de cálculos; sua validação deve ser realizada caso a caso.

[Formulação matricial](/disciplinas/cv715/) · [Estabilidade elástica](/notas/estabilidade-elastica/).

## Automação de verificações de fundações
{: #fundacoes}

<div class="project"><span class="eyebrow">Experiência profissional · 2026</span><h3>Integração de dados e cálculos</h3><p>Desenvolvimento de ferramentas de apoio à organização de carregamentos, combinações de esforços, parâmetros de estacas e perfis geotécnicos, com foco na automatização de verificações e na rastreabilidade de resultados.</p><div class="tags"><span>Planilhas</span><span>Geotecnia</span><span>Automação</span></div></div>

## Rotinas de cálculo estrutural
{: #rotinas}

Estudos computacionais em calculadora HP Prime e planilhas para análise estrutural, concreto armado e concreto protendido, com organização de entradas, etapas de cálculo e resultados.

## Análise espacial e roteirização

Projeto de iniciação científica financiado pelo CNPq, com estudo de risco de roubo e furto de cargas em operações logísticas de última milha.

[Conhecer projeto de pesquisa]({{ '/pesquisa/' | relative_url }})

## Trabalhos acadêmicos
{: #academicos}

[Trabalhos selecionados](/trabalhos/).

<div class="work-list"><article><span>2026</span><div><h3><a href="/trabalhos/pontes/">Análise estrutural de pontes</a></h3><p>Linhas de influência e envoltórias de esforços.</p></div></article><article><span>2026</span><div><h3><a href="/trabalhos/babitonga/">Travessia da Baía da Babitonga</a></h3><p>Concepção e comparação preliminar de alternativas estruturais.</p></div></article></div>

[Consultar notas técnicas]({{ '/notas/' | relative_url }})
