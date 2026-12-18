#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

_people = [p for p in B.cms.fetch_people() if p.get("show_member")]
_member = B.cms.fetch_site().get("member", {})

def _timeline_awards_block(cls, label_ja, label_en, label_zh, text_ja, text_en, text_zh):
    return f"""      <div class="{cls} f-gothic">
        <b class="t-ja">{label_ja}</b><b class="t-en f-latin">{label_en}</b><b class="t-zh">{label_zh}</b>
        <span class="t-ja">{text_ja}</span>
        <span class="t-en f-latin">{text_en}</span>
        <span class="t-zh">{text_zh}</span>
      </div>"""

def _principal_card(p):
    timeline = _timeline_awards_block(
        "timeline", "経歴", "Timeline", "经历",
        p.get("timeline_ja", ""), p.get("timeline_en", ""), p.get("timeline_zh", ""),
    )
    awards = _timeline_awards_block(
        "awards", "受賞", "Awards", "获奖",
        p.get("awards_ja", ""), p.get("awards_en", ""), p.get("awards_zh", ""),
    )
    return f"""    <div class="principal sr">
      <div class="portrait"><img src="{B.img_src(B.cms.media_url(p.get('portrait')))}" alt="{p.get('name_en', '')}"></div>
      <p class="name-ja f-mincho t-ja">{p.get('name_ja', '')}</p>
      <p class="name-en f-latin t-en">{p.get('name_en', '')}</p>
      <p class="name-ja f-mincho t-zh">{p.get('name_zh', '')}</p>
      <p class="role f-latin">{p.get('role', '')}</p>
      <p class="bio t-ja f-gothic">{p.get('bio_full_ja', '')}</p>
      <p class="bio t-en f-latin">{p.get('bio_full_en', '')}</p>
      <p class="bio t-zh f-gothic">{p.get('bio_full_zh', '')}</p>
{timeline}
{awards}
    </div>"""

principals_html = "\n".join(_principal_card(p) for p in _people)

BODY = f"""
<main>
  <section class="statement-block lede" style="padding-top:60px;padding-bottom:20px;">
    <p class="t-en f-latin">{_member.get('lede_en', '')}</p>
    <p class="t-ja f-gothic">{_member.get('lede_ja', '')}</p>
    <p class="t-zh f-gothic">{_member.get('lede_zh', '')}</p>
  </section>

  <section class="principals">
{principals_html}
  </section>

  <!-- FELLOWS section hidden for now (2026-12-17, per Date's request) — restore by uncommenting
  <p class="fellows-head f-latin t-en">FELLOWS — collaborators who join SITES project by project</p>
  <p class="fellows-head f-gothic t-ja" style="margin-top:-20px;">フェロー — プロジェクトごとに協働するメンバー</p>
  <p class="fellows-head f-gothic t-zh" style="margin-top:-20px;">特约研究员（FELLOWS）— 按项目参与协作的成员</p>
  <section class="fellows">
    <div class="fellow sr">
      <p class="name-ja f-mincho">［フェロー氏名］</p>
      <p class="role f-latin">［Role / 専門領域］</p>
    </div>
    <div class="fellow sr">
      <p class="name-ja f-mincho">［フェロー氏名］</p>
      <p class="role f-latin">［Role / 専門領域］</p>
    </div>
    <div class="fellow sr">
      <p class="name-ja f-mincho">［フェロー氏名］</p>
      <p class="role f-latin">［Role / 専門領域］</p>
    </div>
    <div class="fellow sr">
      <p class="name-ja f-mincho">［フェロー氏名］</p>
      <p class="role f-latin">［Role / 専門領域］</p>
    </div>
  </section>
  <p style="font-size:var(--fs-xs);color:var(--ink-soft);padding-top:8px;">※ フェローの情報は仮のプレースホルダーです。実際のお名前・プロフィールを共有いただければ差し替えます。</p>
  -->
</main>
"""

html = B.page(
    title="MEMBER | SITES都市研究所",
    desc="The three co-principals of SITES — a community designer, a landscape designer and an architect — with career timelines and awards, plus the project fellows who join them.",
    active="MEMBER",
    body=BODY,
)

with open("member.html", "w", encoding="utf-8") as f:
    f.write(html)
print("wrote member.html", len(html.encode("utf-8")))
