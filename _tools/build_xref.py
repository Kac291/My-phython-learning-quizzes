#!/usr/bin/env python3
"""从首页件号表生成料号对照表：files/Bilateral_OEM_Cross_Reference_by_Model.xlsx 和 .pdf

加了件号以后跑一次：python3 _tools/build_xref.py
Excel 要 openpyxl；PDF 要 playwright，没有就用本机的 Chrome。
跟进邮件附的是同一份 Excel，更新后要复制到外联脚本的 attachments/（运行目录和桌面备份两处）。
"""
import datetime
import html
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_parts as B  # noqa: E402

OUT = B.ROOT / "files" / "Bilateral_OEM_Cross_Reference_by_Model"
ORDER = ["AMAT", "LAM", "SPTS", "NAURA", "VEECO", "AMEC"]
NEW_PAGE = {"NAURA", "VEECO"}   # PDF 从这些品牌开始换页
NAME = {"AMAT": "Applied Materials", "LAM": "Lam Research"}

# 机型只能从零件名看出来的（不是公开资料确认的）
FROM_DESC = {
    "707095": "DSi-V etch module",
    "10150-002788C": "PEAP transfer (per description)", "10150-001426A": "SH-PEA (per description)",
    "10150-001020A": "20T (per description)", "10150-001710A": "PECVD (PECVD550 per description)",
    "10150-001104A": "370G+ (per description)", "10000-906752A": "G+ (per description)",
    "10140-001007A": "G380C etcher (per description)", "10000-906832A": "ICP380 etcher (per description)", "10110-652590A": "ICP380 etcher (per description)",
    "625-02587-000": "UniMax MOCVD", "625-02588-000": "UniMax MOCVD", "625-03307-000": "UniMax MOCVD", "625-02598-000": "UniMax MOCVD",
}
TO_CONFIRM = {"0021-32043": "DSS tray seal", "716-037794-838": "Flex 45 etch chamber"}
WAFER = {"10150-000914C": "100 mm", "10150-001103A": "100 mm", "0020-47196": "300 mm", "0042-13115": "300 mm"}

TITLE = "OEM-compatible parts: cross-reference by tool OEM and model"
MONTH = datetime.date.today().strftime("%B %Y")
CONTACT = f"Shanghai Bilateral Electronics Technology Co., Ltd. · sales@bilateral.top · bilateral-ceramics.com · {MONTH}"
LEGAL = "Brand names and part numbers are trademarks of their owners and are used for identification only. Bilateral Electronics is not affiliated with, authorized by or endorsed by any OEM."
NOTE = ("Tool / chamber comes from public listings of the same OEM part number, or from the part description where marked. “To confirm” means we confirm it against your tool list. "
        "Parts not listed here can be made from an OEM part number plus a drawing or sample. All parts are made to order; lead time about 30 days, depending on complexity; COC with every shipment.")
COLS = ["No.", "Tool OEM", "OEM part no.", "Description", "Tool / chamber", "Wafer size", "Process", "Model status"]


def rows():
    parts = B.load_parts()
    parts.sort(key=lambda p: ORDER.index(p["b"]))   # 同一品牌里保持首页的顺序
    out = []
    for i, p in enumerate(parts, 1):
        pn, t = p["pn"], B.TOOLS.get(p["pn"])
        if pn in FROM_DESC:
            tool, st = FROM_DESC[pn], "From part description"
        elif t:
            tool, st = t[0], "Confirmed (public listings)"
        else:
            tool = TO_CONFIRM.get(pn, "MOCVD reactor (model to confirm)" if p["proc"] == "MOCVD" else "To confirm with your tool list")
            st = "To confirm"
        out.append((p["b"], p["slug"], [i, NAME.get(p["b"], B.BRANDS[p["b"]]["en"]), pn, p["desc"], tool,
                                        WAFER.get(pn) or (t[2] if t else "") or "", p["proc"], st]))
    return out


