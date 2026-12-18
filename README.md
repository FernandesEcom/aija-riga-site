# Aija Riga: site montra (aijariga.com)

Site estático (montra sem vendas) para manter o domínio aijariga.com ativo.
Aspeto inspirado no tema Shopify Impulse «ukjoiashktema». O código é próprio e não inclui ficheiros do tema.

- `index.html`: página única, em inglês, sem preços nem carrinho.
- `img/p/`: 32 joias (fotos do catálogo antigo da Aija Riga, 900 px).
- `img/hero.webp`: banner «Golden Hours / Golden Stacks» do tema.
- Alojamento: GitHub Pages. Domínio no Simply: 4 registos A (185.199.108–111.153) + CNAME www → fernandesecom.github.io.

## Produtos (18-12)
- `produtos.json`: 48 joias (nome, categoria, descrição escrita a partir das fotos, imagens em `img/p/NN-k.jpg`).
- `python3 build.py` gera `index.html` e `produto/<slug>.html`. Para mudar produtos ou textos, editar `produtos.json` (ou `build.py`) e correr de novo.
