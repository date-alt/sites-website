#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the 5-page SITES site: index/about/projects/member/contact."""
import base64
import re
import cms

with open("new_logo_raw.svg", "r", encoding="utf-8") as f:
    LOGO_RAW = f.read().strip()
LOGO_SVG = LOGO_RAW.replace(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 283.46 283.46">',
    '<svg class="logo-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 283.46 283.46" style="width:100%;max-width:220px;height:auto;display:block;fill:currentColor;">'
)

def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")

def img_src(path_or_url):
    """An <img src="..."> value. A microCMS (or any remote) URL is used as-is;
    a local file path is base64-inlined. This is how CMS-managed content images
    (people, projects, home gallery/teaser) are told apart from the handful of
    code-level static assets (logo, hero carousel, tagline, favicon) that stay
    base64-inlined via b64() directly."""
    if isinstance(path_or_url, str) and path_or_url.startswith("http"):
        return path_or_url
    return f"data:image/jpeg;base64,{b64(path_or_url)}"

TAGLINE_EN_B64 = b64("tagline_en.png")
TAGLINE_JA_B64 = b64("tagline_ja.png")
TAGLINE_ZH_B64 = b64("tagline_zh.png")

# "Today's Songs" bar minimize/reopen icons (user-supplied artwork), inlined as base64 PNGs
# rather than kept as separate asset files, matching how the tagline/logo images above are
# handled -- keeps this single build_site.py the only file that needs transferring. Both are
# pure black-on-transparent icons; a CSS filter:invert(1) is used where they're displayed
# (the dark bar/buttons) to render them white.
ICON_SONGBAR_CLOSE_B64 = "iVBORw0KGgoAAAANSUhEUgAAAIAAAACACAYAAADDPmHLAAALaUlEQVR42u2de5RVVR3HP3cAn+CLR5b5KJ9pmooaoiJmujBQdKELFYRE0tKw1NS0FJWMiEjRfCAioAmJAeKDQAhKC4K0LPNVWpmmoagoKggD0x/7bOfHnt/cO3Pn3nPP43fWmjVnzZw5c8/+fs4+++z9+31/0LgVou+TgOui/Q7YluatALSP9m8HRkf7deGBddGBo4CG6Ot8gyAz4l8jdB0R6f0xBO2i732iA9YB9dH+1w2C1Is/MtJyvdC1e6A9dcBmwE8UCIYbBKnbvPjfE3quj/avjH5fFxLjxwA3RQd+JCAYahCkTvzLxJ2/LtofGYz3mnQbvku4VYFgsEGQGvEvVsQfJY4pFHt2eAjuEBBsiPZPNwgSL/6FivijWyK+BsFdAQQbgVODf2hb7Td/Q56viD+2NeJrENwdQFAPnGw9QeLu/HMjneojrRqAG8Vov0AZrxJ+pDhNQLAxIqyfQZAY8Ycp4v+sLeKHEBSAGQEEHwEn2OOg5t3+EEX82yohfghBHTBLQNAArAWOMwhqJv6gSIcNQpOJlRQfMVHkZ5fmBBB8CBxjEMTe7Q9UxJ8S6FXRzZ+0A/CI6AEagPeBXgZBbOIPiISX4v+8muITrCJtDswPIHgP6GkQVL3b7x897zcK8afHIX4IwZbAwgCCVcAXDYKqid83er+X4t8fDNZj2TwEWwGLAwjeBg4xCCre7fcJ3sAagNlisFeI+4N5CDoCjwcQrAQONAgqJv6XgTXB4PuhqGcoaAEecUOwDbA0gGAFsL9B0GbxewMfBOLPxS3f11T8EILtgOUBBK8D+xoEZYt/FLA6aNNHo0F4IsQniCzZAXgy+MCvAnuHESi2lRS/Z/RmJdtyUTT4JknihxB0AZ4KPvh/gD2sJ2ix+IcB7wRt+Ftg66SKH0LwCeDp4AL+BXzWeoKS4ncH3gra7ndAp6SLH0LwKeC54EJeAnY1CJoV/0DgzaDN/gBsmxbxQwg+DbwQXNDfo58bBJuKv3/05iTb6o/A9mkTP4RgF+DF4MKei3qIvEPgr/1zwGtBG/0Z6JxW8cML/Ew0BpAX+LdorJBXCPydv1f0piTb5i9At6y0jb+APaK3gfBCu+YQAtkmLys3xo5ZaxNP+94K7X8SXV27HImv9YrPZ/nR6CHYV3neLcfNJGYdgmLjon8AO2e9DYqNeJem8XWnDPF3Ut6MXgJ2y0svKN95V6Z5wqMM8T8JPBtc87/J4QRZsVmv3+DiDLICQbHZ0VeAPfP6JiTnvVcFDbOQBC96VGh95L/APnmfCym28jWfBC57lrlC+kRwbf8D9rPFsU0boBcuulg21CMkKPCB8mIklgXX9AZwgImvQ3AMTaNfHhSJjXUpEn8bYIkSKneQid/y+DffcLNEdlJdCsTvCDwWXMM7wKEmfvkRsDNqEf5coUjpVUAPE791EPTDZSFLCKbFmQBRhvhbAAuUhJkjTHzKSoQ4GZcFI1Og7k4YBP5zbA7MU1Lmjjbx2waBlgd3VzUyYNuYL/mwkjR7rIlfvUzYO2oMQZ1wUnkg8E5YCxxv4lcWgkGKEcKtNYJAvpHMNOOM+B4HQxUIbooZAvkmcp9inXOiiV9dCM5RIPhpOU5YbRAf4N7APGsDcIqJH8/j4DwBgbdD+3GVIZDOaVMV+7zTzDQrXgguUDzxflglCKT4kxQDzTNM/No8Dr6lQHBdhbthKf4ExUL3LOv2a9sTXKJAcHWFegIp/i2K+Geb+MmA4HIFgivbKI4Uf7xio/816/aT741/WZkQyIIL45TzWiGNhEIwUhHr4lZCIMUfo5xvhHX7JLpEyihFtAtbccf681yvnOciEz8dEIxWxCtVBEv+/bXK319q4qcDAj9w0+ofnVsEAi/sVYr4V5j46ewJblRe3YYpEPjjr1DeJq4y8dPdE9ysQDBEQOCFvVQR/1oTPxsQ3K5AcKY49iJF/OtjWmCyLSYI7lTm8E+icXVRij/GxM8mBFOE2A3ia6PoGcaZ+NmEIFzHrxcA+P2bSUasoW1VfjtYIoRfLzKQoDEVzTayOV08GHhXlMBbH+2vwCWk2Kif7MYPnKF0+3J/DS41zSDI4J1/WjTYk6Hld7JpObwGXHJqb4MgW+KfomQYTRMDvrlBRs9q4EiDIBvd/olKjuF94vWwgMvpezSA4F3gcIMg3Xf+V5Qs45kiqaMQFMFapKR0H2YQpFP84yMhpfhzmimy5CHYGufLLyF4CzjYIEiX+F/CJWfKwd3DJYos+Z91wtnVSQjeBL5gEKRD/KNp6jU0j5YZTvnfbYvz6Q+NnT5vECRb/CNp6ja2IBrktdRyzh+zPc6vX57rNZy1u0GQQPF7RCN3KdhiyjOd9ItHnXFm1qG5415W6yBZ4h+Kq1gqhXocZ9ZUrtmkF7crztZenvtlYHfrCZIh/kE09RxegrNpa6vTqIdgR+CZ4H/8E2f5bj1BDcU/AGe8KIVZRqP1fF2FXb6fVyzedzEIqIkF637RyFwK8iTOmrXSHsP+f+6MK3oVFnnYySCIV/x9cGbLUoincKbM1RLCn3NXnL+//N/P4KzgDYIYxN+TprWHniaeAlT+3LvjfP7Dz9DNIIi/4Z+N+e6TIL6ilHrrYhBUp8F3i0bessFfoDZFKNsXeRQ9UaVxSK7F1wZfL9Z4BN6+yGB0WU6KYNWsBnFS3sGLvY5Wai4i1+JrEzByFq5dguYkDqZp/aPHaNtsZK7F7wb8NWjQV0nmPHyxKenFGSuCRRy269oizOu4opNJfa7KRalVzaxIFgyC0ne+tgy7AldsMumLL3JZenVwDb8infWPYr3ztUCMtEXjyMCUD4JrKRWVlGvxOwG/V+Lxuqdw2dV/1mNpGpr2QDNxibkWXwvGXEW6I3K14FR/bb9MSRGsWMTfEvi1EpPfMwMBFzI8fV0QofyLhBfBiqXahpaQsRo4KkPRNv4aTqJpgsq9CS2CFYv4m0UjYyl+VvPyOhRJUZuaJ0+COpGn/1AwOMp6Zm6HIkmqk/IAgR/wtANmK3V28pCb3z5IU5cQTMgyBAUBwP2B+OuAvjmKsPXXeJZS+uaWLEIgJz2mB+LXA/1zGF7tHwdnKxCMzxIEUvx7lCJLA3IcW+8hGK5AkAmnMmnPNlkpsjTQPPc/Bv8bShGsVHsVSvEnKgaNZ5r4TSAYoRhW/iCNEJSyaB1iKVXNQqBZ1l6TpvYqZdI8zMQvCYFmWv39NPQEUvwbWunVb1tp2/rvJvnmkS6cY8uo1mFbywpXfCeJEEjxf1SkXo91+62HQCtd8+2ktWexYk2XmPhtvqm04lXfTEKPWihRru1yE79i7TsmibULtYKNlaraaVvTgfU4ZWA9vFYQFCvZerUVXKgaBOOVV+uvxg1BsaLNo+zOrzoEWhHrwXFB0L5I2fbRdufHBsEEZXr99GpD4E98gSL+WBM/dggmKQtsp1YLAn/C85RVqxtM/JpBMDWAoB4Xd1jRx7A/0TnKurUVWUpOESwfZLMeZ5FfkZ7Aiz9UEf82Ez8REBRw9Q/CGMsT2gqB/8NBSgDjRBM/cbGWMwMI1uKyksp6HHjxByohzJNN/MRB4GcN5wSh9h/irPNbBYE/cICI3fMnvIccZrKQnnyLDrgMZJls8z7Qq6UQ+AP6R897mcY03cRPTcbVvACC94AjSkHgf9FPSWSckedExhQm3G4BLFSyrXs0B4H/QR+lyNIsS2VOJQRb4fyJJARvA4eEEPgB33G4/Dw5iHhQTPCY+OmDoCPOqUxCsBJnsb8JBL0VJ4u55mmTCQi2obFYtofgDRo9l+iLq48nD5hPy4os2ZYOCLbDuZeGpW8OB1ga/GIRzrXDfO2yBcEONFrvrRHjOzqLwcICnF+PiU8mLfi6AMsjrWcLF1O6AlNwNm0mfvaNtyf7Xv7/lR/GrcR79WAAAAAASUVORK5CYII="
ICON_SONGBAR_REOPEN_B64 = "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"

