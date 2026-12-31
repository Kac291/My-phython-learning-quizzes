"""韩文落地页 ko/index.html 的内容（build_insights.py 会调用，也可以单独跑 python3 _tools/ko_page.py 只生成这一页）。

口径和日文页、工作台第 1 节一致，两页要一起改：
- 交期约 30 天，全部按单生产，不说有现货；价格只写通常低 20–40%
- 不说“从成型到精加工全部自己做”（有外购坯料）；ISO 9001 只写公司通过认证
- 不写某个件号用什么材料；“验收合格再付款”只写在邮件里，不放网站
- 不写堇青石；不做氮化铝基板
- 韩国规定：对方先明确同意，才能发营销邮件。表单里的勾选框（quote_form.py 的 agree）默认不勾，不能改成默认勾选
"""
import html
import json
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
e = html.escape
PATH = "/ko/"
TITLE = "반도체 장비용 세라믹 부품 제작·재생 (OEM 호환품) | Bilateral Electronics"
DESC = ("반도체 장비용 정밀 세라믹 부품을 OEM 부품 번호, 도면 또는 현물을 기준으로 제작합니다. 알루미나, SiC, 쿼츠 등. "
        "1개부터 견적, 로트별 COC 첨부, 표준 납기 약 30일. 마모된 플레이트, 링, 진공 척도 재생합니다.")

# 韩文品名（只列用途和名称，不写材料）
PARTS = [
    ("Ultima HDP-CVD", [("0200-18093", "HDP 사이드 노즐"), ("0200-18081", "챔버 커버 (200mm)"), ("0200-18109", "챔버 칼라 (Collar)"), ("0200-01006", "세라믹 돔")]),
    ("DxZ / TxZ CVD", [("0200-36630", "히터 커버 플레이트 (200mm)"), ("0200-36631", "딤플 커버 플레이트 (200mm)"), ("0200-02398", "히터 리프트 핀 (300mm)")]),
    ("Endura PVD", [("0200-06870", "증착 링 (Deposition Ring, 300mm)"), ("0021-95245", "커버 링 (300mm)"), ("0020-23549", "어퍼 실드 (300mm)"),
                    ("0020-02344", "로어 실드 (300mm)"), ("0200-20217", "코일 피드스루")]),
    ("Centura EPI", [("0200-35081", "프리히트 링 (200mm)")]),
    ("Mirra CMP", [("0010-24500", "Titan Profiler (200mm)")]),
    ("웨이퍼 이송", [("0200-40126", "로봇용 박형 블레이드 (150/200mm)")]),
    ("Lam Research", [("15-282056-00", "샤워헤드 RF 아이솔레이터"), ("713-027299-002", "스페이서"), ("713-173271-001", "척 핀")]),
    ("SPTS DSi-V", [("707095", "엔드포인트용 챔버 부품")]),
    ("Veeco MOCVD (LED)", [("1097649", "필라멘트 인슐레이터 (미들 존)"), ("1095582", "전극 인슐레이터"), ("1093042", "히트 실드 스탠드오프 핀")]),
    ("AMEC MOCVD (LED)", [("625-01671-000", "히터 필라멘트 인슐레이터 (12.3mm)"), ("625-00888-000", "히터 필라멘트 포스트")]),
]

FAQ = [
    ("1개만 주문할 수 있습니까?", "네, 1개부터 견적해 드립니다. 최소 수량과 가격은 부품의 크기와 가공 난이도에 따라 달라지므로 견적할 때 함께 안내해 드립니다."),
    ("도면이 없고 사용하던 부품만 있습니다.", "작은 부품은 대부분 현물을 측정해서 제작할 수 있습니다. 가공을 시작하기 전에 측정한 치수를 고객님께 확인받습니다. 돔처럼 큰 부품은 운송에 비용과 시간이 많이 듭니다. 먼저 사진과 주요 치수, 또는 도면을 보내 주십시오."),
    ("한국어로 문의해도 됩니까?", "네, 한국어 이메일로 보내셔도 됩니다. 답변은 영어 또는 번역한 한국어로 드립니다."),
    ("재고가 있습니까?", "재고는 두지 않으며 모두 주문을 받아 제작합니다. 표준 납기는 약 30일이고, 부품의 복잡도와 수량에 따라 달라집니다."),
    ("어떤 서류를 받을 수 있습니까?", "로트마다 적합성 증명서(COC)와 치수 검사 성적서를 첨부해 드립니다."),
    ("도면 보안은 지켜집니까?", "네. 고객님의 도면에 대해 비밀유지계약(NDA)을 체결합니다."),
    ("질화알루미늄 회로 기판도 제작합니까?", "회로 기판은 취급하지 않습니다. 질화알루미늄은 장비용 구조 부품만 도면을 보고 검토해 드립니다."),
    ("장비 제조사의 정품입니까?", "아닙니다. 당사는 독립된 제조 회사이며, 제품은 모두 OEM 동등 호환품입니다. 장비 제조사와 자본, 제휴, 인증 관계가 없습니다."),
]

