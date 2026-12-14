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
import build_parts as B  # noqa: E402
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
"""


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
<style>{B.CSS}{EXTRA_CSS}</style>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{B.GTAG}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/en/">Bilateral Electronics<small>上海百兰朵</small></a>
  <nav><a href="/en/oem-parts/">Part Index</a><a href="/en/insights/">Insights</a><a href="/en/#contact">Inquiry</a></nav>
</div></header>
"""


FOOT = """<footer><div class="wrap">
  <p><b>Shanghai Bilateral Electronics</b> — Ceramic and metal parts for semiconductor equipment · OEM-equivalent replacements · custom parts to drawing</p>
  <p><a href="mailto:sales@bilateral.top">sales@bilateral.top</a> · <a href="tel:+8615316555536">+86 153 1655 5536</a> · Bldg 20, No.136 Yuhai East Rd, Qianwan, Ningbo, Zhejiang, China</p>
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
    title = f"{a['title']} | Bilateral Electronics"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": f"{SITE}{path}#article", "headline": a["title"], "description": a["desc"],
         "url": f"{SITE}{path}", "inLanguage": "en", "datePublished": DATE, "dateModified": DATE,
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
  <p class="sub">Shanghai Bilateral Electronics · {DATE}</p>
{body}
  <div class="cta-row"><a class="cta" href="/en/#contact">Send a part number or drawing →</a><span class="cta-line">or email <a href="mailto:sales@bilateral.top">sales@bilateral.top</a> · <a href="/files/Bilateral_Company_Profile_EN.pdf">Company profile (PDF)</a></span></div>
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
  <div class="cta-row"><a class="cta" href="/en/#contact">Send a part number or drawing →</a></div>
</main>
""" + FOOT


def main():
    parts = B.load_parts()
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