# TOP-page hero: ~5 images that crossfade, each with its own caption and the
# approximate coordinates of where it was shot (the geo readout in the nav
# cycles in step with the image).
HERO_IMAGES = [
    ("hero_new.jpg",
     "Stratified tidal rock shelf — SITES fieldwork", "層状の干潟の岩棚 — SITESフィールドワーク",
     "35.1239°N, 140.2983°E", "https://www.google.com/maps/@35.1239,140.2983,13z"),
    ("photo_library/azumino-421_fieldwork-candid.jpg",
     "Fieldwork, Azumino", "フィールドワーク、安曇野",
     "36.3295°N, 137.8749°E", "https://www.google.com/maps/@36.3295,137.8749,12z"),
    ("photo_library/azumino-435_fieldwork-group.jpg",
     "Fieldwork briefing, Azumino", "フィールドワーク打合せ、安曇野",
     "36.3012°N, 137.8963°E", "https://www.google.com/maps/@36.3012,137.8963,12z"),
    ("photo_library/sites_sns-01_tideflat-post.jpg",
     "Low tide, Boso coast", "干潮時、房総の海岸",
     "35.0696°N, 140.3467°E", "https://www.google.com/maps/@35.0696,140.3467,13z"),
    ("photo_library/sites_sns-20_ruin-to-ocean.jpg",
     "A concrete ruin meets the sea", "海へ還るコンクリートの跡",
     "33.4700°N, 135.7700°E", "https://www.google.com/maps/@33.4700,135.7700,12z"),
]

def hero_carousel(entries, display=2.0, fade_s=0.5):
    """CSS-crossfade hero: each slide is an (img, caption) pair that fades as a unit, so the
    hover-revealed caption always matches whichever image is currently visible. Also emits a tiny
    script that steps the #heroGeo coordinate readout in sync with the active slide.
    display: seconds each image holds fully visible. fade_s: seconds of crossfade between images."""
    n = len(entries)
    dur = n * (display + fade_s)
    hold = 100.0 / n
    fade = fade_s / dur * 100.0
    _carousel_seq[0] += 1
    cid = f"hero{_carousel_seq[0]}"
    slides, rules = [], []
    for i, (path, cap_en, cap_ja, geo_label, geo_url) in enumerate(entries):
        kf = f"{cid}i{i}"
        stops = {0.0: 0, 100.0: 0}
        if i == 0:
            stops[0.0] = 1
        else:
            b_in = i * hold
            stops[round(b_in - fade / 2, 3)] = 0
            stops[round(b_in + fade / 2, 3)] = 1
        if i == n - 1:
            stops[100.0] = 1
        else:
            b_out = (i + 1) * hold
            stops[round(b_out - fade / 2, 3)] = 1
            stops[round(b_out + fade / 2, 3)] = 0
        body = "".join(f"{pct:.3f}%{{opacity:{op}}}" for pct, op in sorted(stops.items()))
        rules.append(f"@keyframes {kf}{{{body}}}")
        slides.append(f"""<div class="hero-slide" style="animation:{kf} {dur}s ease-in-out infinite;">
      <img src="data:image/jpeg;base64,{b64(path)}" alt="{cap_en}">
      <span class="cap f-latin t-en">{cap_en}</span>
      <span class="cap f-gothic t-ja">{cap_ja}</span>
    </div>""")
    geo_js = ",".join(f'["{lbl}","{url}"]' for _, _, _, lbl, url in entries)
    step_ms = int(dur * 1000 / n)
    script = f"""<script>
document.addEventListener('DOMContentLoaded', function(){{
  var geos=[{geo_js}];
  var el=document.getElementById('heroGeo');
  if(!el||!geos.length) return;
  var i=0;
  function apply(){{ el.textContent=geos[i][0]; el.href=geos[i][1]; }}
  apply();
  setInterval(function(){{ i=(i+1)%geos.length; apply(); }}, {step_ms});
}});
</script>"""
    return f'<div class="hero-box img-cap">{"".join(slides)}</div><style>{"".join(rules)}</style>{script}'

FAVICON_SVG = LOGO_RAW.replace(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 283.46 283.46">',
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 283.46 283.46" fill="#111110">'
)
FAVICON_B64 = base64.b64encode(FAVICON_SVG.encode("utf-8")).decode("ascii")

# ---------------------------------------------------------------- shared data: PROJECT・RESEARCH list
# Sourced from microCMS at build time (projects API). Shape kept identical to the old hardcoded
# list so every downstream consumer (gen_projects.py, gen_project_details.py, project_detail_page)
# needs no further changes:
# (title, tags(list of built/proposal/research), category_en, desc_ja, desc_en, desc_zh, credit, slug, images(list, first=thumb))
_CMS_PROJECTS = cms.fetch_projects()
_CMS_SITE = cms.fetch_site()

PROJECTS = [
    (
        p.get("title", ""),
        p.get("tags", []) or [],
        p.get("category", ""),
        p.get("summary_ja", ""),
        p.get("summary_en", ""),
        p.get("summary_zh", ""),
        p.get("credit", ""),
        p["id"],
        [cms.media_url(img) for img in (p.get("images") or [])],
    )
    for p in _CMS_PROJECTS
]

# Home-page featured cases, replacing the old hardcoded CASE_SLUGS list — now CMS-editable via
# each project's featured_home/featured_order fields.
FEATURED_HOME_SLUGS = [
    p["id"] for p in sorted(
        (p for p in _CMS_PROJECTS if p.get("featured_home")),
        key=lambda p: p.get("featured_order") or 0,
    )
]

def project_filter_tags(tags):
    out = []
    if "research" in tags:
        out.append("research")
    if "built" in tags or "proposal" in tags:
        out.append("project")
    return out or ["project"]

# ---------------------------------------------------------------- CSS crossfade carousel
_carousel_seq = [0]

