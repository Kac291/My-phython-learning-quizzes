#!/usr/bin/env python3
"""生成英文技术文章页 en/insights/，并重新生成 sitemap.xml（包含件号页 + 文章页）。

文章内容在 _tools/insights_content.py 里改；改完执行：
    python _tools/build_insights.py
（build_parts.py 生成 sitemap 时也会自动带上 en/insights/ 下已有的文章页。）
"""
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_parts as B
import quote_form as Q  # noqa: E402
import ja_page  # noqa: E402
import ko_page  # noqa: E402
import repair_page  # noqa: E402
import sic_page  # noqa: E402
from insights_content import ARTICLES, DATE  # noqa: E402

ROOT = B.ROOT
SITE = B.SITE
e = B.e

EXTRA_CSS = """
.art p{max-width:780px;color:var(--ink-70);margin:14px 0 0}
.art h2{max-width:780px}
.art ul,.art ol{max-width:780px;margin-top:10px}
.kick{font-family:var(--mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--red);margin-top:26px}
.alist{list-style:none;padding:0}
.alist li{padding:18px 0;border-bottom:1px solid var(--line);margin:0}
.alist a{text-decoration:none;font-family:var(--serif);font-weight:600;font-size:19px}
.alist a:hover{color:var(--red)}
.alist p{margin:6px 0 0;font-size:14.5px;color:var(--ink-50)}
.art table{max-width:780px;margin-top:14px}
.art td,.art th{padding-right:14px}
.art td p{margin:0}
@media(max-width:640px){.top nav{gap:12px;letter-spacing:.04em}.top nav a:nth-child(2){display:none}}
"""


# 分享到领英、Facebook 等时显示的预览图（img/social/，1200×630）；没写的页面用 og-default
OG = {"/en/ceramic-repair/": "og-repair",
      "/en/sic-wafer-carriers/": "og-sic",
      "/en/insights/qualify-second-source-chamber-ceramics/": "og-second-source",
      "/en/insights/ceramic-materials-semiconductor-equipment/": "og-materials",
      # 繁體頁：Facebook 的中文帖子用的就是这几张
      "/tw/ceramic-machining/": "og-tw-machining",
      "/tw/ceramic-material-selection/": "og-tw-materials",
      "/tw/silicon-carbide-machining/": "og-tw-sic",
      "/tw/alumina-ceramic-machining/": "og-tw-alumina"}


def og_img(path):
    u = f"{SITE}/img/social/{OG.get(path, 'og-default')}.jpg"
    return (f'<meta property="og:image" content="{u}">\n<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">')


def head(title, desc, path, ld):
    return f"""<!DOCTYPE html>
<!-- 此文件由 _tools/build_insights.py 自动生成，请勿直接修改 -->
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Shanghai Bilateral Electronics">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
{og_img(path)}
<style>{B.CSS}{EXTRA_CSS}</style>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{B.GTAG}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/en/">Bilateral Electronics<small>上海百兰朵</small></a>
  <nav><a href="/en/oem-parts/">Part Index</a><a href="/en/refurbishers/">Refurbishers</a><a href="/en/insights/">Insights</a><a href="#quote">Inquiry</a></nav>
</div></header>
"""


FOOT = """<footer><div class="wrap">
  <p><b>Shanghai Bilateral Electronics</b> — Ceramic and metal parts for semiconductor equipment · OEM-equivalent replacements · custom parts to drawing</p>
  <p><a href="mailto:sales@bilateral.top">sales@bilateral.top</a> · Phone / WeChat ID: <a href="tel:+8615316555536">+86 153 1655 5536</a> · Bldg 20, No.136 Yuhai East Rd, Qianwan, Ningbo, Zhejiang, China</p>
  <p>© 2009–2026 Shanghai Bilateral Electronics Technology Co., Ltd. 上海百兰朵电子科技有限公司</p>
</div></footer>
</body>
</html>
"""

LEGAL = ("All OEM brand names and part numbers are trademarks of their respective owners and are used for "
         "identification only. Shanghai Bilateral Electronics manufactures OEM-compatible replacement parts and is "
         "not affiliated with, authorized by, or endorsed by the original equipment manufacturers.")

ORG = {"@type": "Organization", "@id": f"{SITE}/#organization",
       "name": "Shanghai Bilateral Electronics Technology Co., Ltd.", "url": f"{SITE}/"}


