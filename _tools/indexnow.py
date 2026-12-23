"""把 bilateral.top 的网址提交给 IndexNow（Bing、Naver、Yandex、Seznam 等共用；ChatGPT 搜索也用 Bing 的索引）。
用法: python3 indexnow.py            提交 sitemap 里的全部网址
     python3 indexnow.py /tw/ /en/   只提交这几个"""
import json, re, sys, urllib.request
SITE = "https://bilateral.top"; KEY = "c480f1bd753b15442ac6ff71de120516"
UA = {"User-Agent": "Mozilla/5.0 bilateral-indexnow"}
if len(sys.argv) > 1:
    urls = [SITE + u if u.startswith("/") else u for u in sys.argv[1:]]
else:
    x = urllib.request.urlopen(urllib.request.Request(SITE + "/sitemap.xml", headers=UA), timeout=30).read().decode()
    urls = re.findall(r"<loc>([^<]+)</loc>", x)
body = json.dumps({"host": "bilateral.top", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
for ep in ("https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow", "https://searchadvisor.naver.com/indexnow"):
    try:
        r = urllib.request.urlopen(urllib.request.Request(ep, data=body, headers={**UA, "Content-Type": "application/json; charset=utf-8"}), timeout=30)
        print(ep, r.status, len(urls), "个网址")
    except urllib.error.HTTPError as e:
        print(ep, e.code, e.read()[:200])
    except Exception as e:
        print(ep, "失败", e)