def carousel(paths, alt="", dur=None):
    """A CSS-only crossfade carousel. 1 image -> static. 2+ -> looping crossfade, no JS.
    dur scales with image count (~4.2s per image) unless explicitly overridden, so a
    carousel with many images doesn't flip faster than one with few."""
    if len(paths) <= 1:
        return f'<div class="carousel"><img src="{img_src(paths[0])}" alt="{alt}"></div>'
    _carousel_seq[0] += 1
    cid = f"cs{_carousel_seq[0]}"
    n = len(paths)
    if dur is None:
        dur = n * 4.2
    hold = 100.0 / n
    fade = min(hold * 0.35, 10.0)
    imgs, rules = [], []
    for i, p in enumerate(paths):
        kf = f"{cid}i{i}"
        stops = {0.0: 0, 100.0: 0}
        # fade IN at the boundary before this image (skipped for the first image, which starts visible)
        if i == 0:
            stops[0.0] = 1
        else:
            b_in = i * hold
            stops[round(b_in - fade / 2, 3)] = 0
            stops[round(b_in + fade / 2, 3)] = 1
        # fade OUT at the boundary after this image (skipped for the last image, which holds to the loop seam)
        if i == n - 1:
            stops[100.0] = 1
        else:
            b_out = (i + 1) * hold
            stops[round(b_out - fade / 2, 3)] = 1
            stops[round(b_out + fade / 2, 3)] = 0
        body = "".join(f"{pct:.3f}%{{opacity:{op}}}" for pct, op in sorted(stops.items()))
        rules.append(f"@keyframes {kf}{{{body}}}")
        imgs.append(
            f'<img src="{img_src(p)}" alt="{alt}" '
            f'style="animation:{kf} {dur}s ease-in-out infinite;">'
        )
    return f'<div class="carousel">{"".join(imgs)}<style>{"".join(rules)}</style></div>'

# ---------------------------------------------------------------- shared CSS
SHARED_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Zen+Old+Mincho:wght@400;600;700;900&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap');

:root{
  --paper:#FFFFFF; --ink:#111110; --ink-soft:#66645C; --line:#E4E1D8;
  --sideb:#AE2217; --sideb-ink:#F3E7E4;
  --bar-bg:#121212; --bar-ink:#F2F2F0; --bar-soft:#9A9A96;
  --embed-h:100px; /* the Spotify card's fixed, always-clipped height -- Spotify's compact
     embed only ships at a native 152px, scaled down here with CSS transform (see
     .sideb-embed) to this slimmer height. Kept separate from --bar-h below: the embed's own
     height must stay pinned to this constant, never to the bar's total (varying) height. */
  --bar-h:100px; /* the WHOLE bar's on-screen footprint, used for the page's bottom padding
     and the masthead's min-height. This varies (desktop: one row = --embed-h; narrow screens:
     caption stacked above the embed = taller), so SONGBAR_SCRIPT keeps it in sync with the
     bar's real, measured height at runtime -- this value is just the pre-JS default. */
  /* ---- one weight pair, one 3-step size scale: the only type tokens used site-wide ---- */
  --fw-reg:400; --fw-bold:400; /* one weight site-wide, per Date's instruction — kept as two names so nothing needs renaming if this ever changes */
  --fs-xs:.75rem;  /* extra-small: footer, tags, credits, fine print */
  --fs-sm:.875rem; /* small: description copy — bios, ledes, paragraphs */
  --fs-md:1.5rem;  /* medium: every heading and link, site-wide — no exceptions */
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){ --paper:#0A0A09; --ink:#F1EEE5; --ink-soft:#9D9A90; --line:#2A2924; --sideb:#D9594A; }
}
:root[data-theme="dark"]{ --paper:#0A0A09; --ink:#F1EEE5; --ink-soft:#9D9A90; --line:#2A2924; --sideb:#D9594A; }

*{box-sizing:border-box;}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Zen Kaku Gothic New","Hiragino Sans",sans-serif;font-weight:var(--fw-reg);font-size:var(--fs-sm);line-height:1.7;width:100%;overflow-x:hidden;}
body.is-home{padding-bottom:var(--bar-h);}
a{color:inherit;text-decoration:none;}
.f-latin{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;}
.f-mincho{font-family:"Zen Old Mincho",serif;}
.f-gothic{font-family:"Zen Kaku Gothic New","Hiragino Sans",sans-serif;}
.f-serif-en{font-family:Georgia,"Times New Roman",Times,serif;}

html[data-lang="en"] .t-ja,html[data-lang="en"] .t-zh{display:none!important;}
html[data-lang="ja"] .t-en,html[data-lang="ja"] .t-zh{display:none!important;}
html[data-lang="zh"] .t-en,html[data-lang="zh"] .t-ja{display:none!important;}

/* JA/ZH modes keep the Latin typeface across the board, rather than switching back to the JP gothic/mincho faces */
html[data-lang="ja"] body, html[data-lang="zh"] body,
html[data-lang="ja"] .f-gothic, html[data-lang="zh"] .f-gothic,
html[data-lang="ja"] .f-mincho, html[data-lang="zh"] .f-mincho{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;}

@media (prefers-reduced-motion: reduce){ *{animation-duration:.001ms!important;transition-duration:.001ms!important;} }

/* ---------- masthead (logo / tagline / hero / nav / lang) ---------- */
:root{ --logo-h:220px; }
@media (max-width:720px){ :root{ --logo-h:140px; } }
.masthead{display:flex;flex-direction:column;padding:26px 24px 0;}
.is-home .masthead{min-height:calc(100vh - var(--bar-h));}
.mast-top{display:flex;justify-content:space-between;align-items:flex-start;gap:40px;flex-wrap:wrap;}
.is-home .mast-top{flex:1;}
.mast-brand{flex:0 0 auto;max-width:300px;}
.mast-brand .logo{display:block;margin-bottom:10px;max-width:var(--logo-h);}
.mast-brand .tagline-img{display:block;width:100%;max-width:var(--logo-h);height:auto;margin:0;}
@media (prefers-color-scheme: dark){ :root:not([data-theme="light"]) .tagline-img{ filter:invert(1); } }
:root[data-theme="dark"] .tagline-img{ filter:invert(1); }
.mast-hero{flex:1 1 420px;display:flex;flex-direction:column;align-items:flex-end;max-width:960px;}
.hero-box{position:relative;width:100%;height:var(--logo-h);overflow:hidden;border:1px solid var(--line);background:var(--line);}
.hero-box .hero-slide{position:absolute;inset:0;}
.hero-box .hero-slide img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .8s ease;}
.hero-box:hover .hero-slide img{filter:grayscale(1);}
.mast-bottom{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;padding:24px 0 34px;}
.is-home .mast-bottom{margin-top:auto;}
.masthead nav ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px;}
.masthead nav a,.mast-geo,.lang-toggle{
  font-weight:var(--fw-reg);font-size:var(--fs-md);line-height:1.38;
}
.masthead nav a{
  display:inline-block;width:max-content;border-bottom:1px solid transparent;
  transition:border-color .3s,color .3s;
}
.masthead nav a:hover{color:var(--sideb);border-color:currentColor;}
.masthead nav a.active{color:var(--sideb);border-color:var(--sideb);}
.mast-geo{color:var(--ink);border-bottom:1px solid transparent;transition:color .3s,border-color .3s;white-space:nowrap;}
.mast-geo:hover{color:var(--sideb);border-color:var(--sideb);}
.lang-toggle{
  background:none;border:none;
  padding:0;color:var(--ink-soft);text-align:right;
}
.lang-toggle button{background:none;border:none;padding:0;margin:0;font:inherit;color:inherit;cursor:pointer;}
.lang-toggle .l-en,.lang-toggle .l-ja,.lang-toggle .l-zh{color:var(--ink-soft);transition:color .25s;}
html[data-lang="en"] .lang-toggle .l-en{color:var(--ink);}
html[data-lang="ja"] .lang-toggle .l-ja{color:var(--ink);}
html[data-lang="zh"] .lang-toggle .l-zh{color:var(--ink);}
@media (max-width:720px){
  .masthead{padding:20px 20px 0;}
  .mast-top{gap:22px;}
  .mast-brand{max-width:220px;}
  .mast-bottom{gap:14px;}
}

/* ---------- masthead entrance animation ---------- */
@keyframes riseIn{from{opacity:0;transform:translateY(14px);}to{opacity:1;transform:translateY(0);}}
.reveal{animation:riseIn .7s cubic-bezier(.19,1,.22,1) both;}