LEGAL = ("이 페이지에 표시된 브랜드명과 부품 번호는 각 권리자의 상표이며, 부품을 식별하기 위한 목적으로만 사용합니다. "
         "Shanghai Bilateral Electronics는 OEM 동등 호환 부품을 제조하는 독립된 회사로, 각 장비 제조사와 제휴, 인증, 추천 관계가 없습니다.")

BODY_MAIL = ("문의 내용 (아시는 범위에서 적어 주십시오)\n\n- 회사명, 담당자 성함:\n- OEM 부품 번호 또는 부품명:\n- 장비, 챔버:\n"
             "- 수량:\n- 소재 (아시는 경우):\n- 신규 제작 / 재생(재연마):\n\n도면이나 사진을 첨부해 주십시오.")

SANS = "'Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR','Noto Sans CJK KR',-apple-system"


def page(I, parts):
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": "반도체 장비용 세라믹 부품 제작·재생", "serviceType": "반도체 장비용 세라믹 부품 제작",
         "description": DESC, "url": I.SITE + PATH, "provider": I.ORG, "areaServed": "KR"},
        {"@type": "FAQPage", "inLanguage": "ko", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    h = I.head(TITLE, DESC, PATH, ld).replace('content="article"', 'content="website"').replace('<html lang="en">', '<html lang="ko">')
    h = h.replace("_tools/build_insights.py", "_tools/ko_page.py")
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{I.SITE}{u}">\n' for l, u in I.B.HOME_ALTS)
    h = h.replace('<meta property="og:type"', alts + '<meta property="og:locale" content="ko_KR">\n<meta property="og:type"', 1)
    # 韩国网站的标题也用黑体；明朝体只有一个字重，加粗会发糊
    h = h.replace("'Noto Serif SC','Songti SC','SimSun',Georgia,serif", SANS + ",sans-serif")
    h = h.replace("'Noto Sans SC',-apple-system,'PingFang SC','Microsoft YaHei'", SANS)
    h = h.replace("</style>", I.Q.AGREE_CSS + """
body{word-break:keep-all;overflow-wrap:break-word}
.brand{font-family:Georgia,'Times New Roman',serif}
h1{font-size:clamp(25px,3.8vw,38px);line-height:1.42;font-weight:800;letter-spacing:-.01em}
h2{font-weight:700}
.art h3{font-size:17px;font-weight:700;margin:26px 0 0;max-width:780px}.art h3+p{margin-top:6px}
.grp td a.t{font-family:var(--sans);font-weight:500}
.top nav,.cta-line{font-family:var(--sans);letter-spacing:.02em}
.top nav{font-size:14px}
.top nav a,.grp td a{white-space:nowrap}
@media(max-width:640px){.brand small,.top nav a:first-child{display:none}.top nav{letter-spacing:0}.grp td a{font-size:12.5px}.grp th,.grp td{padding-right:10px}}
</style>""", 1)
    a, b = h.index('<header class="top">'), h.index("</header>")
    h = h[:a] + '''<header class="top"><div class="wrap">
  <a class="brand" href="/ko/">Bilateral Electronics<small>Shanghai</small></a>
  <nav><a href="#parts">부품 번호</a><a href="#repair">재생</a><a href="#contact">문의</a><a href="/en/">English</a></nav>
</div>''' + h[b:]
    mail = "mailto:sales@bilateral.top?subject=" + quote("세라믹 부품 견적 문의") + "&amp;body=" + quote(BODY_MAIL.replace("\n", "\r\n"))
    cta = (f'<div class="cta-row"><a class="cta" href="#quote">견적 요청하기 →</a>'
           f'<span class="cta-line"><a href="{mail}">이메일로 문의하기</a></span></div>')
    by = {p["pn"]: p for p in parts}
    rows = ""
    for tool, items in PARTS:
        for i, (pn, name) in enumerate(items):
            p = by.get(pn) or sys.exit("韩文页引用的件号不在首页件号表里：" + pn)
            rows += f'<tr><td>{e(tool) if i == 0 else ""}</td><td><a href="/en/oem-parts/{p["slug"]}/">{e(pn)}</a></td><td>{e(name)}</td></tr>\n'
    faq = "".join(f"  <h3>{e(q)}</h3>\n  <p>{e(x)}</p>\n" for q, x in FAQ)
    return h + f"""<main class="wrap art">
  <h1>OEM 부품 번호, 도면 또는 현물을 기준으로 반도체 장비용 세라믹 부품을 제작합니다</h1>
  <p class="lead">정품 부품의 납기가 길거나 가격이 높을 때, 또는 단종되어 구하기 어려울 때 문의해 주십시오. OEM 동등 호환품으로 1개부터 견적해 드립니다. 부품 번호나 도면을 보내 주시면 24시간 이내에 회신합니다.</p>
  {cta}

  <h2>이런 경우에 문의해 주십시오</h2>
  <ul>
    <li>중고 장비를 정비하거나 리퍼비시하는데 세라믹 부품 하나가 부족할 때</li>
    <li>200mm 이하 라인 등 구형 장비의 유지보수 부품을 구하기 어려울 때</li>
    <li>양산 라인에서 쓰는 소모성 부품의 공급처를 이원화하고 싶을 때</li>
    <li>LED용 MOCVD 장비에서 히터와 전극 주변의 절연 부품이 필요할 때</li>
    <li>직접 설계한 장비의 세라믹 부품을 도면대로 가공해야 할 때</li>
    <li>대학이나 연구소 클린룸에서 교체용 부품이 소량 필요할 때</li>
  </ul>

  <h2>제작 가능한 부품</h2>
  <table class="grp"><tbody>
    <tr><th style="width:30%">챔버 부품</th><td>포커스 링, 커버 링, 증착 링(Deposition Ring), 돔, 노즐, 샤워헤드, 히터 커버, 리프트 핀, 절연 부품</td></tr>
    <tr><th>MOCVD 부품</th><td>히터 필라멘트 인슐레이터, 전극 인슐레이터, 스페이서</td></tr>
    <tr><th>웨이퍼 이송 부품</th><td>로봇 블레이드, 엔드 이펙터, SiC 캐리어, SiC 코팅 흑연 캐리어</td></tr>
    <tr><th>흡착 부품</th><td>다공질 세라믹 진공 척(포러스 척)</td></tr>
    <tr><th>쿼츠 부품</th><td>튜브, 배스, 보트, 윈도, 링</td></tr>
    <tr><th>기타</th><td>세라믹 나사, 스페이서, PVD용 실드와 클램프 링 등 일부 금속 부품, PEEK·PTFE 부품</td></tr>
  </tbody></table>

  <h2>소재</h2>
  <p>알루미나(96%, 99%, 99.5% 이상), 탄화규소(SiC), 쿼츠(석영)를 주로 가공합니다. 질화알루미늄, 질화규소, 질화붕소, 지르코니아, 다공질 세라믹, 머시너블 세라믹도 가공할 수 있습니다. 소재가 정해지지 않았다면 사용 온도, 플라즈마·약액 접촉 여부, 절연 필요 여부를 알려 주십시오. 견적할 때 소재와 등급을 확인해 드립니다.</p>

  <h2>가공 정밀도와 납기</h2>
  <table class="grp"><tbody>
    <tr><th style="width:30%">치수 공차</th><td>±0.02~0.1mm (형상과 소재에 따라 다름)</td></tr>
    <tr><th>평탄도</th><td>1μm까지 가능</td></tr>
    <tr><th>최소 홀 지름</th><td>0.1mm</td></tr>
    <tr><th>대형 부품 실적</th><td>알루미나 원판 지름 800mm, SiC 원판 지름 430mm, 쿼츠 튜브 길이 약 2.3m</td></tr>
    <tr><th>수량</th><td>시제품부터 양산까지</td></tr>
    <tr><th>표준 납기</th><td>약 30일 (주문 제작)</td></tr>
    <tr><th>가격 수준</th><td>보통 OEM 부품보다 20~40% 낮음</td></tr>
    <tr><th>첨부 서류</th><td>적합성 증명서(COC), 치수 검사 성적서</td></tr>
  </tbody></table>
  <p>실제 정밀도는 도면을 확인한 뒤에 정합니다.</p>

  <h2 id="parts">제작 가능한 OEM 부품 번호 예시</h2>
  <table class="grp"><thead><tr><th style="width:26%">장비</th><th style="width:28%">OEM 부품 번호</th><th style="width:auto">부품명</th></tr></thead><tbody>
{rows}  </tbody></table>
  <p>위 표는 일부입니다. 전체 번호는 <a href="/en/oem-parts/">부품 번호 목록(영어)</a> 또는 장비별 대조표(<a href="/files/Bilateral_OEM_Cross_Reference_by_Model.pdf">PDF</a>, <a href="/files/Bilateral_OEM_Cross_Reference_by_Model.xlsx">Excel</a>)에서 확인하실 수 있습니다. 표에 없는 부품도 도면이나 현물이 있으면 검토해 드립니다.</p>

  <h2 id="repair">마모된 세라믹 부품 재생</h2>
  <p>새 부품으로 바꾸지 않고 재연마해서 다시 쓸 수 있는 부품도 있습니다. 최근 1년 동안 600개 이상을 재생했습니다.</p>
  <table class="grp"><thead><tr><th style="width:46%">부품</th><th style="width:auto">재생 실적(크기)</th></tr></thead><tbody>
    <tr><td>알루미나 플레이트 (웨이퍼 부착, 래핑, 폴리싱용)</td><td>지름 305~485mm</td></tr>
    <tr><td>컨디셔닝 링, 워크 링(Working Ring)</td><td>외경 220~525mm</td></tr>
    <tr><td>세라믹 진공 척</td><td>지름 390mm</td></tr>
    <tr><td>식각용 SiC 캐리어(트레이)</td><td>지름 330mm, 380mm</td></tr>
  </tbody></table>
  <p>표준 정밀 연삭으로 평탄도 15μm 이내로 마무리합니다. 더 높은 정밀도가 필요하면 알려 주십시오. 사진, 외경, 남은 두께를 보내 주시면 재생할 수 있는지 24시간 이내에 알려 드립니다. 깨진 부품이나 두께가 부족한 부품은 새로 제작하는 것으로 견적해 드립니다. 자세한 내용은 <a href="/en/ceramic-repair/">재생 안내(영어)</a>에 있습니다.</p>

  <h2>주문 절차</h2>
  <ol>
    <li>부품 번호, 도면, 또는 사진과 주요 치수를 보내 주십시오.</li>
    <li>24시간 이내에 가격, 납기, 소재를 회신해 드립니다.</li>
    <li>주요 치수, 소재, 표면 거칠기 등 검수 기준을 미리 협의해 정합니다.</li>
    <li>초도품을 제작하고 COC와 치수 검사 성적서를 첨부해 출하합니다.</li>
    <li>귀사에서 확인하신 다음, 두 번째 주문부터는 같은 도면으로 제작합니다.</li>
  </ol>

  <h2>회사 개요</h2>
  <table class="grp"><tbody>
    <tr><th style="width:30%">회사명</th><td>Shanghai Bilateral Electronics Technology Co., Ltd. (중국 상하이)</td></tr>
    <tr><th>설립</th><td>2009년</td></tr>
    <tr><th>공장</th><td>저장성 닝보(정밀 가공, 약 6,000㎡), 장시성 핑샹(성형·소결, 약 4,500㎡)</td></tr>
    <tr><th>설비</th><td>가공·검사 설비 50대 이상</td></tr>
    <tr><th>품질</th><td>회사 명의로 ISO 9001 인증 취득</td></tr>
    <tr><th>자료</th><td><a class="t" href="/files/Bilateral_Company_Profile_EN.pdf">회사 소개서(영어, PDF)</a></td></tr>
  </tbody></table>
  <p>당사 제품 취급을 검토하시는 한국의 장비 정비 업체와 부품 판매 업체의 문의도 환영합니다.</p>

  <h2>자주 묻는 질문</h2>
{faq}
  <h2 id="contact">문의</h2>
  <p>부품 번호만 보내셔도 됩니다. 한국어로 편하게 적어 주십시오.</p>
  {I.Q.form("ko")}
  <p>이메일: <a href="mailto:sales@bilateral.top">sales@bilateral.top</a><br>전화·WeChat ID(영어·중국어): <a href="tel:+8615316555536">+86 153 1655 5536</a></p>
  <p class="legal">{e(LEGAL)}</p>
</main>
<footer><div class="wrap">
  <p><b>Shanghai Bilateral Electronics</b> — 반도체 장비용 세라믹 부품 제작·재생</p>
  <p><a href="mailto:sales@bilateral.top">sales@bilateral.top</a> · <a href="tel:+8615316555536">+86 153 1655 5536</a> · Bldg 20, No.136 Yuhai East Rd, Qianwan, Ningbo, Zhejiang, China</p>
  <p>© 2009–2027 Shanghai Bilateral Electronics Technology Co., Ltd.</p>
</div></footer>
</body>
</html>
"""


def build(I, parts):
    d = I.ROOT / "ko"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(I, parts), encoding="utf-8")


if __name__ == "__main__":
    import build_insights as I
    build(I, I.B.load_parts())
    print("已生成 ko/index.html")
