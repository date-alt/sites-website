#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

_contact = B.cms.fetch_site().get("contact", {})

BODY = f"""
<main>
  <section class="contact-lede">
    <p class="t-en f-latin">{_contact.get('lede_en', '')}</p>
    <p class="t-ja f-gothic">{_contact.get('lede_ja', '')}</p>
    <p class="t-zh f-gothic">{_contact.get('lede_zh', '')}</p>
    <a class="mail f-latin" href="mailto:{_contact.get('email', '')}" style="margin-top:14px;">{_contact.get('email', '')}</a>
  </section>
</main>
"""

html = B.page(
    title="CONTACT | SITES都市研究所",
    desc="Contact SITES by email — project inquiries, collaboration requests and general questions all go to the same address.",
    active="CONTACT",
    body=BODY,
)

with open("contact.html", "w", encoding="utf-8") as f:
    f.write(html)
print("wrote contact.html", len(html.encode("utf-8")))