/* ---------- custom cursor: a site-marker (dot + 45°-NW leader line) ---------- */
html.pin-cursor,html.pin-cursor *{cursor:none;}
.site-cursor{position:fixed;top:0;left:0;width:0;height:0;pointer-events:none;z-index:9999;opacity:0;transition:opacity .2s ease;}
.site-cursor.is-on{opacity:1;}
.site-cursor .pin-dot{position:absolute;top:20px;left:20px;width:16px;height:16px;border-radius:50%;background:#000;}
.site-cursor .pin-line{position:absolute;top:-1px;left:0;width:40px;height:2px;background:#000;transform-origin:0 50%;transform:rotate(45deg);}

/* ---------- scroll-triggered reveal (IntersectionObserver adds .in-view) ---------- */
.sr{opacity:0;transform:translateY(28px);transition:opacity .8s cubic-bezier(.19,1,.22,1),transform .8s cubic-bezier(.19,1,.22,1);}
.sr.in-view{opacity:1;transform:translateY(0);}
.home-gallery .sr:nth-child(2){transition-delay:.08s;}
.home-gallery .sr:nth-child(3){transition-delay:.16s;}
.home-gallery .sr:nth-child(4){transition-delay:.24s;}

/* ---------- hover captions on photographs ---------- */
.img-cap{position:relative;}
.img-cap .cap{
  position:absolute;left:0;right:0;bottom:0;padding:16px 14px 10px;
  background:linear-gradient(to top, rgba(10,10,9,.72), rgba(10,10,9,0));
  color:#F2F2F0;font-size:var(--fs-xs);line-height:1.4;
  opacity:0;transform:translateY(6px);transition:opacity .35s ease,transform .35s ease;pointer-events:none;
}
.img-cap:hover .cap,.img-cap:focus-visible .cap{opacity:1;transform:translateY(0);}

/* ---------- generic page content wrapper ---------- */
main{padding:0 24px 50px;}
@media (max-width:720px){ main{padding:0 20px 40px;} }
body:not(.is-home) main{padding-top:30px;}
@media (max-width:720px){ body:not(.is-home) main{padding-top:20px;} }

/* ---------- statement / headline blocks ---------- */
.statement-block{padding:28px 0 48px;max-width:900px;}
.statement-block p{font-size:var(--fs-sm);font-weight:var(--fw-reg);line-height:1.55;margin:0 0 16px;}
.statement-block.lede p{font-size:var(--fs-md);}

/* ---------- homepage: About teaser ---------- */
.home-about-preview{display:flex;gap:24px;align-items:flex-end;padding:22px 0 0;border-top:1px solid var(--line);flex-wrap:wrap;}
.home-about-img{display:block;overflow:hidden;border:1px solid var(--line);background:var(--line);flex:0 0 auto;}
.home-about-img img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .8s ease;}
.home-about-img:hover img{filter:grayscale(1);}
.home-about-img.sm{width:200px;aspect-ratio:3/4;}
.home-about-text{flex:1 1 320px;display:flex;flex-direction:column;align-items:flex-end;gap:10px;}
.home-about-head{font-size:var(--fs-md);font-weight:var(--fw-bold);border-bottom:1px solid currentColor;}
.home-about-head:hover{color:var(--sideb);}
.home-about-img.lg{width:100%;max-width:560px;aspect-ratio:3/2;}
@media (max-width:720px){ .home-about-preview{flex-direction:column;align-items:flex-start;} .home-about-text{align-items:flex-start;} .home-about-img.lg{max-width:100%;} }

/* ---------- homepage: fieldwork photo strip ---------- */
.home-gallery{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:30px 0 10px;}
.home-gallery .img-cap{aspect-ratio:3/4;border:1px solid var(--line);background:var(--line);display:block;}
.home-gallery .img-cap img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .8s ease;}
.home-gallery .img-cap:hover img{filter:grayscale(1);}
@media (max-width:760px){ .home-gallery{grid-template-columns:repeat(2,1fr);} }

/* ---------- homepage: statement + About SITES link (right corner) ---------- */
.home-statement-row{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-top:10px;}
.home-statement-row .statement-block{flex:1 1 420px;padding:16px 0 20px;margin:0;}
.home-statement-row .statement-block p{font-size:var(--fs-md);}
.home-about-link{flex:0 0 auto;font-size:var(--fs-md);font-weight:var(--fw-bold);border-bottom:1px solid currentColor;white-space:nowrap;padding-bottom:3px;}
.home-about-link:hover{color:var(--sideb);}

/* ---------- homepage: case studies (text left, crossfade carousel right, static caption below image) ---------- */
.case-list{display:flex;flex-direction:column;gap:12px;padding:16px 0 20px;border-top:1px solid var(--line);margin-top:36px;}
.case-row{display:grid;grid-template-columns:minmax(260px,45%) 1fr;gap:40px;align-items:start;padding-top:40px;border-top:1px solid var(--line);}
.case-row:first-child{border-top:none;padding-top:8px;}
.case-text{padding-top:6px;}
.case-text p{font-size:var(--fs-sm);color:var(--ink-soft);margin:0;line-height:1.7;}
.case-media .carousel{aspect-ratio:3/1;}
.case-cap{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap;padding-top:16px;}
.case-title{font-size:var(--fs-md);font-weight:var(--fw-bold);}
.case-link{font-size:var(--fs-md);border-bottom:1px solid currentColor;white-space:nowrap;}
.case-link:hover{color:var(--sideb);}
@media (max-width:760px){
  .case-row{grid-template-columns:1fr;gap:16px;}
  .case-media .carousel{aspect-ratio:2/1;}
}

/* ---------- CSS crossfade carousel (shared: homepage cases + project detail hero) ---------- */
.carousel{position:relative;width:100%;overflow:hidden;border:1px solid var(--line);background:var(--line);}
.carousel img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .8s ease;}
.carousel:hover img{filter:grayscale(1);}

/* ---------- about hero photo ---------- */
.about-photo{margin:0 0 6px;}
.about-photo .img-cap{aspect-ratio:2/1;border:1px solid var(--line);background:var(--line);display:block;}
.about-photo .img-cap img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .8s ease;}
.about-photo .img-cap:hover img{filter:grayscale(1);}
.about-photo .cap-row{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap;padding-top:14px;font-size:var(--fs-xs);color:var(--ink-soft);}
@media (max-width:760px){ .about-photo .img-cap{aspect-ratio:4/3;} }

/* ---------- principal cards (ABOUT short / MEMBER full) ---------- */
.principals{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;padding-bottom:52px;border-top:1px solid var(--line);padding-top:44px;}
@media (max-width:860px){ .principals{grid-template-columns:1fr;} }
.principal .mono,.principal .portrait{width:100%;aspect-ratio:1/1;border:1px solid var(--line);margin-bottom:20px;display:block;overflow:hidden;}
.principal .mono{display:flex;align-items:center;justify-content:center;font-size:clamp(3rem,8vw,7rem);font-weight:var(--fw-bold);background:var(--paper);}
.principal .portrait img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .6s ease;}
.principal .portrait:hover img{filter:grayscale(1);}
.principal .name-ja{font-size:var(--fs-md);font-weight:var(--fw-bold);margin:0 0 2px;}
.principal .name-en{font-size:var(--fs-md);font-weight:var(--fw-bold);color:var(--ink);margin:0 0 10px;letter-spacing:.02em;}
.principal .role{font-size:var(--fs-xs);letter-spacing:.06em;color:var(--sideb);margin:0 0 14px;text-transform:uppercase;}
.principal .bio{font-size:var(--fs-sm);color:var(--ink);margin:0 0 14px;}
.principal .timeline,.principal .awards{font-size:var(--fs-xs);color:var(--ink-soft);margin:0 0 10px;}
.principal .timeline b,.principal .awards b{display:block;color:var(--ink);font-size:var(--fs-xs);font-weight:var(--fw-bold);letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px;}

.fellows-head{font-size:var(--fs-xs);letter-spacing:.04em;color:var(--ink-soft);margin:44px 0 16px;border-top:1px solid var(--line);padding-top:22px;}
.fellows{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;}
@media (max-width:860px){ .fellows{grid-template-columns:repeat(2,1fr);} }
.fellow .name-ja{font-size:var(--fs-md);font-weight:var(--fw-bold);margin:0 0 2px;}
.fellow .role{font-size:var(--fs-xs);color:var(--ink-soft);margin:0;}

/* ---------- company profile table (ABOUT, bottom) ---------- */
.company-profile{margin-top:60px;padding-top:4px;}
.company-profile h2{font-size:var(--fs-md);font-weight:var(--fw-bold);margin:0 0 28px;}
.cp-row{display:flex;gap:24px;padding:30px 0;border-top:1px solid var(--line);flex-wrap:wrap;align-items:flex-start;}
.cp-row:last-child{border-bottom:1px solid var(--line);}
.cp-label{flex:0 0 200px;color:var(--ink-soft);font-size:var(--fs-xs);letter-spacing:.02em;}
.cp-value{flex:1 1 320px;font-size:var(--fs-xs);line-height:1.9;}
@media (max-width:620px){ .cp-row{padding:22px 0;} .cp-label{flex-basis:100%;margin-bottom:8px;} .cp-value{flex-basis:100%;} }

