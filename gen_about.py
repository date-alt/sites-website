#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

_people = [p for p in B.cms.fetch_people() if p.get("show_about")]
_about = B.cms.fetch_site().get("about", {})

photo_src = B.img_src(B.cms.media_url(_about.get("photo")))

principals_html = "\n".join(
    f"""    <div class="principal sr">
      <div class="portrait"><img src="{B.img_src(B.cms.media_url(p.get('portrait')))}" alt="{p.get('name_en', '')}"></div>
      <p class="name-ja f-mincho t-ja">{p.get('name_ja', '')}</p>
      <p class="name-en f-latin t-en">{p.get('name_en', '')}</p>
      <p class="name-ja f-mincho t-zh">{p.get('name_zh', '')}</p>
      <p class="role f-latin">{p.get('role', '')}</p>
      <p class="bio t-ja f-gothic">{p.get('bio_short_ja', '')}</p>
      <p class="bio t-en f-latin">{p.get('bio_short_en', '')}</p>
      <p class="bio t-zh f-gothic">{p.get('bio_short_zh', '')}</p>
    </div>"""
    for p in _people
)

BODY = f"""
<main>
  <section class="about-photo sr">
    <div class="img-cap">
      <img src="{photo_src}" alt="SITES principals on a tidal rock shelf">
    </div>
    <div class="cap-row">
      <span class="f-latin t-en">{_about.get('photo_cap_en', '')}</span>
      <span class="f-gothic t-ja">{_about.get('photo_cap_ja', '')}</span>
      <span class="f-gothic t-zh">{_about.get('photo_cap_zh', '')}</span>
    </div>
  </section>

  <section class="statement-block lede">
    <div class="t-ja f-gothic">{_about.get('statement_ja', '')}</div>
    <div class="t-en f-latin">{_about.get('statement_en', '')}</div>
    <div class="t-zh f-gothic">{_about.get('statement_zh', '')}</div>
  </section>

  <section class="principals">
{principals_html}
  </section>

  <section class="company-profile sr">
    <h2 class="f-latin t-en">Company Profile</h2>
    <h2 class="f-gothic t-ja">会社概要</h2>
    <h2 class="f-gothic t-zh">公司概况</h2>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Company Name</span>
      <span class="cp-label f-gothic t-ja">会社名</span>
      <span class="cp-label f-gothic t-zh">公司名称</span>
      <span class="cp-value f-gothic t-ja">{_about.get('company_name_ja', '')}</span>
      <span class="cp-value f-latin t-en">{_about.get('company_name_en', '')}</span>
      <span class="cp-value f-gothic t-zh">{_about.get('company_name_zh', '')}</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Corporate Number</span>
      <span class="cp-label f-gothic t-ja">法人番号</span>
      <span class="cp-value f-latin">{_about.get('corporate_number', '')}</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Business</span>
      <span class="cp-label f-gothic t-ja">事業概要</span>
      <span class="cp-label f-gothic t-zh">业务概况</span>
      <span class="cp-value f-gothic t-ja">{_about.get('business_ja', '')}</span>
      <span class="cp-value f-latin t-en">{_about.get('business_en', '')}</span>
      <span class="cp-value f-gothic t-zh">{_about.get('business_zh', '')}</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Representatives</span>
      <span class="cp-label f-gothic t-ja">代表者</span>
      <span class="cp-label f-gothic t-zh">代表人</span>
      <span class="cp-value f-gothic t-ja">{_about.get('representatives_ja', '')}</span>
      <span class="cp-value f-latin t-en">{_about.get('representatives_en', '')}</span>
      <span class="cp-value f-gothic t-zh">{_about.get('representatives_zh', '')}</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Established</span>
      <span class="cp-label f-gothic t-ja">設立</span>
      <span class="cp-label f-gothic t-zh">成立日期</span>
      <span class="cp-value f-gothic t-ja">{_about.get('established_ja', '')}</span>
      <span class="cp-value f-latin t-en">{_about.get('established_en', '')}</span>
      <span class="cp-value f-gothic t-zh">{_about.get('established_zh', '')}</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Head Office</span>
      <span class="cp-label f-gothic t-ja">所在地</span>
      <span class="cp-label f-gothic t-zh">总部地址</span>
      <span class="cp-value f-gothic t-ja">{_about.get('address_ja', '')}</span>
      <span class="cp-value f-latin t-en">{_about.get('address_en', '')}</span>
      <span class="cp-value f-gothic t-zh">{_about.get('address_zh', '')}</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Contact</span>
      <span class="cp-label f-gothic t-ja">連絡先</span>
      <span class="cp-label f-gothic t-zh">联系方式</span>
      <span class="cp-value f-latin">{_about.get('contact_email', '')}</span>
    </div>
  </section>
</main>
"""

html = B.page(
    title="ABOUT | SITES都市研究所",
    desc="SITES's concept statement and a short introduction to its three founding principals — a community designer, a landscape designer and an architect.",
    active="ABOUT",
    body=BODY,
)

with open("about.html", "w", encoding="utf-8") as f:
    f.write(html)
print("wrote about.html", len(html.encode("utf-8")))
