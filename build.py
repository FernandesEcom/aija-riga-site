#!/usr/bin/env python3
"""Gera index.html e produto/*.html a partir de produtos.json. Correr: python3 build.py"""
import json, html, os, shutil

E = html.escape
P = json.load(open('produtos.json'))
CATS = [("earrings", "Earrings", "Drops, studs and hoops for every day and every evening."),
        ("rings", "Rings", "Statement stones, signets and delicate stacking pieces."),
        ("necklaces", "Necklaces", "Pendants and pearls to frame the neckline."),
        ("bracelets", "Bracelets", "Tennis lines, cuffs and stacks made to be layered.")]
BEST = [3, 17, 28, 39, 6, 18, 31, 44]
SINGULAR = {"Earrings": "Earrings", "Rings": "Ring", "Necklaces": "Necklace", "Bracelets": "Bracelet"}
byid = {p["id"]: p for p in P}


def head(title, desc, r):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="{r}img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Nunito:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<div class="announce">New collection in preparation</div>
<header>
  <div class="hdr">
    <a href="{r}index.html" aria-label="Aija Riga"><img src="{r}img/logo.png" alt="Aija Riga" width="700" height="292"></a>
    <nav><ul><li><a href="{r}index.html#bestsellers">Bestsellers</a></li>{''.join(f'<li><a href="{r}index.html#{c}">{t}</a></li>' for c, t, d in CATS)}<li><a href="{r}index.html#about">About</a></li></ul></nav>
  </div>
</header>
'''


def foot(r):
    return f'''<footer>
  <img src="{r}img/logo.png" alt="Aija Riga"><br>
  © 2026 Aija Riga · All rights reserved<br>
  Aija Riga is operated by South Brothers Limited
</footer>
</body>
</html>
'''


def card(p, r):
    return (f'<li><a class="card" href="{r}produto/{p["slug"]}.html"><div class="card__img">'
            f'<img src="{r}{p["images"][0]}" alt="{E(p["name"])}" loading="lazy" width="900" height="900"></div>'
            f'<p class="card__cat">{SINGULAR[p["category"]]}</p><h3 class="card__name">{E(p["name"])}</h3></a></li>')


def index():
    r = ""
    first = {t: [p for p in P if p["category"] == t] for c, t, d in CATS}
    tiles = ''.join(f'<a class="tile" href="#{c}"><img src="{first[t][i]["images"][0]}" alt="{t}" loading="lazy"><span>{t}</span></a>'
                    for (c, t, d), i in zip(CATS, [7, 0, 0, 5]))
    secs = ''.join(f'''
    <section class="coll" id="{c}">
      <div class="coll__head"><h2>{t}</h2><p>{d}</p></div>
      <ul class="grid">{''.join(card(p, r) for p in first[t])}</ul>
    </section>''' for c, t, d in CATS)
    return head("Aija Riga · Jewellery", "Aija Riga: earrings, rings, necklaces and bracelets. Our online boutique is preparing its new collection.", r) + f'''<main id="top">
  <section class="hero">
    <img src="img/hero.webp" alt="Golden Hours, Golden Stacks: gold necklaces and rings by Aija Riga" width="2000" height="750">
    <div class="hero__cta"><a class="btn" href="#bestsellers">Discover</a><a class="btn" href="#bracelets">Bracelets</a></div>
  </section>
  <section class="notice">
    <h2>Our online boutique is taking a short pause</h2>
    <p>We are preparing the next Aija Riga collection. Orders are not being taken online at the moment. Explore the pieces below in the meantime.</p>
  </section>
  <div class="wrap">
    <div class="tiles">{tiles}</div>
    <section class="coll" id="bestsellers">
      <div class="coll__head"><h2>Bestsellers</h2><p>The pieces our customers came back for.</p></div>
      <ul class="grid">{''.join(card(byid[i], r) for i in BEST)}</ul>
    </section>{secs}
  </div>
  <section class="story wrap" id="about" style="padding:0">
    <img src="{byid[29]["images"][0]}" alt="Vintage blue stone pendant" loading="lazy">
    <div>
      <h2>Golden hours, golden stacks</h2>
      <p>Aija Riga is a small jewellery boutique for women who like to layer: a pendant with a story, a ring that catches the light, a bracelet stack for every season.</p>
      <p>Our new collection is on its way.</p>
    </div>
  </section>
</main>
''' + foot(r)


def product(p):
    r = "../"
    cat = next(c for c, t, d in CATS if t == p["category"])
    imgs = p["images"]
    thumbs = ''.join(f'<button type="button" class="{"on" if k == 0 else ""}" data-src="{r}{f}" aria-label="Photo {k+1}"><img src="{r}{f}" alt="" loading="lazy"></button>' for k, f in enumerate(imgs)) if len(imgs) > 1 else ''
    same = [q for q in P if q["category"] == p["category"] and q["id"] != p["id"]]
    k = same.index(next(q for q in same if q["id"] > p["id"])) if any(q["id"] > p["id"] for q in same) else 0
    rel = (same[k:] + same[:k])[:4]
    return head(f'{p["name"]} · Aija Riga', p["description"], r) + f'''<main class="wrap">
  <p class="crumbs"><a href="{r}index.html">Home</a> / <a href="{r}index.html#{cat}">{p["category"]}</a> / {E(p["name"])}</p>
  <div class="pdp">
    <div class="gal">
      <div class="gal__main"><img id="main" src="{r}{imgs[0]}" alt="{E(p["name"])}" width="900" height="900"></div>
      <div class="gal__thumbs">{thumbs}</div>
    </div>
    <div class="info">
      <p class="card__cat">{SINGULAR[p["category"]]}</p>
      <h1>{E(p["name"])}</h1>
      <p class="desc">{E(p["description"])}</p>
      <div class="paused"><strong>Online orders are paused</strong>We are preparing the new Aija Riga collection. This piece is shown for inspiration and is not available to order at the moment.</div>
      <a class="btn btn--dark" href="{r}index.html#{cat}">More {p["category"].lower()}</a>
    </div>
  </div>
  <section class="coll">
    <div class="coll__head"><h2>You may also like</h2></div>
    <ul class="grid">{''.join(card(q, r) for q in rel)}</ul>
  </section>
</main>
<script>
document.querySelectorAll('.gal__thumbs button').forEach(b=>b.addEventListener('click',()=>{{
  document.getElementById('main').src=b.dataset.src;
  document.querySelectorAll('.gal__thumbs button').forEach(x=>x.classList.toggle('on',x===b));
}}));
</script>
''' + foot(r)


if __name__ == "__main__":
    open("index.html", "w").write(index())
    shutil.rmtree("produto", ignore_errors=True)
    os.makedirs("produto")
    for p in P:
        open(f'produto/{p["slug"]}.html', "w").write(product(p))
    print(f"index.html + {len(P)} páginas de produto")
