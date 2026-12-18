#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

_projects_page = B.cms.fetch_site().get("projects_page", {})

rows = []
for title, tags, cat, ja, en, zh, credit, slug, images in B.PROJECTS:
    ftags = B.project_filter_tags(tags)
    tagstr = " ".join(ftags)
    pills = " / ".join(t.upper() for t in ftags)
    credit_html = f'<br><span style="font-size:var(--fs-xs);">{credit}</span>' if credit else ""
    thumb = images[0]
    rows.append(f"""      <a class="proj-row sr" data-tag="{tagstr}" href="project-{slug}.html">
        <span class="proj-thumb"><img src="{B.img_src(thumb)}" alt="{title}"></span>
        <span class="proj-row-content">
          <span class="proj-row-main">
            <span class="p-title f-latin">{title}</span>
            <span class="p-desc">
              <span class="t-ja f-gothic"><b>{cat}</b> — {ja}{credit_html}</span>
              <span class="t-en f-latin"><b>{cat}</b> — {en}{credit_html}</span>
              <span class="t-zh f-gothic"><b>{cat}</b> — {zh}{credit_html}</span>
            </span>
          </span>
          <span class="proj-row-side">
            <span class="p-view f-latin">View Detail →</span>
            <span class="p-tag f-latin">{pills}</span>
          </span>
        </span>
      </a>""")

BODY = f"""
<main>
  <section class="statement-block lede" style="padding-top:60px;padding-bottom:0;">
    <p class="t-en f-latin">{_projects_page.get('lede_en', '')}</p>
    <p class="t-ja f-gothic">{_projects_page.get('lede_ja', '')}</p>
    <p class="t-zh f-gothic">{_projects_page.get('lede_zh', '')}</p>
  </section>

  <div class="filter-row f-latin">
    <button class="filter-btn active" data-filter="all">All</button>
    <button class="filter-btn" data-filter="research">Research</button>
    <button class="filter-btn" data-filter="project">Project</button>
  </div>

  <div class="proj-list">
{chr(10).join(rows)}
  </div>
</main>

<script>
(function(){{
  var btns = document.querySelectorAll('.filter-btn');
  var rows = document.querySelectorAll('.proj-row');
  btns.forEach(function(btn){{
    btn.addEventListener('click', function(){{
      btns.forEach(function(b){{ b.classList.remove('active'); }});
      btn.classList.add('active');
      var f = btn.getAttribute('data-filter');
      rows.forEach(function(row){{
        var tags = row.getAttribute('data-tag').split(' ');
        row.classList.toggle('is-hidden', f !== 'all' && tags.indexOf(f) === -1);
      }});
    }});
  }});
}})();
</script>
"""

html = B.page(
    title="PROJECT・RESEARCH | SITES都市研究所",
    desc="A single-column, image-led list of SITES's built projects, proposals and research, filterable by Research or Project, each linking to its own detail page.",
    active="PROJECT・RESEARCH",
    body=BODY,
)

with open("projects.html", "w", encoding="utf-8") as f:
    f.write(html)
print("wrote projects.html", len(html.encode("utf-8")))