/* ---------- PROJECT・RESEARCH list + filter ---------- */
.filter-row{display:flex;gap:10px;flex-wrap:wrap;padding:28px 0 32px;border-top:1px solid var(--line);margin-top:10px;}
.filter-btn{
  font-size:var(--fs-xs);letter-spacing:.06em;text-transform:uppercase;padding:7px 16px;border:1px solid var(--line);
  background:none;color:var(--ink-soft);cursor:pointer;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-weight:var(--fw-reg);
}
.filter-btn.active{background:var(--ink);color:var(--paper);border-color:var(--ink);}
.proj-list{display:flex;flex-direction:column;border-top:1px solid var(--line);margin-top:10px;}
.proj-row{display:grid;grid-template-columns:440px 1fr;gap:32px;align-items:stretch;padding:36px 0;border-bottom:1px solid var(--line);}
.proj-row:first-child{padding-top:28px;}
.proj-row.is-hidden{display:none;}
.proj-thumb{display:block;width:100%;aspect-ratio:3/1;overflow:hidden;border:1px solid var(--line);background:var(--line);}
.proj-thumb img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .6s ease;}
.proj-row:hover .proj-thumb img{filter:grayscale(1);}
.proj-row-content{display:flex;gap:28px;min-width:0;}
.proj-row-main{display:flex;flex-direction:column;justify-content:space-between;min-width:0;flex:1 1 auto;}
.proj-row-side{display:flex;flex-direction:column;justify-content:space-between;align-items:flex-end;flex:0 0 auto;}
.proj-row .p-title{display:block;font-size:var(--fs-md);font-weight:var(--fw-bold);}
.proj-row .p-desc{display:block;font-size:var(--fs-sm);color:var(--ink-soft);min-width:0;}
.proj-row .p-desc b{color:var(--ink);font-weight:var(--fw-bold);}
.proj-row .p-tag{font-size:var(--fs-xs);letter-spacing:.07em;text-transform:uppercase;color:var(--sideb);white-space:nowrap;}
.proj-row .p-view{font-size:var(--fs-md);border-bottom:1px solid currentColor;white-space:nowrap;padding-bottom:1px;}
.proj-row:hover .p-view{color:var(--sideb);}
@media (max-width:900px){ .proj-row{grid-template-columns:300px 1fr;} }
@media (max-width:620px){ .proj-row{grid-template-columns:1fr;padding:28px 0;} .proj-thumb{aspect-ratio:2/1;} .proj-row-content{flex-direction:column;gap:14px;} .proj-row-side{flex-direction:row;justify-content:space-between;align-items:center;width:100%;} }

/* ---------- PROJECT・RESEARCH detail page ---------- */
.back-link{display:inline-block;font-size:var(--fs-xs);letter-spacing:.04em;color:var(--ink-soft);border-bottom:1px solid var(--line);margin:18px 0 20px;}
.back-link:hover{color:var(--sideb);border-color:var(--sideb);}
.proj-detail-hero{margin-bottom:22px;}
.proj-detail-hero .carousel{aspect-ratio:16/10;}
.proj-detail-head{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap;border-top:1px solid var(--line);padding-top:14px;padding-bottom:14px;}
.proj-detail-head .p-title{font-size:var(--fs-md);font-weight:var(--fw-bold);margin:0;}
.proj-detail-head .p-tag{font-size:var(--fs-xs);letter-spacing:.07em;text-transform:uppercase;color:var(--sideb);white-space:nowrap;}
.proj-detail-row{display:grid;grid-template-columns:minmax(260px,45%) 1fr;gap:48px;align-items:start;padding:34px 0;border-top:1px solid var(--line);}
.proj-detail-row:first-child{border-top:none;padding-top:10px;}
.proj-detail-row.solo{grid-template-columns:1fr;}
.proj-detail-row .pd-media{display:block;aspect-ratio:4/3;overflow:hidden;border:1px solid var(--line);background:var(--line);}
.proj-detail-row .pd-media img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(0) contrast(1.04);transition:filter .6s ease;}
.proj-detail-row .pd-media:hover img{filter:grayscale(1);}
.proj-detail-row .pd-text{max-width:640px;}
.proj-detail-row .pd-text h2{font-size:var(--fs-md);font-weight:var(--fw-bold);margin:0 0 12px;}
.proj-detail-row .pd-text p{font-size:var(--fs-sm);margin:0 0 16px;}
.proj-detail-row .pd-text .p-credit{font-size:var(--fs-xs);color:var(--ink-soft);}
.proj-detail-kicker{font-size:var(--fs-md);font-weight:var(--fw-bold);margin:0 0 14px;}
@media (max-width:860px){ .proj-detail-row{grid-template-columns:1fr;gap:20px;} }
.proj-detail-credits{max-width:900px;padding:24px 0 44px;border-top:1px solid var(--line);margin-top:4px;}
.proj-detail-credits h4{font-size:var(--fs-xs);font-weight:var(--fw-bold);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-soft);margin:0 0 14px;}
.proj-detail-credits .cr-row{display:flex;gap:18px;font-size:var(--fs-xs);padding:5px 0;flex-wrap:wrap;border-bottom:1px solid var(--line);}
.proj-detail-credits .cr-role{flex:0 0 190px;color:var(--ink-soft);letter-spacing:.04em;text-transform:uppercase;}
@media (max-width:620px){ .proj-detail-credits .cr-role{flex-basis:140px;} }

/* ---------- CONTACT ---------- */
.contact-lede{padding:28px 0 44px;border-top:1px solid var(--line);margin-top:10px;}
.contact-lede p{font-size:var(--fs-md);margin:0 0 10px;max-width:760px;}
.contact-lede a.mail{font-size:var(--fs-md);font-weight:var(--fw-bold);display:inline-block;padding-bottom:4px;border-bottom:1px solid var(--line);}
.contact-lede a.mail:hover{color:var(--sideb);border-color:var(--sideb);}
.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:30px;padding-bottom:44px;}
@media (max-width:760px){ .contact-grid{grid-template-columns:1fr;} }
.contact-block h4{font-size:var(--fs-xs);font-weight:var(--fw-bold);letter-spacing:.1em;text-transform:uppercase;color:var(--ink-soft);margin:0 0 10px;}
.contact-block a.mail{font-size:var(--fs-md);font-weight:var(--fw-bold);display:inline-block;border-bottom:1px solid var(--line);}
.contact-block a.mail:hover{color:var(--sideb);border-color:var(--sideb);}
.contact-block p{font-size:var(--fs-xs);color:var(--ink-soft);margin-top:8px;}
.contact-foot{border-top:1px solid var(--line);padding:20px 0;font-size:var(--fs-xs);color:var(--ink-soft);}
.contact-foot a{border-bottom:1px solid var(--line);margin-right:18px;}
.contact-foot a:hover{color:var(--sideb);border-color:var(--sideb);}

/* ---------- shared footer (sits above the fixed bottom bar) ---------- */
.site-footer{border-top:1px solid var(--line);margin:0 24px;padding:40px 0 28px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px 28px;}
.sf-col h4{font-size:var(--fs-xs);font-weight:var(--fw-bold);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-soft);margin:0 0 6px;}
.sf-col p,.sf-col a{display:block;font-size:var(--fs-xs);margin:0 0 2px;color:var(--ink);}
.sf-col a{border-bottom:1px solid var(--line);width:max-content;}
.sf-col a:hover{color:var(--sideb);border-color:var(--sideb);}
.sf-copy{grid-column:1/-1;margin-top:10px;padding-top:12px;border-top:1px solid var(--line);font-size:var(--fs-xs);color:var(--ink-soft);}
@media (max-width:760px){ .site-footer{grid-template-columns:repeat(2,1fr);margin:0 20px;} }

/* ---------- SIDE B RADIO bottom bar: "Today's Songs" caption + the real Spotify embed.
   Visible by default (no collapse-by-default — that was tried and rejected). A single button
   (.sideb-min-btn) both collapses and reopens it: the bar is pinned to the right edge and its
   WIDTH animates between full and a narrow strip containing just that button -- content
   (.sideb-content) shrinks away to the left and is clipped, rather than the whole bar sliding
   off-screen, so the button stays reachable and the bar's height never changes. ---------- */
.sideb-bar{
  position:fixed;right:0;left:auto;bottom:0;z-index:50;width:100%;max-width:100vw;height:var(--bar-h);
  background:var(--bar-bg);color:var(--bar-ink);display:flex;align-items:stretch;overflow:hidden;
  transition:width .35s ease;
}
.sideb-bar.is-min{ width:64px; }
/* While collapsing/collapsed, force every wrap-capable layout inside .sideb-content back to a
   single line: content doesn't actually need to FIT the shrunk width, it just needs to overflow
   past it horizontally so overflow:hidden clips it cleanly -- without this, the squeezed width
   makes flex-wrap kick in (caption/divider/embed wrapping onto extra lines, or, on mobile,
   caption's own child spans wrapping), which inflates the bar's height instead of leaving it
   untouched as the design calls for. */
