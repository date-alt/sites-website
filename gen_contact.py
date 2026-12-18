#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

BODY = """
<main>
  <section class="contact-lede">
    <p class="t-en f-latin">For project inquiries or any questions about SITES, please feel free to contact us.</p>
    <p class="t-ja f-gothic">案件のご相談、その他SITESに関するお問い合わせは、お気軽にご連絡ください。</p>
    <p class="t-zh f-gothic">如有项目咨询，或其他关于SITES的任何问题，欢迎随时与我们联系。</p>
    <a class="mail f-latin" href="mailto:info@sites-ud.com" style="margin-top:14px;">info@sites-ud.com</a>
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
