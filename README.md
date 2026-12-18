# sites-website

SITES都市研究所 のウェブサイト。`build_site.py`（共通テンプレート）と、ページごとの `gen_*.py`（index / about / member / projects / project detail / contact）から HTML を生成する静的サイトです。

## ビルド

```
python3 gen_index.py && cp index_new.html index.html
python3 gen_about.py
python3 gen_member.py
python3 gen_projects.py
python3 gen_contact.py
python3 gen_project_details.py
```

Netlifyではこの一式を `netlify.toml` のビルドコマンドとして自動実行し、生成されたHTMLをそのまま公開します（生成物はこのリポジトリにはコミットしていません）。
