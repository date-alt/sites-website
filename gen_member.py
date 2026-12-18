#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

BODY = f"""
<main>
  <section class="statement-block lede" style="padding-top:60px;padding-bottom:20px;">
    <p class="t-en f-latin">Three co-principals, and the fellows who work alongside them.</p>
    <p class="t-ja f-gothic">共同代表3名と、プロジェクトごとに協働するフェローたちによって運営しています。</p>
    <p class="t-zh f-gothic">由3位联合代表，以及按项目协作的特约研究员（Fellow）共同运营。</p>
  </section>

  <section class="principals">
    <div class="principal sr">
      <div class="portrait"><img src="data:image/jpeg;base64,{B.b64('photo_library/principal_hirabayashi.jpg')}" alt="Koichi Hirabayashi"></div>
      <p class="name-ja f-mincho t-ja">平林 航一</p>
      <p class="name-en f-latin t-en">Koichi Hirabayashi</p>
      <p class="name-ja f-mincho t-zh">平林航一</p>
      <p class="role f-latin">Architect / Spatial Design Director</p>
      <p class="bio t-ja f-gothic">1995年生まれ、神奈川県茅ヶ崎市出身。早稲田大学建築学科卒業、同大学院建築学専攻修了。株式会社隈研吾建築都市設計事務所でプロジェクトマネージャーを務める傍ら、株式会社カミカグでチーフデザイナーを務め、プロダクトデザインも手掛ける。</p>
      <p class="bio t-en f-latin">Born 1995 in Chigasaki, Kanagawa. Waseda University, Architecture (BA and MA). Project manager at Kengo Kuma and Associates while also chief designer at Kamikagu, handling product design. Co-founded SITES in 2024.</p>
      <p class="bio t-zh f-gothic">1995年出生，日本神奈川县茅崎市人。早稻田大学建筑学科毕业，同校研究生院建筑学专业修毕。在隈研吾建筑都市设计事务所担任项目经理的同时，兼任Kamikagu株式会社首席设计师，亦从事产品设计。</p>
      <div class="timeline f-gothic">
        <b class="t-ja">経歴</b><b class="t-en f-latin">Timeline</b><b class="t-zh">经历</b>
        <span class="t-ja">2019 早稲田大学創造理工学部建築学科卒業／2021 早稲田大学創造理工学術院建築学専攻卒業／2021– 株式会社カミカグ チーフデザイナー／2021– 株式会社隈研吾建築都市設計事務所／2025 SITES設立・共同代表</span>
        <span class="t-en f-latin">2019 Graduated Waseda University, Dept. of Architecture／2021 Completed Waseda University Graduate School, Architecture／2021– Chief Designer, Kamikagu Co., Ltd.／2021– Kengo Kuma and Associates／2025 Co-founded SITES</span>
        <span class="t-zh">2019 早稻田大学创造理工学部建筑学科毕业／2021 早稻田大学创造理工学术院建筑学专业修毕／2021– Kamikagu株式会社 首席设计师／2021– 隈研吾建筑都市设计事务所／2025 创立SITES・联合代表</span>
      </div>
      <div class="awards f-gothic">
        <b class="t-ja">受賞</b><b class="t-en f-latin">Awards</b><b class="t-zh">获奖</b>
        <span class="t-ja">2019 DESIGNART TOKYO 2019 BIGEMOTION賞／2020 バニャルカ市複合文化センター国際コンペ佳作／2022 椎葉村秘境サウナデザインコンテスト審査員特別賞／2025 第1回Visional City Design Competition優秀賞／2026 RED SPACE MUTATIONS #1 AWRD優秀賞／2026 Yong Ding Chang'an Pavilion Project Competition最優秀賞（1等）</span>
        <span class="t-en f-latin">2019 DESIGNART TOKYO 2019, BIGEMOTION Award／2020 Banyoles Cultural Center International Competition, Honorable Mention／2022 Shiiba Village Secret Sauna Design Contest, Jury's Special Award／2025 1st Visional City Design Competition, Excellence Award／2026 RED SPACE MUTATIONS #1 AWRD, Excellence Award／2026 Yong Ding Chang'an Pavilion Project Competition, 1st Prize</span>
        <span class="t-zh">2019 DESIGNART TOKYO 2019 BIGEMOTION奖／2020 巴尼奥莱斯市综合文化中心国际竞赛佳作奖／2022 椎叶村秘境桑拿设计竞赛评审特别奖／2025 第1届Visional City Design Competition优秀奖／2026 RED SPACE MUTATIONS #1 AWRD优秀奖／2026 永定长安亭国际竞赛最优秀奖（一等奖）</span>
      </div>
    </div>

    <div class="principal sr">
      <div class="portrait"><img src="data:image/jpeg;base64,{B.b64('photo_library/principal_sunakawa.jpg')}" alt="Ryota Sunakawa"></div>
      <p class="name-ja f-mincho t-ja">砂川 良太</p>
      <p class="name-en f-latin t-en">Ryota Sunakawa</p>
      <p class="name-ja f-mincho t-zh">砂川良太</p>
      <p class="role f-latin">Landscape Designer / Research Director</p>
      <p class="bio t-ja f-gothic">1996年、静岡県磐田市生まれ。建築、都市デザイン、ランドスケープを学び、国外での防災・減災の分野で調査と実務に携わる。土地の成り立ちや場所の記憶に関心を持ち、地図やダイアグラムなどの表現を通じて、リサーチをデザインへとつなげる方法論を探求している。SITESでは、リサーチを実践の中心に据えた都市デザイン事務所としての理念と方向性をかたちづくる。</p>
      <p class="bio t-en f-latin">Born in 1996 in Iwata, Shizuoka. His academic background spans architecture, urban design, and landscape architecture, with international experience in disaster risk reduction. His research explores territorial systems and the memory of place through mapping, diagram, and other forms of visual art, translating research into design. At SITES, he shapes the firm's vision and intellectual direction, placing research at the heart of its practice.</p>
      <p class="bio t-zh f-gothic">1996年出生，日本静冈县磐田市人。学习建筑、城市设计与景观设计，并在国外从事防灾减灾领域的调研与实务工作。关注土地的形成过程与场所记忆，通过地图、图解等表现方式，探索将研究转化为设计的方法论。在SITES，他塑造着这家以研究为实践核心的城市设计事务所的理念与方向。</p>
      <div class="timeline f-gothic">
        <b class="t-ja">経歴</b><b class="t-en f-latin">Timeline</b><b class="t-zh">经历</b>
        <span class="t-ja">2019 早稲田大学創造理工学部建築学科卒／2021 東京大学大学院都市工学専攻修了／2021–24 オリエンタルコンサルタンツグローバル／2026 ハーバード大学デザイン大学院ランドスケープ学科修了</span>
        <span class="t-en f-latin">2019 Waseda University, Bachelor of Architecture／2021 University of Tokyo Graduate School, Master of Engineering in Urban Engineering／2021–24 Oriental Consultants Global／2026 Harvard Graduate School of Design, Master of Landscape Architecture</span>
        <span class="t-zh">2019 早稻田大学创造理工学部建筑学科毕业／2021 东京大学研究生院都市工学专业修毕／2021–24 Oriental Consultants Global／2026 哈佛大学设计学院景观建筑学科修毕</span>
      </div>
      <div class="awards f-gothic">
        <b class="t-ja">受賞</b><b class="t-en f-latin">Awards</b><b class="t-zh">获奖</b>
        <span class="t-ja">2021 第24回まちづくり・都市デザイン競技 国土交通省大臣賞（1等）／2024 フルブライト-グレンS.フクシマ奨学金／2025 公益財団法人日米教育交流振興財団・三菱奨学生／2025 Penny White Project Fund受賞／2026 Norman T. Newton Prize受賞</span>
        <span class="t-en f-latin">2021 24th Machizukuri / Urban Design Competition, MLIT Minister's Award (1st Prize)／2024 Fulbright Grant for Graduate Study, Fulbright-Glen S. Fukushima Grant／2025 Japan-U.S. Educational Exchange Promotion Foundation, Mitsubishi Scholar／2025 Penny White Project Fund Award／2026 Norman T. Newton Prize</span>
        <span class="t-zh">2021 第24届社区营造・城市设计竞赛 国土交通省大臣奖（一等奖）／2024 富布赖特研究生奖学金・格伦S.福岛奖学金／2025 日美教育交流振兴财团・三菱奖学金学者／2025 Penny White Project Fund获奖／2026 Norman T. Newton Prize获奖</span>
      </div>
    </div>

    <div class="principal sr">
      <div class="portrait"><img src="data:image/jpeg;base64,{B.b64('photo_library/principal_date.jpg')}" alt="Yoshiyuki Date"></div>
      <p class="name-ja f-mincho t-ja">伊達 善行</p>
      <p class="name-en f-latin t-en">Yoshiyuki Date</p>
      <p class="name-ja f-mincho t-zh">伊达善行</p>
      <p class="role f-latin">Community Designer / Creative Director</p>
      <p class="bio t-ja f-gothic">1995年生まれ、静岡県浜松市出身。千葉大学工学部デザイン学科卒業。株式会社ロフトワークを経て独立。2024年、SITES都市研究所を設立、共同代表。国内外の地域においてリサーチ、コミュニティエンゲージメント、クリエイティブディレクションを専門とし、グラフィック、映像、場、コミュニティ、運用プログラムのデザインまで多分野を横断したプロジェクトデザインを得意とする。</p>
      <p class="bio t-en f-latin">Born 1995 in Hamamatsu, Shizuoka. Graduated Chiba University, Dept. of Design. Founded SITES in 2024 after Loftwork, as co-principal. Specializes in research, community engagement and creative direction across graphics, film, place and operating-program design.</p>
      <p class="bio t-zh f-gothic">1995年出生，日本静冈县滨松市人。千叶大学工学部设计学科毕业。曾任职于Loftwork株式会社，后独立。2024年创立SITES都市研究所，任联合代表。在国内外各地区专注于研究、社区参与与创意指导，擅长横跨平面设计、影像、场所、社区及运营项目等多领域的项目设计。</p>
      <div class="timeline f-gothic">
        <b class="t-ja">経歴</b><b class="t-en f-latin">Timeline</b><b class="t-zh">经历</b>
        <span class="t-ja">2018 千葉大学卒／2019–25 ロフトワーク／2025 独立／2025 一般社団法人Sewn設立・代表理事／2025 SITES設立・共同代表</span>
        <span class="t-en f-latin">2018 Graduated Chiba University／2019–25 Loftwork／2025 Independent／2025 Founded Sewn Inc., Representative Director／2025 Co-founded SITES</span>
        <span class="t-zh">2018 千叶大学毕业／2019–25 Loftwork／2025 独立／2025 创立一般社团法人Sewn・代表理事／2025 创立SITES・联合代表</span>
      </div>
      <div class="awards f-gothic">
        <b class="t-ja">受賞</b><b class="t-en f-latin">Awards</b><b class="t-zh">获奖</b>
        <span class="t-ja">2024 CSS Winner (SOTD Award)／2024 Awwwards Honorable Mention／2025 Japan World's Tourism Film Festival部門最優秀賞／2025 第1回Visional City Design Competition優秀賞／2026「urar suye」Short Shorts Film Festival &amp; Asia 2026ノミネート／2026 RED SPACE MUTATIONS #1 AWRD優秀賞／2026 Yong Ding Chang'an Pavilion Project Competition最優秀賞（1等）</span>
        <span class="t-en f-latin">2024 CSS Winner (SOTD Award)／2024 Awwwards Honorable Mention／2025 Japan World's Tourism Film Festival, Best Award／2025 1st Visional City Design Competition, Excellence Award／2026 "urar suye" nominated, Short Shorts Film Festival &amp; Asia 2026／2026 RED SPACE MUTATIONS #1 AWRD, Excellence Award／2026 Yong Ding Chang'an Pavilion Project Competition, 1st Prize</span>
        <span class="t-zh">2024 CSS Winner（SOTD Award）／2024 Awwwards Honorable Mention／2025 Japan World's Tourism Film Festival部门最优秀奖／2025 第1届Visional City Design Competition优秀奖／2026《urar suye》入围Short Shorts Film Festival &amp; Asia 2026／2026 RED SPACE MUTATIONS #1 AWRD优秀奖／2026 永定长安亭国际竞赛最优秀奖（一等奖）</span>
      </div>
    </div>

    <div class="principal sr">
      <div class="portrait"><img src="data:image/jpeg;base64,{B.b64('photo_library/principal_kitamura.jpg')}" alt="Takumi Kitamura"></div>
      <p class="name-ja f-mincho t-ja">北村 拓海</p>
      <p class="name-en f-latin t-en">Takumi Kitamura</p>
      <p class="name-ja f-mincho t-zh">北村拓海</p>
      <p class="role f-latin">Urban Planner / Editor</p>
      <p class="bio t-ja f-gothic">1995年生まれ、埼玉県越谷市出身。森ビル、IDEOを経て、マサチューセッツ工科大学にて都市計画を学ぶ。都市計画、都市開発、デザイン、政策立案など、分野を横断したリサーチやプロジェクトに携わってきた。リサーチを起点に都市の課題を捉えながら、得られた知見を編集やコミュニケーションを通じて都市デザインの実践に還元する方法を探求している。</p>
      <p class="bio t-en f-latin">Born in 1995 in Koshigaya, Saitama. After working at Mori Building and IDEO, he earned a Master in City Planning at MIT. His experience spans research and projects across urban planning, urban development, design, and policymaking. He explores urban challenges through research and seeks to translate findings into urban design practice through editing and communication.</p>
      <p class="bio t-zh f-gothic">1995年出生，日本埼玉县越谷市人。曾任职于森大厦株式会社、IDEO，后于麻省理工学院学习城市规划。横跨城市规划、城市开发、设计与政策制定等领域，参与多项跨领域的研究与项目。以研究为起点捕捉城市课题，探索通过编辑与传播将所得洞见转化为城市设计实践的方法。</p>
      <div class="timeline f-gothic">
        <b class="t-ja">経歴</b><b class="t-en f-latin">Timeline</b><b class="t-zh">经历</b>
        <span class="t-ja">2018 上智大学卒／2018–21 森ビル／2021–23 IDEO／2025– MIT Urban Risk Lab研究員／2026 マサチューセッツ工科大学都市計画学科修士課程都市デザイン専攻修了</span>
        <span class="t-en f-latin">2018 Sophia University, Bachelor of Arts／2018–21 Mori Building／2021–23 IDEO／2025– MIT Urban Risk Lab Research Associate／2026 Massachusetts Institute of Technology, Master in City Planning with Urban Design Certificate</span>
        <span class="t-zh">2018 上智大学毕业／2018–21 森大厦株式会社／2021–23 IDEO／2025– MIT Urban Risk Lab研究员／2026 麻省理工学院城市规划硕士课程城市设计专业修毕</span>
      </div>
      <div class="awards f-gothic">
        <b class="t-ja">受賞</b><b class="t-en f-latin">Awards</b><b class="t-zh">获奖</b>
        <span class="t-ja">2023 Tokyo Midtown Design Touchメインアーティスト／2025 MIT Arts Startup Programファイナリスト／2026 The Council for the Arts at MITグラント受賞</span>
        <span class="t-en f-latin">2023 Tokyo Midtown DESIGN TOUCH, Featured Artist／2025 MIT Arts Startup Program, Finalist／2026 Council for the Arts at MIT (CAMIT) Grant Recipient</span>
        <span class="t-zh">2023 Tokyo Midtown DESIGN TOUCH主创艺术家／2025 MIT Arts Startup Program入围决赛／2026 The Council for the Arts at MIT（CAMIT）奖助金获得者</span>
      </div>
    </div>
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