.sideb-bar.is-min .sideb-content, .sideb-bar.is-min .sideb-caption{ flex-wrap:nowrap; }
.sideb-content{flex:1;min-width:0;overflow:hidden;display:flex;flex-wrap:wrap;align-items:stretch;align-self:flex-start;}
.sideb-caption{flex:0 0 auto;width:clamp(190px,22vw,300px);display:flex;flex-direction:column;justify-content:center;gap:2px;padding:14px 24px;font-size:var(--fs-xs);min-width:0;}
.sideb-playlist-link{color:inherit;opacity:.75;}
.sideb-divider{flex:0 0 1px;background:#2c2c29;margin:14px 0;}
.sideb-widget{flex:1;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:0 16px;min-width:0;}
.sideb-embed{flex:1 1 240px;min-width:0;position:relative;overflow:hidden;padding:0 16px;display:flex;align-items:center;height:var(--embed-h);}
.sideb-embed iframe{height:152px;flex:none;display:block;border:0;border-radius:12px;transform-origin:left center;}
.sideb-min-btn{flex:0 0 64px;width:64px;align-self:stretch;border-radius:0;background:transparent;border:none;border-left:1px solid #2c2c29;color:var(--bar-soft);position:relative;cursor:pointer;perspective:240px;}
.sideb-min-btn:hover{opacity:.8;}
/* Icon swap is a 3D "card flip": both icons sit stacked in the exact same spot (centered via the
   translate(-50%,-50%) half of the transform), each rotated 180deg out of phase on the Y axis, with
   backface-visibility:hidden so only the icon currently facing the viewer is visible. Toggling
   .is-min just flips which one is at rotateY(0) vs rotateY(180) -- the CSS transition on transform
   animates the rotation (and the icon-swap "seam" lands at the edge-on 90deg midpoint, same as the
   classic flip-card effect), so no JS timing is needed beyond the existing class toggle. */
.sideb-min-icon{position:absolute;top:50%;left:50%;width:18px;height:18px;display:block;filter:invert(1);backface-visibility:hidden;transition:transform .5s ease;}
.sideb-icon-close{transform:translate(-50%,-50%) rotateY(0deg);}
.sideb-icon-reopen{transform:translate(-50%,-50%) rotateY(180deg);}
.sideb-bar.is-min .sideb-icon-close{transform:translate(-50%,-50%) rotateY(-180deg);}
.sideb-bar.is-min .sideb-icon-reopen{transform:translate(-50%,-50%) rotateY(0deg);}
@media (max-width:860px){
  .sideb-caption{flex:0 0 100%;width:auto;flex-direction:row;flex-wrap:wrap;align-items:baseline;justify-content:flex-start;column-gap:8px;padding:10px 20px 4px;}
  .sideb-divider{display:none;}
  .sideb-embed{padding:0 12px;}
}
.sideb-left{display:flex;align-items:center;gap:12px;min-width:0;}
.sideb-icon{width:36px;height:36px;border-radius:4px;background:#272725;display:flex;align-items:center;justify-content:center;font-family:"Zen Old Mincho",serif;font-weight:var(--fw-reg);font-size:var(--fs-xs);flex:0 0 auto;}
.sideb-meta{min-width:0;}
.sideb-track{font-weight:var(--fw-reg);font-size:var(--fs-xs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block;}
.sideb-sub{font-size:var(--fs-xs);color:var(--bar-soft);display:flex;align-items:center;gap:8px;margin-top:2px;}
.sideb-pill{font-size:var(--fs-xs);letter-spacing:.06em;text-transform:uppercase;border:1px solid #3a3a37;color:var(--bar-soft);padding:1px 6px;border-radius:3px;}
.sideb-right{display:flex;align-items:center;gap:20px;}
.sideb-play{width:26px;height:26px;border-radius:50%;background:var(--bar-ink);color:var(--bar-bg);display:flex;align-items:center;justify-content:center;font-size:var(--fs-xs);flex:0 0 auto;}
@media (max-width:620px){ .sideb-sub{display:none;} }
"""

def masthead(active, home=False, hero=False):
    nav_items = [
        ("index.html", "HOME"),
        ("about.html", "ABOUT"),
        ("projects.html", "PROJECT・RESEARCH"),
        ("member.html", "MEMBER"),
        ("contact.html", "CONTACT"),
    ]
    nav_html = "\n".join(
        f'      <li class="reveal" style="animation-delay:{240+i*70}ms"><a href="{href}"{" class=\"active\"" if label==active else ""}>{label}</a></li>'
        for i, (href, label) in enumerate(nav_items)
    )
    hero_html = ""
    geo_html = ""
    if hero:
        hero_html = f"""
    <div class="mast-hero reveal" style="animation-delay:160ms">
      {hero_carousel(HERO_IMAGES)}
    </div>"""
        first_label = HERO_IMAGES[0][3]
        first_url = HERO_IMAGES[0][4]
        geo_html = f'<a class="mast-geo f-latin reveal" id="heroGeo" style="animation-delay:560ms" href="{first_url}" target="_blank" rel="noopener">{first_label}</a>'
    return f"""<header class="masthead">
  <div class="mast-top">
    <div class="mast-brand">
      <a href="index.html" class="logo reveal" style="animation-delay:0ms">{LOGO_SVG}</a>
      <img class="tagline-img t-en reveal" style="animation-delay:80ms" src="data:image/png;base64,{TAGLINE_EN_B64}" alt="SITES Urban Design Collaboratives">
      <img class="tagline-img t-ja reveal" style="animation-delay:80ms" src="data:image/png;base64,{TAGLINE_JA_B64}" alt="サイツ都市研究所">
      <img class="tagline-img t-zh reveal" style="animation-delay:80ms" src="data:image/png;base64,{TAGLINE_ZH_B64}" alt="SITES都市研究所">
    </div>{hero_html}
  </div>
  <div class="mast-bottom">
    <nav>
      <ul class="f-latin">
{nav_html}
      </ul>
    </nav>
    {geo_html}
    <div class="lang-toggle f-latin reveal" style="animation-delay:640ms" id="langToggle" role="group" aria-label="Switch language">
      <button type="button" class="l-en" data-lang-set="en">EN</button> / <button type="button" class="l-ja" data-lang-set="ja">JA</button> / <button type="button" class="l-zh" data-lang-set="zh">CN</button>
    </div>
  </div>
</header>
<div class="site-cursor" id="siteCursor"><span class="pin-dot"></span><span class="pin-line"></span></div>"""

_SPOTIFY_TRACK_RE = re.compile(r"/track/([A-Za-z0-9]+)")

_BAR_H_PX = 100  # keep in sync with --bar-h in the CSS above


def _bottom_bar_html(site):
    """CMS-driven "Today's Songs" bar content. siteGlobal.today_songs is a single text field
    holding up to three ／-delimited parts — who selected it, today's Spotify track URL, and
    (optional) a link to the ongoing "SITES Playlist" people can dig through for more — matching
    the same flat-delimited convention already used for timeline/awards text. The song title and
    artist aren't entered separately: the real Spotify embed already shows them on its own, so
    typing them again in the CMS would just be a second, driftable copy of what Spotify itself
    displays. When the URL resolves to a real Spotify track id, this is the real deal: the
    official Spotify embed (iframe), which actually plays (30s preview for logged-out
    visitors, full playback for visitors logged into Spotify in that browser) — not a fake
    player mockup. Falls back to a plain Spotify link when the field is empty or isn't a
    recognizable track URL."""
    g = (site or {}).get("global", {}) or {}
    raw = (g.get("today_songs") or "").strip()
    parts = [p.strip() for p in raw.split("／")] if raw else []
    selected_by = parts[0] if len(parts) > 0 and parts[0] else "［メンバー名］"
    track_url = parts[1] if len(parts) > 1 and parts[1] else ""
    playlist_url = parts[2] if len(parts) > 2 and parts[2] else ""
    m = _SPOTIFY_TRACK_RE.search(track_url)
    track_id = m.group(1) if m else None

    # This caption is always in English, regardless of the site's active language (JA/ZH) --
    # unlike the rest of the site, it does not use .t-en/.t-ja/.t-zh spans, so it is never hidden
    # by the html[data-lang=...] language-toggle rules (which only ever hide .t-en/.t-ja/.t-zh).
    playlist_link_caption = (
        f'<span class="f-latin"><a class="sideb-playlist-link" href="{playlist_url}" target="_blank" rel="noopener">SITES Playlist &#8594;</a></span>'
        if playlist_url else ""
    )

    if track_id:
        # Spotify's compact embed only ships at a native 152px — scaled down to --bar-h with a
        # CSS transform (see .sideb-embed) so the bar itself can stay slim. The iframe's width
        # is intentionally NOT fixed here: SONGBAR_SCRIPT measures the embed container at
        # runtime and sets a native width such that, after this same scale is applied, the
        # visible card exactly fills the available row (rather than sitting as a small,
        # left-aligned box with dead space beside it). 300/152 below is just the initial
        # server-rendered size so there's something sane before that JS runs.
        _scale = _BAR_H_PX / 152
        widget_html = f"""  <div class="sideb-embed">
    <iframe style="transform:scale({_scale:.4f})" src="https://open.spotify.com/embed/track/{track_id}?utm_source=generator&amp;theme=0" width="300" height="152" frameborder="0" allowfullscreen allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" title="Today's Song — selected by {selected_by}"></iframe>
  </div>"""
    else:
        widget_html = f"""  <a class="sideb-widget" href="https://open.spotify.com/" target="_blank" rel="noopener" style="color:inherit;">
    <span class="sideb-left">
      <span class="sideb-icon">S</span>
      <span class="sideb-meta">
        <span class="sideb-track f-mincho">Spotifyリンク未設定</span>
      </span>
    </span>
    <span class="sideb-right">
      <span class="sideb-play">&#9654;</span>
    </span>
  </a>"""

    return f"""<div class="sideb-bar" id="sidebBar">
  <div class="sideb-content">
    <div class="sideb-caption">
      <span class="f-latin">Today's Song</span>
      <span class="f-latin">Selected by {selected_by}</span>
      {playlist_link_caption}
    </div>
    <div class="sideb-divider"></div>
{widget_html}
  </div>
  <button type="button" class="sideb-min-btn" id="sidebMinBtn" aria-label="Toggle Today's Song" title="Today's Song">
    <img class="sideb-min-icon sideb-icon-close" src="data:image/png;base64,{ICON_SONGBAR_CLOSE_B64}" alt="" width="16" height="16">
    <img class="sideb-min-icon sideb-icon-reopen" src="data:image/png;base64,{ICON_SONGBAR_REOPEN_B64}" alt="" width="20" height="20">
  </button>
</div>"""

BOTTOM_BAR = _bottom_bar_html(_CMS_SITE)

SONGBAR_SCRIPT = """<script>
(function(){
  var KEY = 'sites-songbar-min';
  var bar = document.getElementById('sidebBar');
  var minBtn = document.getElementById('sidebMinBtn');
  if(!bar) return;
  function setMin(min){
    bar.classList.toggle('is-min', min);
    try{ localStorage.setItem(KEY, min ? '1' : '0'); }catch(e){}
  }
  var saved = null;
  try{ saved = localStorage.getItem(KEY); }catch(e){}
  setMin(saved === '1');
  if(minBtn) minBtn.addEventListener('click', function(){ setMin(!bar.classList.contains('is-min')); });

  // Keep the Spotify embed's visible width filling its row instead of sitting as a small,
  // fixed-size box with dead space beside it: give the iframe a larger NATIVE width (before
  // the CSS transform:scale() that shrinks it down to --bar-h) so that, once scaled, its
  // visible size exactly matches the space available -- same trick as the height, just
  // solved for width instead of assuming a fixed 300px.
  var embed = bar.querySelector('.sideb-embed');
  var iframe = embed && embed.querySelector('iframe');
  var SCALE = __BAR_H_PX__ / 152;
  function resizeEmbed(){
    if(!embed || !iframe || bar.classList.contains('is-min')) return;
    var cs = getComputedStyle(embed);
    var avail = embed.clientWidth - (parseFloat(cs.paddingLeft)||0) - (parseFloat(cs.paddingRight)||0);
    if(avail <= 0) return;
    iframe.style.width = Math.round(avail / SCALE) + 'px';
  }
  resizeEmbed();
  window.addEventListener('resize', resizeEmbed);
  window.addEventListener('orientationchange', resizeEmbed);

  // The bar's real height varies (desktop: one row; narrow screens: caption stacked above the
  // embed), so keep --bar-h (used for the bar's own CSS height, the page's bottom padding, and
  // the masthead's min-height) matched to .sideb-content's natural, EXPANDED height -- measured
  // with the is-min class briefly removed if it's set (e.g. restored minimized from a previous
  // visit), so the measurement always reflects the true expanded layout, never the squeezed
  // one. The bar's width is CSS-transitioned, so removing the class and reading layout in the
  // same tick would otherwise catch mid-transition (still-squeezed) values; transitions are
  // disabled for the duration of this toggle so both the removal and the restore apply
  // instantly, with a forced reflow (reading offsetWidth) between each style change -- all
  // still synchronous and before the next paint, so there's no visible flash either way.
  var content = bar.querySelector('.sideb-content');
  function syncBarHeight(){
    if(!content) return;
    var wasMin = bar.classList.contains('is-min');
    var h;
    if(wasMin){
      bar.style.transition = 'none';
      bar.classList.remove('is-min');
      void bar.offsetWidth;
      h = content.offsetHeight;
      bar.classList.add('is-min');
      void bar.offsetWidth;
      bar.style.transition = '';
    } else {
      h = content.offsetHeight;
    }
    document.documentElement.style.setProperty('--bar-h', h + 'px');
  }
  syncBarHeight();
  window.addEventListener('resize', syncBarHeight);
  window.addEventListener('load', function(){ resizeEmbed(); syncBarHeight(); });
})();
</script>""".replace("__BAR_H_PX__", str(_BAR_H_PX))

FOOTER = """<footer class="site-footer">
  <div class="sf-col">
    <h4 class="f-latin t-en">Contact</h4><h4 class="f-gothic t-ja">お問い合わせ</h4><h4 class="f-gothic t-zh">联系方式</h4>
    <a class="f-latin" href="mailto:info@sites-ud.com">info@sites-ud.com</a>
  </div>
  <div class="sf-col">
    <h4 class="f-latin t-en">Studio</h4><h4 class="f-gothic t-ja">所在地</h4><h4 class="f-gothic t-zh">工作室</h4>
    <p class="f-gothic t-ja">株式会社SITES都市研究所</p>
    <p class="f-latin t-en">SITES Urban Design Collaboratives, Inc.</p>
    <p class="f-gothic t-zh">SITES都市研究所有限公司</p>
    <p class="f-gothic t-ja">本店：東京都渋谷区神南1-11-4 FPGリンクス神南5階</p>
    <p class="f-latin t-en">FPG Links Jinnan 5F, 1-11-4 Jinnan, Shibuya-ku, Tokyo</p>
    <p class="f-gothic t-zh">总部：日本东京都涩谷区神南1-11-4 FPG Links神南5楼</p>
  </div>
  <div class="sf-col">
    <h4 class="f-latin t-en">Elsewhere</h4><h4 class="f-gothic t-ja">SNS</h4><h4 class="f-gothic t-zh">社交媒体</h4>
    <a class="f-latin" href="#">Instagram →</a>
  </div>
  <div class="sf-col">
    <h4 class="f-latin t-en">Menu</h4><h4 class="f-gothic t-ja">メニュー</h4><h4 class="f-gothic t-zh">菜单</h4>
    <a class="f-latin" href="index.html">HOME</a>
    <a class="f-latin" href="about.html">ABOUT</a>
    <a class="f-latin" href="projects.html">PROJECT・RESEARCH</a>
    <a class="f-latin" href="member.html">MEMBER</a>
    <a class="f-latin" href="contact.html">CONTACT</a>
  </div>
  <p class="sf-copy f-latin">© SITES Urban Design Collaboratives, Inc. 2026 All Rights Reserved.</p>
</footer>"""

LANG_SCRIPT = """<script>
(function(){
  var wrap = document.getElementById('langToggle');
  if(!wrap) return;
  var btns = wrap.querySelectorAll('[data-lang-set]');
  btns.forEach(function(btn){
    btn.addEventListener('click', function(){
      var next = btn.getAttribute('data-lang-set');
      document.documentElement.setAttribute('data-lang', next);
      try{ localStorage.setItem('sites-lang', next); }catch(e){}
    });
  });
})();
</script>"""

# Runs first, synchronously, before any CSS paints — restores the visitor's saved language choice
# so it carries across page navigation instead of resetting to EN every time.
LANG_INIT_SCRIPT = """<script>(function(){try{var l=localStorage.getItem('sites-lang');if(l==='en'||l==='ja'||l==='zh'){document.documentElement.setAttribute('data-lang',l);}}catch(e){}})();</script>"""

CURSOR_SCRIPT = """<script>
(function(){
  var cur = document.getElementById('siteCursor');
  if(!cur) return;
  if(!window.matchMedia || !window.matchMedia('(hover:hover) and (pointer:fine)').matches) return;
  document.documentElement.classList.add('pin-cursor');
  var shown = false;
  window.addEventListener('mousemove', function(e){
    cur.style.transform = 'translate(' + e.clientX + 'px,' + e.clientY + 'px)';
    if(!shown){ cur.classList.add('is-on'); shown = true; }
  }, {passive:true});
  window.addEventListener('mouseleave', function(){ cur.classList.remove('is-on'); });
})();
</script>"""

SCROLL_SCRIPT = """<script>
(function(){
  var els = document.querySelectorAll('.sr');
  if(!els.length) return;
  if(!('IntersectionObserver' in window)){ els.forEach(function(el){ el.classList.add('in-view'); }); return; }
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(entry){
      if(entry.isIntersecting){ entry.target.classList.add('in-view'); io.unobserve(entry.target); }
    });
  }, {threshold:.15, rootMargin:'0px 0px -60px 0px'});
  els.forEach(function(el){ io.observe(el); });
})();
</script>"""

SITE_NAME = "SITES Urban Design Collaboratives"
OG_IMAGE = "og-image.jpg"

def page(title, desc, active, body, home=False, hero=False, extra_head="", footer=True, og_image=None):
    home_class = " is-home" if home else ""
    footer_html = FOOTER if footer else ""
    # "Today's Songs" bottom bar is a homepage-only flourish — sub-pages don't need it.
    bottom_bar_html = BOTTOM_BAR if home else ""
    bottom_bar_script = SONGBAR_SCRIPT if home else ""
    ogimg = og_image or OG_IMAGE
    return f"""<!doctype html><html data-lang="en" data-theme="light"><head>{LANG_INIT_SCRIPT}<meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}html{{scroll-padding-top:env(safe-area-inset-top,0px)}}body{{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}}img{{max-width:100%}}[hidden]:not([hidden=until-found i]){{display:none!important}}</style>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,{FAVICON_B64}">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:search" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ogimg}">