def parts_table(pns, parts):
    by = {p["pn"]: p for p in parts}
    rows = ""
    for pn in pns:
        p = by.get(pn)
        if not p:
            sys.exit(f"文章引用的件号 {pn} 不在首页件号表里")
        rows += (f'<tr><td><a href="/en/oem-parts/{p["slug"]}/">{e(p["pn"])}</a></td>'
                 f'<td>{e(p["desc"])}</td><td>{e(p["proc"])}</td></tr>\n')
    return ('<table class="grp"><thead><tr><th style="width:24%">OEM part no.</th><th style="width:auto">Description</th>'
            f'<th style="width:24%">Process / tool</th></tr></thead>\n<tbody>\n{rows}</tbody></table>')


def article_page(a, parts):
    path = f"/en/insights/{a['slug']}/"
    date = a.get("date", DATE)
    upd = a.get("updated", date)  # 改过内容的文章在 insights_content.py 里加 "updated"
    title = f"{a['title']} | Bilateral Electronics"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": f"{SITE}{path}#article", "headline": a["title"], "description": a["desc"],
         "url": f"{SITE}{path}", "inLanguage": "en", "datePublished": date, "dateModified": upd,
         "author": ORG, "publisher": ORG, "mainEntityOfPage": f"{SITE}{path}"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/en/"},
            {"@type": "ListItem", "position": 2, "name": "Insights", "item": f"{SITE}/en/insights/"},
            {"@type": "ListItem", "position": 3, "name": a["title"], "item": f"{SITE}{path}"}]}]}
    body = a["body"].replace("{PARTS}", parts_table(a["pns"], parts) if a["pns"] else "")
    others = "".join(f'<li><a href="/en/insights/{o["slug"]}/">{e(o["title"])}</a></li>\n'
                     for o in ARTICLES if o["slug"] != a["slug"])
    return head(title, a["desc"], path, ld) + f"""<main class="wrap art">
  <p class="crumb"><a href="/en/">Home</a> / <a href="/en/insights/">Insights</a></p>
  <p class="kick">{e(a['kicker'])}</p>
  <h1>{e(a['title'])}</h1>
  <p class="sub">Shanghai Bilateral Electronics · {date}{f" · Updated {upd}" if upd != date else ""}</p>
{body}
  {Q.form("en")}
  <p style="font-size:14px"><a href="/files/Bilateral_Company_Profile_EN.pdf">Company profile (PDF)</a></p>
  <h2>More from Bilateral</h2>
  <ul class="alist">
{others}  </ul>
  <p class="legal">{e(LEGAL)}</p>
</main>
""" + FOOT


def index_page():
    path = "/en/insights/"
    title = "Insights: semiconductor chamber ceramics | Bilateral Electronics"
    desc = ("Technical notes on OEM-equivalent ceramic parts for semiconductor equipment: tool guides for HDP-CVD, "
            "CVD and PVD chambers, materials, and how to qualify and order replacement parts.")
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": f"{SITE}{path}", "name": title,
          "description": desc, "inLanguage": "en", "publisher": ORG}
    items = "".join(f'<li><a href="/en/insights/{a["slug"]}/">{e(a["title"])}</a><p>{e(a["desc"])}</p></li>\n'
                    for a in ARTICLES)
    return head(title, desc, path, ld) + f"""<main class="wrap art">
  <p class="crumb"><a href="/en/">Home</a> / Insights</p>
  <h1>Insights</h1>
  <p class="lead">Practical notes on ceramic chamber parts for semiconductor equipment: which parts we make for which tools, what to check when qualifying a second source, and how to order.</p>
  <ul class="alist">
{items}  </ul>
  {Q.form("en")}
</main>
""" + FOOT


