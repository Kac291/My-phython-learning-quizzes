"""上线前检查生成的网页。用法: python3 check_page.py 文件.html [文件2.html ...]（在官网仓库根目录里跑）。有问题就列出来，退出码 1。"""
import html, json, re, sys
from pathlib import Path
BAN = [(r"\bauthori[sz]ed (?:dealer|distributor|supplier)|\bofficial (?:partner|supplier|distributor)\b|\bgenuine\b", "不能暗示原厂授权"),
       (r"(?<!not )(?<!no )(?<!don't keep )(?<!nothing is held )\bin[- ]stock\b|\bready stock\b|現貨供應|现货供应|有現貨|有现货", "不能说有现货"),
       (r"\b2[-–]4 ?(?:wk|weeks)|\b[1-9]\d? ?(?:business )?days? (?:shipping|delivery)", "交期只能写约 30 天"),
       (r"30 ?[–\-~～] ?60 ?(?:days?|天|日)|\b2[-–]4 ?週", "旧交期，要写约 30 天"),
       (r"pay only if|驗收合格再付款|验收合格再付款|合格才(?:需要)?付款", "“合格才付款”只写在邮件里，不放网站"),
       (r"\bguarantee[sd]?\b|保證(?:良率|壽命)|保证(?:良率|寿命)", "不要做保证承诺"),
       (r"[$€£¥]\s?\d", "不要写价格"), (r"Oxford Instruments|Epistar|晶元光電|San'an|BYD", "新页面不点客户名"),
       (r"(?:aluminum|aluminium) nitride (?:ceramic )?substrate|氮化鋁基板|氮化铝基板", "不做氮化铝基板（除非是在说明不做）"), (r"\{[A-Z_]{3,}\}", "有没填的占位符")]
SIMP = "关闭这个与发说为们时来对开产业务质材设备单图纸询价应该过还钢铝锆硅长宽厚压强热导电绝缘"
TRAD = set("關閉這個與發說為們時來對開產業務質設備單圖紙詢價應該過還鋼鋁鋯矽長寬壓強熱導電絕緣")
bad = 0
for f in sys.argv[1:]:
    s = Path(f).read_text(encoding="utf-8"); P = []
    vis = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->", "", s)))
    t = html.unescape((re.search(r"<title>(.*?)</title>", s) or [None, ""])[1]); d = html.unescape((re.search(r'name="description" content="(.*?)"', s) or [None, ""])[1])
    cjk = len(re.findall(r"[\u4e00-\u9fff]", vis)) > 200
    if not t or not d: P.append("缺标题或描述")
    if s.count("<h1") != 1: P.append(f"h1 有 {s.count('<h1')} 个")
    if 'rel="canonical"' not in s: P.append("缺 canonical")
    n = len(re.findall(r"[\u4e00-\u9fff]", vis)) if cjk else len(vis.split())
    low = (600 if re.search(r"(?:^|/)oem-parts/[^/]+/", f.replace("\\", "/")) else 900) if cjk else 450  # 中文件号页 600 字就行（用户 2027-01-02 同意）
    if n < low: P.append(f"内容太薄（{n}）")
    for m in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', s):
        try: json.loads(m)
        except Exception as e: P.append(f"结构化数据坏了：{e}")
    for pat, why in BAN:
        m = re.search(pat, vis, re.I)
        if m: P.append(f"{why}：…{vis[max(0, m.start() - 30):m.end() + 30].strip()}…")
    if "/tw/" in f.replace("\\", "/") or f.startswith("tw/"):
        x = sorted({c for c in vis if c in SIMP and c not in TRAD and c not in "材寬厚強"})
        if x: P.append("繁体页里有简体字：" + "".join(x))
    for u in set(re.findall(r'href="(/[^"#?]*)', s)):
        p = Path("." + u)
        if not (p.exists() or (p / "index.html").exists()): P.append(f"站内链接不存在：{u}")
    print(("✗ " if P else "✓ ") + f, f"标题 {len(t)} 描述 {len(d)} 字数 {n}"); [print("    -", x) for x in P]; bad += bool(P)
sys.exit(1 if bad else 0)