<style>{SHARED_CSS}{extra_head}</style>
</head><body class="{home_class.strip()}">
{masthead(active, home=home, hero=hero)}
{body}
{footer_html}
{bottom_bar_html}
{LANG_SCRIPT}
{CURSOR_SCRIPT}
{SCROLL_SCRIPT}
{bottom_bar_script}
</body></html>"""


# ---------------------------------------------------------------- optional long-form detail content
# Detail-page content (kicker/lead/sections/credits) for every project, sourced from microCMS's
# projects API (sections/credits_detail repeater fields) — this now covers ALL projects, not just
# one hand-written entry, since the full migration populated every project's detail content.
def _cms_extra(p):
    sections = [
        {
            "h_en": s.get("h_en", ""), "h_ja": s.get("h_ja", ""), "h_zh": s.get("h_zh", ""),
            "b_en": s.get("b_en", ""), "b_ja": s.get("b_ja", ""), "b_zh": s.get("b_zh", ""),
        }
        for s in (p.get("sections") or [])
    ]
    credits = [
        (c.get("credit_role", ""), c.get("credit_name", ""))
        for c in (p.get("credits_detail") or [])
    ]
    return {
        "kicker_en": p.get("kicker_en", ""), "kicker_ja": p.get("kicker_ja", ""), "kicker_zh": p.get("kicker_zh", ""),
        "lead_en": p.get("lead_en", ""), "lead_ja": p.get("lead_ja", ""), "lead_zh": p.get("lead_zh", ""),
        "sections": sections,
        "credits": credits,
    }

PROJECT_EXTRAS = {p["id"]: _cms_extra(p) for p in _CMS_PROJECTS}

def _placeholder_extra(title, cat, ja, en, credit, zh=""):
    """Generic placeholder structure for projects without hand-written long-form copy yet.
    Clearly bracketed as provisional, in keeping with the other ［ ］ placeholders already on the site."""
    sections = [
        {"h_en": "Background", "h_ja": "背景", "h_zh": "背景",
         "b_en": "［Placeholder — the brief, the site and the question this project set out to answer will go here.］",
         "b_ja": "［プレースホルダーです。与件・敷地・プロジェクトが設定した問いなどを、ここに記述する想定です。］",
         "b_zh": "［占位内容］项目的任务书、场地与设想解决的问题将在此处说明。"},
        {"h_en": "Approach", "h_ja": "アプローチ", "h_zh": "方法",
         "b_en": "［Placeholder — the design approach and key decisions will be described here.］",
         "b_ja": "［プレースホルダーです。設計上のアプローチや主要な意思決定について記述する想定です。］",
         "b_zh": "［占位内容］设计方法与关键决策将在此处说明。"},
        {"h_en": "Process", "h_ja": "プロセス", "h_zh": "过程",
         "b_en": "［Placeholder — process photos, milestones and collaborators will be detailed here.］",
         "b_ja": "［プレースホルダーです。プロセスの写真やマイルストーン、協働者について記述する想定です。］",
         "b_zh": "［占位内容］过程照片、里程碑与协作者信息将在此处详述。"},
        {"h_en": "Outcome &amp; Next Steps", "h_ja": "成果とこれから", "h_zh": "成果与展望",
         "b_en": "［Placeholder — the outcome so far, and what comes next for this project, will be summarized here.］",
         "b_ja": "［プレースホルダーです。現時点の成果と、このプロジェクトの今後について記述する想定です。］",
         "b_zh": "［占位内容］项目目前的成果，以及接下来的计划，将在此处概述。"},
    ]
    return {
        "kicker_en": f"{cat} — project detail",
        "kicker_ja": f"{cat}｜プロジェクト詳細",
        "kicker_zh": f"{cat}｜项目详情",
        "lead_en": en, "lead_ja": ja, "lead_zh": zh or en,
        "sections": sections,
        "credits": [("Credit", credit)] if credit else [],
    }

def _pd_media(img, title):
    """One image-left panel for a proj-detail-row. Empty string when no image is available,
    letting the row's text side go full width (via the 'solo' modifier class)."""
    if not img:
        return ""
    return f'<div class="pd-media"><img src="{img_src(img)}" alt="{title}" loading="lazy"></div>'