REFURB_GROUPS = [
    ("Ultima HDP-CVD", ["0200-01009", "0200-18093", "0200-18081", "0200-18109", "0200-01006"]),
    ("DxZ / TxZ CVD", ["0200-36630", "0200-36631", "0200-02398"]),
    ("Endura PVD and Vectra IMP", ["0200-00299", "0200-20175", "0200-20217", "0200-06870", "0021-95245", "0020-45231", "0021-64644"]),
    ("AMAT PVD, shields and clamps", ["0020-23549", "0020-02345", "0020-02344", "0020-08299", "0020-02348", "0021-19688", "0020-02343"]),
    ("AMAT PVD, rings and shutters", ["0200-02916", "0200-01326", "0021-25014", "0020-47196", "0020-22586", "0040-70836"]),
    ("AMAT PVD, pedestal and heater", ["0020-28937", "0020-29202", "0042-13115"]),
    ("Centura EPI", ["0200-35081"]),
    ("Mirra CMP", ["0010-24500"]),
    ("Wafer transfer", ["0200-40126"]),
    ("Lam Research", ["15-282056-00", "716-162898-005", "716-037794-838", "713-027299-002", "713-173271-001"]),
    ("SPTS DSi-V", ["707095"]),
]
REFURB_FAQ = [
    ("Can we order a single part?", "Yes, single pieces can be quoted. The minimum quantity and price depend on the part, and we tell you with the quote."),
    ("We only have a used part, no drawing. Is that enough?", "For smaller parts, usually yes. We measure it and confirm the dimensions with you before machining. For large parts such as domes, please start with photos, dimensions or a drawing, because shipping them is slow and costly."),
    ("Can you repair a worn part instead of making a new one?", "Yes. We repaired more than 600 ceramic plates, rings, vacuum chucks and SiC wafer carriers in the past 12 months. Send photos, dimensions and the remaining thickness, and we tell you within 24 hours whether a repair or a new part makes more sense."),
    ("Do you keep stock?", "No. Everything is made to order. Standard lead time is about 30 days depending on complexity, and parts we have made before can ship sooner."),
    ("What comes with the parts?", "A Certificate of Conformance (COC) with every lot and a dimensional report. NDA on your drawings is standard."),
    ("Are you connected to the equipment makers?", "No. We are an independent manufacturer of OEM-compatible replacement parts. Brand names and part numbers are used for identification only."),
]


