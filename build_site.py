#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the 5-page SITES site: index/about/projects/member/contact."""
import base64

with open("new_logo_raw.svg", "r", encoding="utf-8") as f:
    LOGO_RAW = f.read().strip()
LOGO_SVG = LOGO_RAW.replace(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 283.46 283.46">',
    '<svg class="logo-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 283.46 283.46" style="width:100%;max-width:220px;height:auto;display:block;fill:currentColor;">'
)

def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")

TAGLINE_EN_B64 = b64("tagline_en.png")
TAGLINE_JA_B64 = b64("tagline_ja.png")
TAGLINE_ZH_B64 = b64("tagline_zh.png")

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
# (title, tags(list of built/proposal/research), category_en, desc_ja, desc_en, credit, slug, images(list, first=thumb))
_FALLBACK_IMGS = ["gal1.jpg", "gal2.jpg", "gal3.jpg", "gal4.jpg", "teaser_sm.jpg", "teaser_lg.jpg",
                   "corner_new.jpg", "photo_library/sites_sns-20_ruin-to-ocean.jpg"]

def _fb(i, n=3):
    pool = _FALLBACK_IMGS
    return [pool[(i + k * 3) % len(pool)] for k in range(n)]

PROJECTS = [
    ("Singing the River — Yong Ding Chang'an Pavilion", ["proposal"], "Architectural Design／Urban Design",
     "北京・永定河沿いに計画する延床約200㎡のパビリオン提案。若手建築家のためのUIA公認国際コンペ「永定長安亭」にて最優秀賞（1等）を受賞。2029年UIA世界大会の先行プロジェクトとして、実現に向けて動いている。",
     "A roughly 200㎡ pavilion proposed along Beijing's Yongding River. “Singing the River” won First Prize in the UIA-endorsed Yong Ding Chang'an Pavilion competition for young architects, and is now moving toward realization as a pilot project for the 2029 UIA World Congress in Beijing.",
     "沿北京永定河规划的建筑面积约200㎡的凉亭提案。在面向青年建筑师的UIA认证国际竞赛「永定长安亭」中荣获最优秀奖（一等奖）。作为2029年UIA世界大会的先导项目，正朝着实现迈进。",
     "Koichi Hirabayashi (lead), Ryota Sunakawa, Yoshiyuki Date — First Prize, UIA Yong Ding Chang'an Pavilion Competition for Young Architects",
     "yongding-pavilion", [
         "photo_library/yongding/06_entrance.jpg", "photo_library/yongding/07_interior.jpg",
         "photo_library/yongding/05_approach.jpg", "photo_library/yongding/08_in-the-rain.jpg",
         "photo_library/yongding/01_elevation.jpg", "photo_library/yongding/09_axon-diagram.jpg",
         "photo_library/yongding/04_section.jpg", "photo_library/yongding/02_layout-plan.jpg",
         "photo_library/yongding/03_floor-plan.jpg", "photo_library/yongding/11_masterplan.jpg",
         "photo_library/yongding/10_site-context.jpg", "photo_library/yongding/12_concept-drawing.jpg",
     ]),

    ("Textures of the Ocean", ["research"], "Research",
     "台湾北東部・馬崗の潮間帯研究。従来の等高線地図の限界への応答として「プールマップ」「テクスチャー・マップ」を開発。",
     "Intertidal research in Magang, Taiwan. Developed a “pool map” and “texture map” in response to the limits of conventional contour mapping.",
     "台湾东北部马岗的潮间带研究。作为对传统等高线地图局限性的回应，开发了「水洼地图」与「纹理地图」。",
     "Ryota Sunakawa, Yoshiyuki Date, Koichi Hirabayashi + Mongtzu Kyo, Marina Sano — Harvard GSD Penny White Project Fund",
     "textures-of-the-ocean", ["magang.jpg"] + _fb(2, n=2)),

    ("EARTH LINEs", ["proposal"], "Urban Design",
     "自動運転・ドローン普及を背景に、不要となる都心道路用地を人と生き物のための「大地のインフラ」へ転換する提案。",
     "A proposal to convert urban road land, made surplus by autonomous driving and drones, into infrastructure shared by people and other living things.",
     "以自动驾驶与无人机普及为背景，将因此变得多余的市中心道路用地转化为人与其他生物共享的「大地基础设施」的提案。",
     "Ryota Sunakawa, Yoshiyuki Date, Koichi Hirabayashi + Ryosuke Nakanishi — 第1回Visional City Design Competition優秀賞／RED SPACE MUTATIONS #1 AWRD優秀賞",
     "earth-lines", _fb(1)),

    ("SITE METABOLISM CONSORTIUM（仮称）", ["proposal", "research"], "Proposal／Research",
     "地方の遊休施設を舞台に、まちづくりとEXPO的な催しを掛け合わせるコンソーシアム構想。GASBON METABOLISMと共同。",
     "A consortium concept pairing community-building with an EXPO-like event at an underused regional facility, with GASBON METABOLISM.",
     "以地方闲置设施为舞台，将社区营造与世博会式活动相结合的联合体构想。与GASBON METABOLISM共同推进。",
     "SITES × GASBON METABOLISM",
     "site-metabolism-consortium", _fb(10)),

    ("Ikeda-machi Energy Consortium", ["proposal", "research"], "Proposal／Research",
     "長野県池田町での弓道場改修（サテライトオフィス化）を起点に、地域主体の小さなエネルギー経済を再編集するリサーチ提案。",
     "Starting from converting a kyudo hall in Ikeda-machi, Nagano into a satellite office, research proposing a locally-led small-scale energy economy.",
     "以长野县池田町弓道场改造（卫星办公室化）为起点，提出由地方主导的小型能源经济再编辑研究提案。",
     "クライアント: Goal Connect株式会社",
     "ikeda-energy-consortium", ["ikeda.jpg", "ikeda_new.jpg"] + _fb(4, n=1)),

    ("黒潮観測帯｜Shina Strata", ["research"], "Research",
     "黒潮が流れる沿岸地域を一つの文化圏として横断的に読み解くリサーチ。沖縄・国頭村の砂を音・温度などのデータと組み合わせ、版築の柱へ変換する。",
     "Research reading the Kuroshio current's coastal regions as one cultural zone, transforming sand from Kunigami, Okinawa into a rammed-earth totem combined with sound and temperature data.",
     "将黑潮流经的沿岸地区作为一个文化圈进行横向解读的研究。将冲绳国头村的沙子与声音、温度等数据相结合，转化为夯土立柱。",
     "",
     "kuroshio-observation-belt", _fb(11)),

    ("YOKOHAMA STREET FURNITURE", ["proposal"], "Product Design／Urban Design",
     "横浜市を舞台にしたストリートファニチャーのデザイン提案。公募によるコンペティションにエントリー。",
     "A proposal for street furniture sited in Yokohama, submitted to an open design competition.",
     "以横滨市为舞台的街道家具设计提案，参加公开招募的设计竞赛。",
     "Ryota Sunakawa",
     "yokohama-street-furniture", _fb(0)),

    ("Ogasawara Research", ["proposal", "research"], "Research",
     "小笠原諸島を対象とするリサーチ・プロジェクトのための助成金申請。ポートフォリオとステートメントを添えて応募。",
     "A grant application for a research project centered on the Ogasawara Islands, submitted with a portfolio and statement.",
     "以小笠原群岛为对象的研究项目助成金申请，附带作品集与陈述书提交。",
     "Ryota Sunakawa",
     "ogasawara-research", _fb(1)),

    ("Bousai Souko Tokyo", ["proposal"], "Architectural Design／Urban Design",
     "東京都内の防災倉庫を対象としたデザイン提案競技へのエントリー。",
     "An entry to a design competition for a disaster-prevention storage facility in Tokyo.",
     "参加以东京都内防灾仓库为对象的设计提案竞赛。",
     "Yoshiyuki Date",
     "bousai-souko-tokyo", _fb(2)),

    ("Oarai", ["research"], "Research",
     "茨城県大洗町を対象としたリサーチプロジェクト。現在準備中。",
     "A research project focused on Oarai, Ibaraki. Currently in preparation.",
     "以茨城县大洗町为对象的研究项目，目前正在筹备中。",
     "Ryota Sunakawa",
     "oarai", _fb(3)),

    ("OTAKI USEFUL TOPOGRAPHY", ["proposal", "research"], "Community Design／Research",
     "千葉県大多喜町「大多喜有用植物苑」との協働プロジェクト。土地との関係を紡ぎ直すリサーチと、2年間にわたる継続的な取り組みを提案。",
     "A collaboration with the Otaki Useful Plant Garden in Otaki, Chiba — research re-weaving ties to the land, proposed as an ongoing two-year engagement.",
     "与千叶县大多喜町「大多喜有用植物苑」的协作项目。提出重新编织与土地关系的研究，以及为期两年的持续性合作构想。",
     "Yoshiyuki Date",
     "otaki-useful-topography", _fb(4)),

    ("HARAJUKU MAKUAI", ["proposal"], "Space Direction／Proposal",
     "原宿における暫定利用の空間コンセプト提案「HARAJUKU MAKUAI（間合い）」。",
     "“HARAJUKU MAKUAI” — a spatial concept proposal for temporary use in Harajuku.",
     "原宿地区临时利用空间概念提案「HARAJUKU MAKUAI（间）」。",
     "Koichi Hirabayashi",
     "harajuku-makuai", _fb(5)),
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
        return f'<div class="carousel"><img src="data:image/jpeg;base64,{b64(paths[0])}" alt="{alt}"></div>'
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
            f'<img src="data:image/jpeg;base64,{b64(p)}" alt="{alt}" '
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
  --bar-h:88px;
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

/* ---------- SIDE B RADIO bottom bar: "Today's Songs" caption + the Spotify-widget-style player ---------- */
.sideb-bar{
  position:fixed;left:0;right:0;bottom:0;z-index:50;height:var(--bar-h);
  background:var(--bar-bg);color:var(--bar-ink);display:flex;align-items:stretch;
}
.sideb-caption{flex:0 0 auto;width:clamp(190px,22vw,300px);display:flex;flex-direction:column;justify-content:center;gap:2px;padding:0 24px;font-size:var(--fs-xs);}
.sideb-divider{flex:0 0 1px;background:#2c2c29;margin:18px 0;}
.sideb-widget{flex:1;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:0 16px;min-width:0;}
@media (max-width:860px){ .sideb-caption,.sideb-divider{display:none;} }
.sideb-left{display:flex;align-items:center;gap:12px;min-width:0;}
.sideb-icon{width:48px;height:48px;border-radius:4px;background:#272725;display:flex;align-items:center;justify-content:center;font-family:"Zen Old Mincho",serif;font-weight:var(--fw-reg);font-size:var(--fs-xs);flex:0 0 auto;}
.sideb-meta{min-width:0;}
.sideb-track{font-weight:var(--fw-reg);font-size:var(--fs-xs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block;}
.sideb-sub{font-size:var(--fs-xs);color:var(--bar-soft);display:flex;align-items:center;gap:8px;margin-top:2px;}
.sideb-pill{font-size:var(--fs-xs);letter-spacing:.06em;text-transform:uppercase;border:1px solid #3a3a37;color:var(--bar-soft);padding:1px 6px;border-radius:3px;}
.sideb-save{font-size:var(--fs-xs);color:var(--bar-soft);display:flex;align-items:center;gap:6px;margin-top:2px;}
.sideb-save .plus{width:14px;height:14px;border-radius:50%;border:1px solid var(--bar-soft);display:inline-flex;align-items:center;justify-content:center;font-size:.6rem;line-height:1;flex:0 0 auto;}
.sideb-right{display:flex;align-items:center;gap:20px;}
.sideb-dots{font-size:var(--fs-xs);color:var(--bar-soft);letter-spacing:1px;}
.sideb-play{width:30px;height:30px;border-radius:50%;background:var(--bar-ink);color:var(--bar-bg);display:flex;align-items:center;justify-content:center;font-size:var(--fs-xs);flex:0 0 auto;}
@media (max-width:620px){ .sideb-sub,.sideb-save{display:none;} }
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

BOTTOM_BAR = """<div class="sideb-bar">
  <div class="sideb-caption">
    <span class="f-latin t-en">Today's Songs&#127911;</span>
    <span class="f-gothic t-ja">今日の選曲&#127911;</span>
    <span class="f-gothic t-zh">今日歌单&#127911;</span>
    <span class="f-latin t-en">Selected by Yoshiyuki</span>
    <span class="f-gothic t-ja">Yoshiyukiセレクト</span>
    <span class="f-gothic t-zh">由Yoshiyuki甄选</span>
  </div>
  <div class="sideb-divider"></div>
  <div class="sideb-widget">
    <a class="sideb-left" href="https://open.spotify.com/" target="_blank" rel="noopener" style="color:inherit;">
      <div class="sideb-icon">S</div>
      <div class="sideb-meta">
        <span class="sideb-track f-mincho">［曲名］ — ［アーティスト名］</span>
        <span class="sideb-sub f-latin"><span class="sideb-pill">Preview</span>［メンバー名］ がセレクト</span>
        <span class="sideb-save f-latin"><span class="plus">&#43;</span>Save on Spotify</span>
      </div>
    </a>
    <div class="sideb-right">
      <span class="sideb-dots">&#8942;</span>
      <div class="sideb-play">&#9654;</div>
    </div>
  </div>
</div>"""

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
  <p class="sf-copy f-latin">© SITES都市研究所</p>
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
</body></html>"""


# ---------------------------------------------------------------- optional long-form detail content
# Only projects with real source copy get the long-form treatment; everything else falls back to the
# short lede + single credit line already in PROJECTS. Add an entry here when more source text arrives.
PROJECT_EXTRAS = {
    "yongding-pavilion": {
        "kicker_en": "First Prize, UIA Yong Ding Chang'an Pavilion Competition for Young Architects",
        "kicker_ja": "UIA永定長安亭国際コンペ（若手建築家部門）最優秀賞（1等）",
        "kicker_zh": "UIA永定长安亭国际竞赛（青年建筑师组）最优秀奖（一等奖）",
        "lead_en": "A roughly 200㎡ pavilion proposed along Beijing's Yongding River. “Singing the River” won First Prize in the UIA-endorsed Yong Ding Chang'an Pavilion competition for young architects, and is now moving toward realization as a pilot project for the 2029 UIA World Congress in Beijing.",
        "lead_ja": "北京・永定河沿いに計画する延床約200㎡のパビリオン提案。若手建築家のためのUIA公認国際コンペ「永定長安亭」にて最優秀賞（1等）を受賞。2029年UIA世界大会の先行プロジェクトとして、実現に向けて動いている。",
        "lead_zh": "沿北京永定河规划的建筑面积约200㎡的凉亭提案。「永定河之歌」在面向青年建筑师的UIA认证国际竞赛「永定长安亭」中荣获最优秀奖（一等奖），作为2029年UIA世界大会的先导项目，正朝着实现迈进。",
        "sections": [
            {
                "h_en": "Site: the memory of an ancient river",
                "h_ja": "敷地 — 古い川の記憶",
                "h_zh": "场地 — 古老河流的记忆",
                "b_en": "The site sits where Chang'an Avenue meets the Yongding River's historic floodplain, on a heritage trail that threads together Shijingshan Mountain, the Beihuiji Temple imperial stele, and a chain of post-industrial ponds. The pavilion is conceived as a new gate connecting the city and nature — the masterplan links these historical memory sites, binding the area's past and future together along the river's edge.",
                "b_ja": "敷地は長安街と永定河の旧氾濫原が交わる場所にあり、石景山、北惠済廟の御製碑、ポスト工業的な池沼群を結ぶヘリテージ・トレイル上に位置する。パビリオンは都市と自然をつなぐ新たな「門」として構想され、マスタープランは周辺の歴史的記憶の場所を結び、この川沿いの地の過去と未来をつなぎ直す。",
                "b_zh": "场地位于长安街与永定河历史泛滥平原的交汇处，坐落在串联石景山、北惠济庙御制碑及一系列后工业池沼的遗产步道之上。凉亭被构想为连接城市与自然的新「门」——总体规划串联起这些历史记忆场所，将该区域沿河的过去与未来重新联结在一起。",
            },
            {
                "h_en": "Concept: learning from mountain-and-water painting",
                "h_ja": "コンセプト — 山水画に学ぶ",
                "h_zh": "理念 — 师法山水画",
                "b_en": "Learning from traditional mountain-and-water painting, landscape here emerges through seeing, wandering, and remembering. Twenty steel bands rise from the embankment as a stepped roof that people can climb — an approach that reinterprets the riverside terrain as a sequence of views rather than a single object.",
                "b_ja": "伝統的な山水画に学び、風景は「見る」「歩く」「記憶する」という行為を通して立ち現れる。20本の鋼のバンドが堤防から立ち上がり、人々が登れる段状の屋根となる。このアプローチは、川沿いの地形を単一のオブジェクトとしてではなく、連続する眺めの体験として再解釈するものである。",
                "b_zh": "借鉴传统山水画，风景在此通过「观看」「漫步」「铭记」而显现。二十道钢带从堤岸升起，形成可供攀登的阶梯状屋顶——这种手法将滨河地形重新诠释为一系列连续的景观体验，而非单一的物体。",
            },
            {
                "h_en": "Form: a roof that is also topography",
                "h_ja": "造形 — 地形でもある屋根",
                "h_zh": "造型 — 亦是地形的屋顶",
                "b_en": "Drawing on the spatial logic of the Chinese zhaobi screen wall, the roof interrupts the approach and opens a bent passage toward the water. In section, the pavilion becomes part of the topography itself, forming a new strata layered onto the river embankment — its structure legible in the fold from wooden stair, to steel roof, to steel frame, to glass volume below.",
                "b_ja": "照壁（中国の目隠し塀）の空間的な論理を引用し、屋根はアプローチを一度さえぎり、水辺へと向かう折れた通路を開く。断面では、パビリオンは地形そのものの一部となり、河川堤防の上に新たな地層を重ねる。木製階段から鋼製屋根、鋼構造、そしてガラスのボリュームへと折り重なる構成に、その構造が立ち現れる。",
                "b_zh": "借鉴中国照壁的空间逻辑，屋顶一度阻断了行进路线，开启一条通向水面的曲折通道。在剖面上，凉亭本身成为地形的一部分，在河堤之上形成新的地层——其结构在从木制台阶、钢制屋顶、钢结构到下方玻璃体量的层叠中清晰可辨。",
            },
            {
                "h_en": "Landscape: a rain garden that visualizes the river",
                "h_ja": "ランドスケープ — 川を可視化するレインガーデン",
                "h_zh": "景观 — 可视化河流的雨水花园",
                "b_en": "The emerging vegetation of a rain garden visualizes the traces of the river itself. Its soil profile — mulch, bioretention soil, drainage aggregate, underdrain — does the quiet work of managing floodwater, while willows, irises and native grasses take hold along the accessible 4.5% slope down to the Riverside Promenade.",
                "b_ja": "レインガーデンに芽吹く植生は、川そのものの痕跡を可視化する。マルチ層・バイオリテンション土壌・排水砕石・暗渠排水からなる土壌断面が洪水管理を静かに担い、柳やアイリス、在来の草地がリバーサイド・プロムナードへ下る4.5%のアクセシブルな勾配に根づいていく。",
                "b_zh": "雨水花园中萌发的植被使河流本身的痕迹得以可视化。其土壤剖面——覆盖层、生物滞留土壤、排水集料、暗渠排水——默默承担着雨洪管理的工作，而柳树、鸢尾与本土草种则沿着通往滨河步道、坡度4.5%的无障碍坡道扎根生长。",
            },
            {
                "h_en": "Interior: bamboo light and a changing gallery",
                "h_ja": "インテリア — 竹の光と変化するギャラリー",
                "h_zh": "室内 — 竹影之光与流动的展厅",
                "b_en": "Inside, bamboo-filtered daylight fills the space while the landscape beyond the glass stays constantly in view. A woven brick-pattern ceiling of reclaimed copper shelters a visitor information desk, a permanent exhibition area and a temporary interactive zone — walls that can carry a rotating gallery of mountain-and-water paintings, echoing the project's own point of departure.",
                "b_ja": "内部では、竹を通したやわらかな光が空間を満たし、ガラスの向こうの風景は常に視界の中にある。再生銅を編み込んだレンガ柄の天井の下に、インフォメーションデスク・常設展示エリア・テンポラリーな体験ゾーンが設けられ、壁面には山水画を入れ替えながら展示できる——プロジェクト自身の出発点を映し返すように。",
                "b_zh": "室内，经竹影过滤的天光充盈空间，而玻璃之外的风景则始终映入视野。再生铜编织而成的砖纹吊顶之下，设有游客咨询台、常设展区与临时互动区——墙面可轮替展示山水画作，呼应项目本身的创作原点。",
            },
            {
                "h_en": "In every weather",
                "h_ja": "あらゆる気象の中で",
                "h_zh": "风雨之中",
                "b_en": "In rain, the pavilion and the landscape read as one continuous surface shaped by water — runoff tracing down the stepped roof into the embankment below, while the covered lounge beyond stays warm and dry. The design was tested across conditions, not just for a single ideal day.",
                "b_ja": "雨の日には、パビリオンと風景は水によって形づくられたひとつづきの面として読める——段状の屋根を伝う雨水が堤防へと流れ落ち、その奥の屋根付きラウンジは暖かく乾いたままである。設計は、理想的な一日だけでなく、さまざまな気象条件を想定して検証された。",
                "b_zh": "雨中，凉亭与景观仿佛被水塑造成一个连续的整体——雨水沿阶梯状屋顶流淌而下，汇入下方堤岸，而内侧带顶的休憩区则始终保持温暖干燥。设计经过多种气候条件的检验，而非仅针对理想的某一天。",
            },
        ],
        "credits": [
            ("Lead Design", "Koichi Hirabayashi"),
            ("Design Team", "Ryota Sunakawa, Yoshiyuki Date"),
            ("Recognition", "First Prize, UIA Yong Ding Chang'an Pavilion Competition for Young Architects"),
        ],
    },
}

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
    return f'<div class="pd-media"><img src="data:image/jpeg;base64,{b64(img)}" alt="{title}" loading="lazy"></div>'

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