def xlsx(rs):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    wb = Workbook()
    ws = wb.active
    ws.title = "OEM cross-reference"
    line = Border(bottom=Side(style="thin", color="D5DAE0"))
    f = lambda **k: Font(name="Calibri", **k)
    for a, v, font in (("A1", TITLE, f(size=13, bold=True)), ("A2", CONTACT, f(size=10, color="444444")),
                       ("A3", f"{len(rs)} part numbers. 'To confirm' = we confirm the tool model against your tool list. " + LEGAL, f(size=9, color="666666"))):
        ws[a] = v
        ws[a].font = font
    for c, h in enumerate(COLS, 1):
        x = ws.cell(5, c, h)
        x.font, x.fill = f(size=11, bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1D2730")
        x.alignment = Alignment(vertical="center")
    for r, (_, _, vals) in enumerate(rs, 6):
        for c, v in enumerate(vals, 1):
            x = ws.cell(r, c, v if v != "" else None)
            x.font = f(size=11, bold=c == 3, color="B3121B" if c == 8 and v == "To confirm" else "1D2730")
            x.border, x.alignment = line, Alignment(vertical="top", wrap_text=True, horizontal="left")
            if c == 3:
                x.number_format = "@"
    for k, w in zip("ABCDEFGH", [6, 19, 18, 42, 46, 14, 18, 27]):
        ws.column_dimensions[k].width = w
    ws.row_dimensions[5].height = 20
    ws.freeze_panes = "A6"
    ws.auto_filter.ref = f"A5:H{len(rs) + 5}"
    ws.page_setup.orientation, ws.page_setup.paperSize = "landscape", 9
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "5:5"
    wb.properties.creator, wb.properties.title = "Shanghai Bilateral Electronics", TITLE
    wb.save(str(OUT) + ".xlsx")


CSS = """
@page{size:A4 landscape;margin:14.3mm 14.3mm 16mm}
*{box-sizing:border-box;margin:0;padding:0}
body{font:400 8.6px/1.35 Inter,Arial,sans-serif;color:#1d2730;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.bar{height:4px;background:#b3121b;margin-bottom:12px}
h1{font-size:16px;line-height:1.2;font-weight:700}
.sub{color:#666;margin:3px 0 9px}
table{width:100%;border-collapse:collapse;table-layout:fixed}
table+table{break-before:page}
th{background:#1d2730;color:#fff;text-align:left;font-weight:600;padding:5px}
td{padding:4.3px 5px;border-bottom:1px solid #dfe3e8;overflow-wrap:anywhere}
tr:nth-child(even) td{background:#f5f6f8}
td.pn a{font:700 8.6px/1.2 'DejaVu Sans Mono',Menlo,Consolas,monospace;color:#b3121b;text-decoration:none;white-space:nowrap}
td.c{color:#b3121b}
.note{margin-top:9px;color:#444;max-width:1000px}
.note+.note{margin-top:4px;color:#666}
"""
W = [3.1, 9.9, 10.3, 19.6, 25.1, 8.2, 9.4, 14.4]


def pdf(rs):
    e = html.escape
    th = "<colgroup>" + "".join(f'<col style="width:{w}%">' for w in W) + "</colgroup><thead><tr>" + "".join(f"<th>{e(c)}</th>" for c in COLS) + "</tr></thead>"
    body, seen = "", set()
    for b, slug, v in rs:
        if not seen or (b in NEW_PAGE and b not in seen):
            body += ("</tbody></table>" if seen else "") + f"<table>{th}<tbody>"
        seen.add(b)
        body += (f'<tr><td>{v[0]}</td><td>{e(v[1])}</td><td class="pn"><a href="{B.SITE}/en/oem-parts/{slug}/">{e(v[2])}</a></td><td>{e(v[3])}</td>'
                 f'<td{" class=c" if v[4].startswith("To confirm") else ""}>{e(v[4])}</td><td>{e(v[5])}</td><td>{e(v[6])}</td>'
                 f'<td{" class=c" if v[7] == "To confirm" else ""}>{e(v[7])}</td></tr>')
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Bilateral {e(TITLE)}</title><style>{CSS}</style></head><body>'
           f'<div class="bar"></div><h1>{e(TITLE)}</h1><p class="sub">{e(CONTACT)} · {len(rs)} part numbers</p>{body}</tbody></table>'
           f'<p class="note">{e(NOTE)}</p><p class="note">{e(LEGAL)}</p></body></html>')
    foot = ('<div style="width:100%;font:6px Arial;color:#777;padding:0 14.3mm;display:flex;justify-content:space-between">'
            '<span>Brand names and part numbers are used for identification only. sales@bilateral.top</span>'
            '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        chrome = next((c for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", shutil.which("google-chrome"), shutil.which("chromium")) if c and Path(c).exists()), None)
        if not chrome:
            sys.exit("生成 PDF 要 playwright 或 Chrome")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.html"
            p.write_text(doc, encoding="utf-8")
            subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={OUT}.pdf", p.as_uri()], check=True, capture_output=True)
        return
    with sync_playwright() as p:
        b = p.chromium.launch()
        g = b.new_page()
        g.set_content(doc)
        g.pdf(path=str(OUT) + ".pdf", prefer_css_page_size=True, print_background=True, display_header_footer=True, header_template="<span></span>", footer_template=foot)
        b.close()


if __name__ == "__main__":
    rs = rows()
    xlsx(rs)
    pdf(rs)
    print(f"已生成对照表：{len(rs)} 个件号", {b: sum(r[0] == b for r in rs) for b in ORDER})