def _detail_rows(intro_html, sections, extra_imgs, title):
    """Builds the full-width image-left/text-right row sequence for a detail page: the intro
    (kicker + lead) as the first row, then one row per section — each paired with a photo when
    one is available, cycling through extra_imgs so a project with many photos (or few) both work."""
    rows = [(intro_html, extra_imgs[0] if extra_imgs else None)]
    for i, sec in enumerate(sections):
        text = f"""<h2 class="f-latin t-en">{sec['h_en']}</h2>
    <h2 class="f-gothic t-ja">{sec['h_ja']}</h2>
    <h2 class="f-gothic t-zh">{sec.get('h_zh', sec['h_en'])}</h2>
    <p class="t-en f-latin">{sec['b_en']}</p>
    <p class="t-ja f-gothic">{sec['b_ja']}</p>
    <p class="t-zh f-gothic">{sec.get('b_zh', sec['b_en'])}</p>"""
        img = extra_imgs[(i + 1) % len(extra_imgs)] if extra_imgs else None
        rows.append((text, img))
    out = []
    for text, img in rows:
        media = _pd_media(img, title)
        solo = " solo" if not media else ""
        out.append(f"""  <div class="proj-detail-row sr{solo}">
    {media}
    <div class="pd-text">
    {text}
    </div>
  </div>""")
    return "\n".join(out)

def project_detail_page(title, tags, cat, ja, en, zh, credit, slug, images):
    cs = carousel(images, alt=title)
    extra = PROJECT_EXTRAS.get(slug) or _placeholder_extra(title, cat, ja, en, credit, zh)
    extra_imgs = images[1:] if len(images) > 1 else images
    intro_html = f"""<p class="proj-detail-kicker f-latin t-en">{extra['kicker_en']}</p>
    <p class="proj-detail-kicker f-gothic t-ja">{extra['kicker_ja']}</p>
    <p class="proj-detail-kicker f-gothic t-zh">{extra.get('kicker_zh', extra['kicker_en'])}</p>
    <p class="t-en f-latin">{extra['lead_en']}</p>
    <p class="t-ja f-gothic">{extra['lead_ja']}</p>
    <p class="t-zh f-gothic">{extra.get('lead_zh', extra['lead_en'])}</p>"""
    rows_html = _detail_rows(intro_html, extra["sections"], extra_imgs, title)
    credit_rows = "\n".join(
        f'    <div class="cr-row f-latin"><span class="cr-role">{role}</span><span>{name}</span></div>'
        for role, name in extra["credits"]
    )
    body = f"""
<main class="proj-detail">
  <a class="back-link f-latin t-en" href="projects.html">&larr; All Projects</a>
  <a class="back-link f-gothic t-ja" href="projects.html">&larr; 一覧へ戻る</a>
  <a class="back-link f-gothic t-zh" href="projects.html">&larr; 返回项目列表</a>
  <div class="proj-detail-hero">{cs}</div>
  <div class="proj-detail-head">
    <h1 class="p-title f-latin">{title}</h1>
    <div class="p-tag f-latin">{cat}</div>
  </div>
{rows_html}
  <div class="proj-detail-credits">
    <h4 class="f-latin t-en">Credits</h4>
    <h4 class="f-gothic t-ja">クレジット</h4>
    <h4 class="f-gothic t-zh">设计团队</h4>
{credit_rows}
  </div>
</main>
"""
    return page(
        title=f"{title} | SITES都市研究所",
        desc=en or ja,
        active="PROJECT・RESEARCH",
        body=body,
    )

print("template module loaded ok")
