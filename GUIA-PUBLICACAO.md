# Verificação da publicação

O repositório usa Jekyll. Em Settings > Pages, confira se a fonte é Deploy from a branch, main, /(root), quando estiver utilizando a publicação padrão. Em Actions, confira o último pages build and deployment e o commit publicado. Se necessário, faça um commit pelo GitHub com uma conta administrativa e e-mail verificado. O teste scripts/check_site.py valida o diretório _site após uma compilação Jekyll. Não adicione .nojekyll, pois o site depende dos layouts Liquid.

Rotas de currículo: /curriculo/ (seleção), /curriculo/profissional/ (resumido), /curriculo/academico/ (detalhado). Ambos os documentos são gerados a partir de _data/curriculo.json. Na impressão, escolha A4, escala 100%, cabeçalhos e rodapés desativados.
