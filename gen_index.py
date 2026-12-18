#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

_site = B.cms.fetch_site()
_home = _site.get("home", {})

TEASER_SM_SRC = B.img_src(B.cms.media_url(_home.get("teaser_sm")))
TEASER_LG_SRC = B.img_src(B.cms.media_url(_home.get("teaser_lg")))

GALLERY = [
    (B.cms.media_url(g.get("image")), g.get("cap_en", ""), g.get("cap_ja", ""), g.get("cap_zh", ""))
    for g in (_home.get("gallery") or [])
]
gallery_html = "\n".join(
    f"""  <a class="img-cap sr" href="projects.html">
    <img src="{B.img_src(path)}" alt="{cap_en}">
    <span class="cap f-latin t-en">{cap_en}</span>
    <span class="cap f-gothic t-ja">{cap_ja}</span>
    <span class="cap f-gothic t-zh">{cap_zh}</span>
  </a>"""
    for path, cap_en, cap_ja, cap_zh in GALLERY
)

# three featured past cases — now CMS-driven via each project's featured_home/featured_order fields
# (see build_site.FEATURED_HOME_SLUGS), replacing the old hardcoded CASE_SLUGS list.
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

case_html = "\n".join(_case_row(s) for s in B.FEATURED_HOME_SLUGS if s in _by_slug)

BODY = f"""
<main>
<section class="home-about-preview" style="padding-top:34px;">
  <a class="home-about-img sm img-cap" href="about.html">
    <img src="{TEASER_SM_SRC}" alt="SITES fieldwork, tidal rock shelf">
    <span class="cap f-latin t-en">{_home.get('teaser_sm_cap_en', '')}</span>
    <span class="cap f-gothic t-ja">{_home.get('teaser_sm_cap_ja', '')}</span>
    <span class="cap f-gothic t-zh">{_home.get('teaser_sm_cap_zh', '')}</span>
  </a>
  <div class="home-about-text">
    <a class="home-about-img lg img-cap" href="about.html">
      <img src="{TEASER_LG_SRC}" alt="SITES fieldwork, Azumino">
      <span class="cap f-latin t-en">{_home.get('teaser_lg_cap_en', '')}</span>
      <span class="cap f-gothic t-ja">{_home.get('teaser_lg_cap_ja', '')}</span>
      <span class="cap f-gothic t-zh">{_home.get('teaser_lg_cap_zh', '')}</span>
    </a>
  </div>
</section>
<section class="home-gallery">
{gallery_html}
</section>
<section class="home-statement-row">
  <div class="statement-block">
    <p class="t-en f-latin">{_home.get('statement_en', '')}</p>
    <p class="t-ja f-mincho">{_home.get('statement_ja', '')}</p>
    <p class="t-zh f-mincho">{_home.get('statement_zh', '')}</p>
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