def refurb_page(parts):
    path = "/en/refurbishers/"
    title = "Ceramic parts for semiconductor equipment refurbishers | Bilateral Electronics"
    desc = ("OEM-equivalent ceramic chamber parts for refurbished Applied Materials, Lam and SPTS tools, made from a part number, "
            "a drawing or a used part. Single pieces quoted, COC with every lot, reply within 24 hours.")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": "Ceramic parts for semiconductor equipment refurbishers", "description": desc, "url": SITE + path,
         "serviceType": "OEM-equivalent ceramic replacement parts", "provider": ORG, "areaServed": "Worldwide"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                                             for q, a in REFURB_FAQ]}]}
    by = {p["pn"]: p for p in parts}
    rows = ""
    for name, pns in REFURB_GROUPS:
        for i, pn in enumerate(pns):
            p = by.get(pn) or sys.exit("翻新商页引用的件号不在首页件号表里：" + pn)
            rows += (f'<tr><td>{e(name) if i == 0 else ""}</td><td><a href="/en/oem-parts/{p["slug"]}/">{e(pn)}</a></td><td>{e(p["desc"])}</td></tr>\n')
    faq = "".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>\n" for q, a in REFURB_FAQ)
    h = head(title, desc, path, ld).replace('content="article"', 'content="website"')
    h = h.replace("</style>", ".art h3{font-family:var(--serif);font-size:17px;font-weight:600;margin:26px 0 0;max-width:780px}.art h3+p{margin-top:6px}</style>", 1)
    mail = "mailto:sales@bilateral.top?subject=Ceramic%20parts%20for%20refurbished%20tools"
    return h + f"""<main class="wrap art">
  <p class="crumb"><a href="/en/">Home</a> / For refurbishers</p>
  <h1>Ceramic parts for equipment refurbishers</h1>
  <p class="lead">When a rebuild is waiting on one ceramic part, we can make it: from the OEM part number, a drawing, or the used part that came off the tool.</p>
  <div class="cta-row"><a class="cta" href="#quote">Send a part number or drawing →</a><span class="cta-line">or email <a href="{mail}">sales@bilateral.top</a></span></div>

  <h2>What you can send us</h2>
  <table class="grp"><tbody>
    <tr><th style="width:34%">Part number and drawing</th><td>The fastest route. We quote within 24 hours.</td></tr>
    <tr><th>Used part from a teardown</th><td>For smaller parts. We measure it and confirm the dimensions with you before machining.</td></tr>
    <tr><th>Photos and a few dimensions</th><td>Enough for us to say whether we can make it and what comes next.</td></tr>
    <tr><th>A worn part to repair</th><td>Plates, rings, vacuum chucks and SiC carriers, reground and repolished. <a href="/en/ceramic-repair/">See ceramic part repair</a>.</td></tr>
    <tr><th>A parts list</th><td>Send the ceramic items from your rebuild list. We mark the ones we already make and quote the rest from drawings.</td></tr>
  </tbody></table>
  {Q.form("en")}

  <h2>How a first order works</h2>
  <ol>
    <li>You send one or two parts that are slow or expensive to get.</li>
    <li>We quote price and lead time within 24 hours, and confirm the material and grade.</li>
    <li>We agree the acceptance criteria with you: critical dimensions, material, surface finish.</li>
    <li>We make the first article and ship it with a COC and a dimensional report.</li>
    <li>You check it on your bench or on the tool. Later orders follow the same drawing.</li>
  </ol>
  <p>More on this: <a href="/en/insights/first-article-inspection-ceramic-parts/">first-article inspection</a> and <a href="/en/insights/reverse-engineering-ceramic-chamber-parts/">making a part from a used sample</a>.</p>

  <h2>Part numbers we already cross-reference</h2>
  <table class="grp"><thead><tr><th style="width:30%">Tool</th><th style="width:26%">OEM part no.</th><th style="width:auto">Description</th></tr></thead><tbody>
{rows}  </tbody></table>
  <p>This is only a sample, and we also make parts for other tools from drawings. The full list, including NAURA, is in the <a href="/en/oem-parts/">part index</a>, or as a file sorted by tool model: <a href="/files/Bilateral_OEM_Cross_Reference_by_Model.pdf">PDF</a>, <a href="/files/Bilateral_OEM_Cross_Reference_by_Model.xlsx">Excel</a>.</p>

  <h2>Repair before you replace</h2>
  <p>A worn ceramic plate, ring or chuck often still has thickness left. We regrind it flat, repolish, re-mark and clean it. More than 600 parts went through this in the past 12 months. <a href="/en/ceramic-repair/">What we repair and what to send</a>.</p>

  <h2>Other parts we make for rebuilds</h2>
  <ul>
    <li>Robot blades, end effectors and lift pins</li>
    <li><a href="/en/sic-wafer-carriers/">SiC and SiC-coated graphite wafer carriers</a></li>
    <li>Porous ceramic vacuum chucks</li>
    <li>Ceramic screws, insulators and spacers</li>
    <li>Quartz tubes, tanks, windows and rings</li>
    <li>Metal trays, bases and fixtures, and PEEK / PTFE parts</li>
  </ul>

  <h2>Price and lead time</h2>
  <p>Typically 20–40% below what OEM-sourced ceramics cost, at the same material and grade. Lead time is about 30 days depending on complexity.</p>

  <h2>Working together in your region</h2>
  <p>We sell direct and have no distributors outside China. If you refurbish or service tools for fabs in your region and would like to offer ceramic parts alongside, tell us which tools you cover.</p>
  <p>For customers in Japan: <a href="/ja/" hreflang="ja" lang="ja">日本語のご案内</a>. For customers in Korea: <a href="/ko/" hreflang="ko" lang="ko">한국어 안내</a>.</p>

  <h2>Common questions</h2>
{faq}
  <div class="cta-row"><a class="cta" href="#quote">Send a part number or drawing →</a><span class="cta-line"><a href="/files/Bilateral_Company_Profile_EN.pdf">Company profile (PDF)</a></span></div>
  <p class="legal">{e(LEGAL)}</p>
</main>
""" + FOOT


def main():
    parts = B.load_parts()
    d = ROOT / "en" / "refurbishers"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(refurb_page(parts), encoding="utf-8")
    d = ROOT / "en" / "ceramic-repair"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(repair_page.page(sys.modules[__name__]), encoding="utf-8")
    d = ROOT / "en" / "sic-wafer-carriers"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(sic_page.page(sys.modules[__name__]), encoding="utf-8")
    ja_page.build(sys.modules[__name__], parts)
    ko_page.build(sys.modules[__name__], parts)
    base = ROOT / "en" / "insights"
    base.mkdir(parents=True, exist_ok=True)
    (base / "index.html").write_text(index_page(), encoding="utf-8")
    for a in ARTICLES:
        d = base / a["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(article_page(a, parts), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(B.sitemap(parts), encoding="utf-8")
    print(f"已生成 {len(ARTICLES)} 篇文章 + 目录页，并更新 sitemap.xml")


if __name__ == "__main__":
    main()
