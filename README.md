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

## コンテンツ（microCMS）

テキスト・画像・プロジェクト情報はすべて microCMS（サービスID `sites`）から取得します。`cms.py` がビルド時に Content API を読み取る薄いクライアントで、`build_site.py` と各 `gen_*.py` はここ経由でコンテンツを取得します。

ビルドには環境変数が必要です：

```
MICROCMS_SERVICE_DOMAIN=sites
MICROCMS_API_KEY=<Content APIキー>
```

Netlifyでは「Keys and secrets」にこの2つを設定済みです。ローカルで試す場合は同じ値をシェルの環境変数として渡してください。

microCMSの3つのAPI（`people` / `projects` / `site`）のフィールド設計は、プロジェクトの `CMS化_編集項目整理_サマリ.md` を参照してください。
