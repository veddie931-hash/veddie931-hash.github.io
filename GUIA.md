# Manutenção do site acadêmico

Este repositório público contém apenas os textos e o código do site. Os documentos originais e a base de carreira permanecem privados.

## Publicação inicial

Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save.

## Estrutura

- index.md: página principal.
- en/index.md: perfil em inglês.
- notas/index.md: índice de notas técnicas.
- notas/analise-matricial.md: exemplo de nota técnica com equações LaTeX.
- _layouts/default.html: estrutura visual e MathJax.
- assets/css/site.css: estilo responsivo e impressão.
- _config.yml: configuração Jekyll.

Cada novo commit na branch de publicação pode iniciar uma nova compilação do GitHub Pages. MathJax usa CDN; a exibição matemática requer internet.

## Atualização curricular

A sincronização com a planilha ainda não está implementada. Publicar apenas informações verificadas e aprovadas. Não incluir certificados originais, XML do Lattes, credenciais, dados privados ou arquivos internos da empresa.
