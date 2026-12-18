#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import build_site as B

BODY = f"""
<main>
  <section class="about-photo sr">
    <div class="img-cap">
      <img src="data:image/jpeg;base64,{B.b64('principals_group.jpg')}" alt="SITES principals on a tidal rock shelf">
    </div>
    <div class="cap-row">
      <span class="f-latin t-en">Koichi Hirabayashi, Ryota Sunakawa, Yoshiyuki Date</span>
      <span class="f-gothic t-ja">平林 航一、砂川 良太、伊達 善行</span>
      <span class="f-gothic t-zh">平林航一、砂川良太、伊达善行</span>
    </div>
  </section>

  <section class="statement-block lede">
    <p class="t-ja f-mincho">SITES都市研究所は、ランドスケープ、都市、建築、コミュニティを横断するリサーチに特化したデザインプラクティスです。</p>
    <p class="t-en f-latin">SITES is a design practice specializing in research that crosses landscape, city, architecture and community.</p>
    <p class="t-zh f-mincho">SITES都市研究所是一家专注于跨越景观、城市、建筑与社区的研究型设计工作室。</p>

    <p class="t-ja f-gothic">私たちにとって、サイト（敷地）は連続するランドスケープの一部であり、その土地に暮らす人々のつくる歴史の一部です。その場所の空間的な広がりと、長い時間の積み重なりに触れ、それを誰かと分かち合うときに生まれる感動を、私たちは大切にします。</p>
    <p class="t-en f-latin">For us, a site is part of a continuous landscape, and part of the history made by the people who live there. We value the emotion that arises from encountering a place's spatial breadth and the long accumulation of time it holds — and from sharing that encounter with someone else.</p>
    <p class="t-zh f-gothic">对我们而言，场地是连续景观的一部分，也是生活在这片土地上的人们所创造的历史的一部分。我们珍视触碰场所的空间广度与悠长时间积淀时所产生的感动，以及将这份感动与他人分享的喜悦。</p>

    <p class="t-ja f-gothic">私たちが提案する「デザイン」とは、形を与える行為であると同時に、見過ごされてきた関係性や記憶をリサーチし、それらを共有可能な経験へと翻訳する行為です。</p>
    <p class="t-en f-latin">The "design" we practice is the act of giving form — and, at the same time, of researching overlooked relationships and memories, and translating them into a shareable experience.</p>
    <p class="t-zh f-gothic">我们所提出的「设计」，既是赋予形态的行为，也是研究那些被忽视的关系与记忆，并将其转化为可共享体验的行为。</p>

    <p class="t-ja f-gothic">コンセプトブック、ビジョン、空間デザイン、プロトタイプ、パブリックプログラム、展示、出版といった多様な形式を通して、場所に潜む価値や可能性を共有し、未来へと継承します。</p>
    <p class="t-en f-latin">Through concept books, visions, spatial design, prototypes, public programs, exhibitions and publications, we share the value and possibility latent in a place, and carry it forward into the future.</p>
    <p class="t-zh f-gothic">通过概念书、愿景、空间设计、原型、公共项目、展览与出版等多种形式，我们分享潜藏于场所中的价值与可能性，并将其传递至未来。</p>
  </section>

  <section class="principals">
    <div class="principal sr">
      <div class="portrait"><img src="data:image/jpeg;base64,{B.b64('photo_library/principal_hirabayashi.jpg')}" alt="Koichi Hirabayashi"></div>
      <p class="name-ja f-mincho t-ja">平林 航一</p>
      <p class="name-en f-latin t-en">Koichi Hirabayashi</p>
      <p class="name-ja f-mincho t-zh">平林航一</p>
      <p class="role f-latin">Architect / Spatial Design Director</p>
      <p class="bio t-ja f-gothic">プロダクトから建築、都市計画まで幅広いスケールのデザインを手がけ、素材と場所の特性を最大限生かした空間設計を探求する。</p>
      <p class="bio t-en f-latin">Designs across scales from product to architecture to urban planning, exploring spatial design that makes the most of a material's and a place's character.</p>
      <p class="bio t-zh f-gothic">设计跨度从产品到建筑再到城市规划，探索最大化发挥材料与场地特性的空间设计。</p>
    </div>
    <div class="principal sr">
      <div class="portrait"><img src="data:image/jpeg;base64,{B.b64('photo_library/principal_sunakawa.jpg')}" alt="Ryota Sunakawa"></div>
      <p class="name-ja f-mincho t-ja">砂川 良太</p>
      <p class="name-en f-latin t-en">Ryota Sunakawa</p>
      <p class="name-ja f-mincho t-zh">砂川良太</p>
      <p class="role f-latin">Landscape Designer / Research Director</p>
      <p class="bio t-ja f-gothic">文化・社会・生態系の持続性をランドスケープを通じて追求する。各プロジェクトの核となる「問い」を立て、リサーチとデザインを結びつける手法と表現を探求する。</p>
      <p class="bio t-en f-latin">Pursues cultural, social, and ecological sustainability through landscape architecture. He develops the central thesis of each project, exploring methods and media that bridge research and design.</p>
      <p class="bio t-zh f-gothic">通过景观设计追求文化、社会与生态的可持续性。为每个项目确立核心「议题」，探索连结研究与设计的方法与表现形式。</p>
    </div>
    <div class="principal sr">
      <div class="portrait"><img src="data:image/jpeg;base64,{B.b64('photo_library/principal_date.jpg')}" alt="Yoshiyuki Date"></div>
      <p class="name-ja f-mincho t-ja">伊達 善行</p>
      <p class="name-en f-latin t-en">Yoshiyuki Date</p>
      <p class="name-ja f-mincho t-zh">伊达善行</p>
      <p class="role f-latin">Community Designer / Creative Director</p>
      <p class="bio t-ja f-gothic">リサーチ、コミュニティエンゲージメント、クリエイティブディレクションを専門とし、グラフィック・映像・場・運用プログラムまで多分野を横断したプロジェクトデザインを手がける。</p>
      <p class="bio t-en f-latin">Specializes in research, community engagement and creative direction, designing projects that cross graphics, film, place and operating programs.</p>
      <p class="bio t-zh f-gothic">专注于研究、社区参与和创意指导，涉及平面设计、影像、场所营造及运营项目等多领域的项目设计。</p>
    </div>
  </section>

  <section class="company-profile sr">
    <h2 class="f-latin t-en">Company Profile</h2>
    <h2 class="f-gothic t-ja">会社概要</h2>
    <h2 class="f-gothic t-zh">公司概况</h2>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Company Name</span>
      <span class="cp-label f-gothic t-ja">会社名</span>
      <span class="cp-label f-gothic t-zh">公司名称</span>
      <span class="cp-value f-gothic t-ja">株式会社SITES都市研究所</span>
      <span class="cp-value f-latin t-en">SITES Urban Design Collaboratives, Inc.</span>
      <span class="cp-value f-gothic t-zh">SITES都市研究所有限公司</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Corporate Number</span>
      <span class="cp-label f-gothic t-ja">法人番号</span>
      <span class="cp-value f-latin">8011001180863</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Business</span>
      <span class="cp-label f-gothic t-ja">事業概要</span>
      <span class="cp-label f-gothic t-zh">业务概况</span>
      <span class="cp-value f-gothic t-ja">都市計画・建築・ランドスケープデザインを横断するリサーチに基づき、まちづくり、EXPO・コンソーシアム設計、国際建築コンペを含む都市デザインプロジェクトを手がけています。</span>
      <span class="cp-value f-latin t-en">A research-driven design practice spanning urban planning, architecture and landscape design — handling machizukuri (community development), EXPO and consortium design, and international architecture competitions.</span>
      <span class="cp-value f-gothic t-zh">基于横跨城市规划、建筑与景观设计的研究，开展涵盖社区营造、世博会与联合体策划、国际建筑竞赛在内的城市设计项目。</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Representatives</span>
      <span class="cp-label f-gothic t-ja">代表者</span>
      <span class="cp-label f-gothic t-zh">代表人</span>
      <span class="cp-value f-gothic t-ja">代表取締役　平林 航一<br>代表取締役　砂川 良太<br>代表取締役　伊達 善行</span>
      <span class="cp-value f-latin t-en">Representative Director, Koichi Hirabayashi<br>Representative Director, Ryota Sunakawa<br>Representative Director, Yoshiyuki Date</span>
      <span class="cp-value f-gothic t-zh">代表董事　平林航一<br>代表董事　砂川良太<br>代表董事　伊达善行</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Established</span>
      <span class="cp-label f-gothic t-ja">設立</span>
      <span class="cp-label f-gothic t-zh">成立日期</span>
      <span class="cp-value f-gothic t-ja">2026年10月19日</span>
      <span class="cp-value f-latin t-en">October 19, 2026</span>
      <span class="cp-value f-gothic t-zh">2026年10月19日</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Head Office</span>
      <span class="cp-label f-gothic t-ja">所在地</span>
      <span class="cp-label f-gothic t-zh">总部地址</span>
      <span class="cp-value f-gothic t-ja">〒150-0041　東京都渋谷区神南1-11-4　FPGリンクス神南5階</span>
      <span class="cp-value f-latin t-en">FPG Links Jinnan 5F, 1-11-4 Jinnan, Shibuya-ku, Tokyo 150-0041</span>
      <span class="cp-value f-gothic t-zh">日本东京都涩谷区神南1-11-4　FPG Links神南5楼（邮编150-0041）</span>
    </div>

    <div class="cp-row">
      <span class="cp-label f-latin t-en">Contact</span>
      <span class="cp-label f-gothic t-ja">連絡先</span>
      <span class="cp-label f-gothic t-zh">联系方式</span>
      <span class="cp-value f-latin">info@sites-ud.com</span>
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
