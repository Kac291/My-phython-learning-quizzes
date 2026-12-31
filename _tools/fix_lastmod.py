"""推之前跑一次：sitemap 里没改过的网页，日期还原成上次提交的；只有真的改过的才是今天。
用法: python3 _tools/fix_lastmod.py [和谁比，默认 HEAD]   （在官网仓库根目录里跑，git add 之前或之后都行）"""
import datetime, re, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
BASE = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
git = lambda *a: subprocess.run(["git", *a], cwd=R, capture_output=True, text=True).stdout
changed = set(git("diff", BASE, "--name-only", "--no-renames").split("\n")) | set(git("ls-files", "-o", "--exclude-standard").split("\n"))
pat = re.compile(r"<loc>https://bilateral\.top([^<]+)</loc>.*?<lastmod>([\d-]+)</lastmod>", re.S)
old = dict(pat.findall(git("show", BASE + ":sitemap.xml")))
today = datetime.date.today().isoformat()
n = {"改过": 0, "没改": 0}


def fix(m):
    loc, cur = m.group(1), m.group(2)
    f = (loc.strip("/") + "/index.html").lstrip("/")
    hit = f in changed or loc not in old
    n["改过" if hit else "没改"] += 1
    return m.group(0).replace(f"<lastmod>{cur}<", f"<lastmod>{today if hit else old[loc]}<")


p = R / "sitemap.xml"
p.write_text(pat.sub(fix, p.read_text(encoding="utf-8")), encoding="utf-8")
print("sitemap 日期：", n)
