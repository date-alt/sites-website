#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

count = 0
for title, tags, cat, ja, en, zh, credit, slug, images in B.PROJECTS:
    html = B.project_detail_page(title, tags, cat, ja, en, zh, credit, slug, images)
    fname = f"project-{slug}.html"
    with open(fname, "w", encoding="utf-8") as f:
        f.write(html)
    count += 1
    print("wrote", fname, len(html.encode("utf-8")))

print(f"wrote {count} project detail pages")
