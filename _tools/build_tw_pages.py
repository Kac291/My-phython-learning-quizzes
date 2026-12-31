#!/usr/bin/env python3
"""生成繁體專題頁 tw/<slug>/，並更新 sitemap.xml。

內容在 _tools/tw_content.py 裡改；改完執行：
    python _tools/build_tw_pages.py
"""
import json
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_insights as I  # noqa: E402
import build_parts as B  # noqa: E402
import quote_form as Q  # noqa: E402
from tw_content import PAGES  # noqa: E402

SITE, e = B.SITE, B.e
EXTRA = """
.art h3{font-family:var(--serif);font-size:17px;font-weight:600;margin:26px 0 0;max-width:780px}
.art h3+p{margin-top:6px}
.art td a.t{font-family:var(--sans);font-weight:500}
.art .small{font-size:13px;color:var(--ink-50)}
.art table{margin-top:14px}
.art thead th{color:var(--ink-50)}
@media(max-width:640px){.top nav a:nth-child(2){display:inline}}
"""


def page(p):
    path = f"/tw/{p['slug']}/"
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "首頁", "item": f"{SITE}/tw/"},
        {"@type": "ListItem", "position": 2, "name": p["nav"], "item": SITE + path}]}]
    if p["service"]:
        graph.insert(0, {"@type": "Service", "name": p["service"], "serviceType": p["service"], "description": p["desc"],
                         "url": SITE + path, "provider": I.ORG, "areaServed": "TW"})
    else:
        graph.insert(0, {"@type": "Article", "headline": p["h1"], "description": p["desc"], "url": SITE + path,
                         "inLanguage": "zh-Hant", "dateModified": B.TODAY, "author": I.ORG, "publisher": I.ORG,
                         "mainEntityOfPage": SITE + path})
    graph.append({"@type": "FAQPage", "inLanguage": "zh-Hant", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    h = I.head(p["title"], p["desc"], path, {"@context": "https://schema.org", "@graph": graph})
    h = h.replace("_tools/build_insights.py", "_tools/build_tw_pages.py").replace('<html lang="en">', '<html lang="zh-Hant">')
    if p["service"]:
        h = h.replace('content="article"', 'content="website"')
    h = h.replace("</style>", EXTRA + "</style>", 1)
    h = h.replace("'Noto Serif SC'", "'Noto Serif TC','Noto Serif SC'").replace("'Noto Sans SC'", "'Noto Sans TC','Noto Sans SC'")
    h = h.replace("'PingFang SC','Microsoft YaHei'", "'PingFang TC','Microsoft JhengHei'")
    a, b = h.index('<header class="top">'), h.index("</header>")
    h = h[:a] + '''<header class="top"><div class="wrap">
  <a class="brand" href="/tw/">百蘭朵<small>Bilateral Electronics</small></a>
  <nav><a href="/tw/">首頁</a><a href="/tw/ceramic-machining/">陶瓷加工</a><a href="#quote">詢價</a></nav>
</div>''' + h[b:]
    mail = "mailto:sales@bilateral.top?subject=" + quote(p["nav"] + "詢價")
    cta = (f'<div class="cta-row"><a class="cta" href="#quote">上傳圖面詢價 →</a>'
           f'<span class="cta-line">或來信 <a href="{mail}">sales@bilateral.top</a></span></div>')
    faq = "".join(f"  <h3>{e(q)}</h3>\n  <p>{e(x)}</p>\n" for q, x in p["faq"])
    rel = "".join(f'<li><a href="/tw/{o["slug"]}/">{e(o["nav"])}</a></li>\n' for o in PAGES if o["slug"] != p["slug"])
    return h + f'''<main class="wrap art">
  <p class="crumb"><a href="/tw/">首頁</a> / {e(p["nav"])}</p>
  <h1>{e(p["h1"])}</h1>
  <p class="lead">{e(p["lead"])}</p>
  {Q.form("tw") if p["service"] else cta}
{p["body"]}
{"" if p["service"] else "  " + Q.form("tw")}
  <h2>常見問題</h2>
{faq}
  <h2>半導體設備零件</h2>
  <p>如果您要找的是 AMAT、Lam 等設備的陶瓷替換件，可以直接用原廠料號查詢：<a href="/tw/#oem-xref">料號查詢</a>。</p>
  <div class="cta-row"><a class="cta" href="#quote">上傳圖面詢價 →</a><span class="cta-line">電話、微信號都是 <a href="tel:+8615316555536">+86 153 1655 5536</a></span></div>
  <h2>相關說明</h2>
  <ul class="rel">
{rel}  </ul>
  <p class="legal">文中所有品牌均為各自所有者的商標，僅用於識別；上海百蘭朵與原始設備製造商無隸屬、授權或背書關係。</p>
</main>
<footer><div class="wrap">
  <p><b>上海百蘭朵電子科技有限公司</b> — 半導體設備陶瓷零組件 · 依圖加工</p>
  <p><a href="mailto:sales@bilateral.top">sales@bilateral.top</a> · 電話 / 微信號：<a href="tel:+8615316555536">+86 153 1655 5536</a> · 浙江寧波前灣玉海東路 136 號 20 棟</p>
  <p>© 2009–{B.TODAY[:4]} Shanghai Bilateral Electronics Technology Co., Ltd.</p>
</div></footer>
</body>
</html>
'''


def main():
    for p in PAGES:
        d = B.ROOT / "tw" / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(p), encoding="utf-8")
    (B.ROOT / "sitemap.xml").write_text(B.sitemap(B.load_parts()), encoding="utf-8")
    print("已生成繁體專題頁", len(PAGES), "頁，並更新 sitemap.xml")


if __name__ == "__main__":
    main()
