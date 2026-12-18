#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

TEASER_SM_B64 = B.b64("teaser_sm.jpg")
TEASER_LG_B64 = B.b64("teaser_lg.jpg")

GALLERY = [
    ("gal1.jpg", "Marker post on the tidal flat", "干潟に立つ標柱", "滩涂上的界桩"),
    ("gal2.jpg", "Fieldwork briefing, Azumino", "安曇野でのフィールドワーク打合せ", "安昙野实地调研简报会"),
    ("gal3.jpg", "Walking the site, Azumino", "敷地を歩く、安曇野", "走访现场，安昙野"),
    ("gal4.jpg", "Kyudo hall, interior detail", "弓道場、内部のディテール", "弓道场，室内细节"),
]
gallery_html = "\n".join(
    f"""  <a class="img-cap sr" href="projects.html">
    <img src="data:image/jpeg;base64,{B.b64(path)}" alt="{cap_en}">
    <span class="cap f-latin t-en">{cap_en}</span>
    <span class="cap f-gothic t-ja">{cap_ja}</span>
    <span class="cap f-gothic t-zh">{cap_zh}</span>
  </a>"""
    for path, cap_en, cap_ja, cap_zh in GALLERY
)

# three featured past cases, each: description left, crossfade carousel right, static caption below image
CASE_SLUGS = ["yongding-pavilion", "textures-of-the-ocean", "ikeda-energy-consortium"]
_by_slug = {p[7]: p for p in B.PROJECTS}  # PROJECTS tuple: (title, tags, cat, ja, en, zh, credit, slug, images)

def _case_row(slug):
    title, tags, cat, ja, en, zh, credit, _slug, images = _by_slug[slug]
    return f"""  <div class="case-row sr">
    <div class="case-text">
      <p class="t-en f-latin">{en}</p>
      <p class="t-ja f-gothic">{ja}</p>
      <p class="t-zh f-gothic">{zh}</p>
    </div>
    <div class="case-media">
      <a href="project-{slug}.html">{B.carousel(images, alt=title)}</a>
      <div class="case-cap">
        <span class="case-title f-latin">{title}</span>
        <a class="case-link f-latin" href="project-{slug}.html">View Detail →</a>
      </div>
    </div>
  </div>"""

case_html = "\n".join(_case_row(s) for s in CASE_SLUGS)

BODY = f"""
<main>
<section class="home-about-preview" style="padding-top:34px;">
  <a class="home-about-img sm img-cap" href="about.html">
    <img src="data:image/jpeg;base64,{TEASER_SM_B64}" alt="SITES fieldwork, tidal rock shelf">
    <span class="cap f-latin t-en">A fisherman reads the tide, Chiba</span>
    <span class="cap f-gothic t-ja">潮を読む漁師、千葉</span>
    <span class="cap f-gothic t-zh">读潮的渔夫，千叶</span>
  </a>
  <div class="home-about-text">
    <a class="home-about-img lg img-cap" href="about.html">
      <img src="data:image/jpeg;base64,{TEASER_LG_B64}" alt="SITES fieldwork, Azumino">
      <span class="cap f-latin t-en">Site visit with the Azumino team</span>
      <span class="cap f-gothic t-ja">安曇野チームとの現地視察</span>
      <span class="cap f-gothic t-zh">与安昙野团队实地考察</span>
    </a>
  </div>
</section>
<section class="home-gallery">
{gallery_html}
</section>
<section class="home-statement-row">
  <div class="statement-block">
    <p class="t-en f-latin">A site is part of a continuous landscape — and part of the history made by the people who live there.</p>
    <p class="t-ja f-mincho">サイト（敷地）は、連続するランドスケープの一部であり、その土地に暮らす人々のつくる歴史の一部である。</p>
    <p class="t-zh f-mincho">场地是连续景观的一部分，也是生活在这片土地上的人们所创造的历史的一部分。</p>
  </div>
  <a class="home-about-link f-latin t-en" href="about.html">About SITES →</a>
  <a class="home-about-link f-gothic t-ja" href="about.html">About SITES →</a>
  <a class="home-about-link f-gothic t-zh" href="about.html">About SITES →</a>
</section>
<section class="case-list">
{case_html}
</section>
</main>
"""

html = B.page(
    title="SITES都市研究所",
    desc="SITES Urban Design Collaboratives — a Tokyo-based research-driven urban design practice spanning landscape, architecture and community. Monotone editorial homepage with a grayscale-to-colour hero photograph, a bilingual EN/JA toggle, and a fixed music bar.",
    active="HOME",
    body=BODY,
    home=True,
    hero=True,
)

with open("index_new.html", "w", encoding="utf-8") as f:
    f.write(html)
print("wrote index_new.html", len(html.encode("utf-8")))
