"""日文落地页 ja/index.html 的内容（build_insights.py 会调用，也可以单独跑 python3 _tools/ja_page.py 只生成这一页）。

口径和英文翻新商页、工作台第 1 节一致：
- 交期约 30 天（用户 2026-12-31 定），全部按单生产，不说有现货；价格只写通常低 20–40%
- 不说“一貫生産”（有外购坯料）；ISO 9001 只写公司通过认证，不写成工厂或生产通过
- 不写某个件号用什么材料；“検収合格後のお支払い”只写在邮件里，不放网站
- 不写堇青石（コーディエライト）；不做氮化铝基板
"""
import html
import json
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
e = html.escape
PATH = "/ja/"
TITLE = "半導体製造装置用セラミック部品の製作・再生（OEM同等品） | Bilateral Electronics"
DESC = ("半導体製造装置用の精密セラミック部品を、OEM部品番号・図面・使用済みの現物から製作します。アルミナ、SiC、石英など。"
        "1点からお見積り、ロットごとにCOCを添付、標準納期約30日。摩耗したプレート、リング、真空チャックの再生も承ります。")

# 日文品名（只列用途和名称，不写材料）
PARTS = [
    ("Ultima HDP-CVD", [("0200-18093", "HDP用サイドノズル"), ("0200-18081", "チャンバーカバー"), ("0200-18109", "チャンバーカラー"), ("0200-01006", "セラミックドーム")]),
    ("DxZ / TxZ CVD", [("0200-36630", "ヒーター用カバープレート"), ("0200-36631", "ディンプル付きカバープレート"), ("0200-02398", "ヒーター用リフトピン")]),
    ("Endura PVD", [("0200-06870", "デポジションリング（300mm）"), ("0021-95245", "カバーリング"), ("0200-20217", "コイルフィードスルー")]),
    ("Centura EPI", [("0200-35081", "プリヒートリング")]),
    ("Mirra CMP", [("0010-24500", "Titan Profiler（200mm）")]),
    ("ウェハ搬送", [("0200-40126", "ロボット用薄型ブレード")]),
    ("Lam Research", [("15-282056-00", "シャワーヘッド用RFアイソレーター"), ("713-027299-002", "スペーサー"), ("713-173271-001", "チャックピン")]),
    ("SPTS DSi-V", [("707095", "エンドポイント用チャンバー部品")]),
]

FAQ = [
    ("1点だけでも依頼できますか。", "はい、1点からお見積りいたします。最小数量と価格は部品の大きさや加工の難しさによって変わるため、お見積りと一緒にご案内します。"),
    ("図面がなく、使用済みの部品しかありません。", "小さな部品であれば、多くの場合は現物を測定して製作できます。加工の前に、測定した寸法をお客様にご確認いただきます。ドームなどの大きな部品は輸送に費用と時間がかかるため、まず写真、主要寸法、または図面をお送りください。"),
    ("日本語で問い合わせできますか。", "はい、日本語のメールで問題ございません。当社からは英語、または翻訳した日本語でお返事いたします。"),
    ("在庫はありますか。", "在庫は持っておらず、すべて受注生産です。標準納期は約30日で、部品の複雑さと数量によって変わります。"),
    ("どのような書類が付きますか。", "ロットごとに適合証明書（COC）と寸法検査報告書を添付いたします。"),
    ("図面の秘密は守られますか。", "はい。お客様の図面については秘密保持契約（NDA）を締結いたします。"),
    ("窒化アルミニウムの回路基板は作れますか。", "回路基板は取り扱っておりません。窒化アルミニウムについては、装置用の構造部品を図面にもとづいて検討いたします。"),
    ("装置メーカーの純正品ですか。", "いいえ。当社は独立した製造会社で、製品はすべてOEM同等の互換品です。装置メーカーとの資本、提携、認定の関係はありません。"),
]

LEGAL = ("本ページに記載のブランド名および部品番号は各権利者の商標であり、部品を識別する目的でのみ使用しています。"
         "Shanghai Bilateral Electronics はOEM同等の互換部品を製造する独立した会社であり、装置メーカー各社との提携、認定、推奨の関係はありません。")

BODY_MAIL = ("お問い合わせ内容（分かる範囲でご記入ください）\n\n・会社名、ご担当者名：\n・OEM部品番号または部品名：\n・装置、チャンバー：\n"
             "・数量：\n・材料（分かる場合）：\n・新規製作／再生（再研磨）：\n\n図面または写真を添付してください。")


def page(I, parts):
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": "半導体製造装置用セラミック部品の製作・再生", "serviceType": "半導体製造装置用セラミック部品の製作",
         "description": DESC, "url": I.SITE + PATH, "provider": I.ORG, "areaServed": "JP"},
        {"@type": "FAQPage", "inLanguage": "ja", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    h = I.head(TITLE, DESC, PATH, ld).replace('content="article"', 'content="website"').replace('<html lang="en">', '<html lang="ja">')
    h = h.replace("_tools/build_insights.py", "_tools/ja_page.py")
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{I.SITE}{u}">\n' for l, u in I.B.HOME_ALTS)
    h = h.replace('<meta property="og:type"', alts + '<meta property="og:locale" content="ja_JP">\n<meta property="og:type"', 1)
    h = h.replace("'Noto Serif SC','Songti SC','SimSun'", "'Hiragino Mincho ProN','Yu Mincho','Noto Serif JP'")
    h = h.replace("'Noto Sans SC',-apple-system,'PingFang SC','Microsoft YaHei'", "'Hiragino Sans','Hiragino Kaku Gothic ProN','Yu Gothic Medium','Noto Sans JP',Meiryo,-apple-system")
    h = h.replace("</style>", """
h1{font-size:clamp(26px,4vw,40px);line-height:1.4}
.art h3{font-family:var(--serif);font-size:17px;font-weight:600;margin:26px 0 0;max-width:780px}.art h3+p{margin-top:6px}
.grp td a.t{font-family:var(--sans);font-weight:500}
.top nav a,.grp td a{white-space:nowrap}
@media(max-width:640px){.brand small,.top nav a:first-child{display:none}.top nav{letter-spacing:0}.grp td a{font-size:12.5px}.grp th,.grp td{padding-right:10px}}
</style>""", 1)
    a, b = h.index('<header class="top">'), h.index("</header>")
    h = h[:a] + '''<header class="top"><div class="wrap">
  <a class="brand" href="/ja/">Bilateral Electronics<small>上海百蘭朵</small></a>
  <nav><a href="#parts">部品番号</a><a href="#repair">再生</a><a href="#contact">お問い合わせ</a><a href="/en/">English</a></nav>
</div>''' + h[b:]
    mail = "mailto:sales@bilateral.top?subject=" + quote("セラミック部品の見積依頼") + "&amp;body=" + quote(BODY_MAIL.replace("\n", "\r\n"))
    cta = (f'<div class="cta-row"><a class="cta" href="#quote">見積を依頼する →</a>'
           f'<span class="cta-line"><a href="{mail}">メールで依頼する</a></span></div>')
    by = {p["pn"]: p for p in parts}
    rows = ""
    for tool, items in PARTS:
        for i, (pn, name) in enumerate(items):
            p = by.get(pn) or sys.exit("日文页引用的件号不在首页件号表里：" + pn)
            rows += f'<tr><td>{e(tool) if i == 0 else ""}</td><td><a href="/en/oem-parts/{p["slug"]}/">{e(pn)}</a></td><td>{e(name)}</td></tr>\n'
    faq = "".join(f"  <h3>{e(q)}</h3>\n  <p>{e(x)}</p>\n" for q, x in FAQ)
    return h + f"""<main class="wrap art">
  <h1>半導体製造装置用セラミック部品を、部品番号・図面・現物から製作します</h1>
  <p class="lead">純正部品の納期が長い、価格が高い、供給が終了している。そのような部品を、OEM同等の互換品として1点からお見積りいたします。部品番号または図面をいただいてから24時間以内にご回答します。</p>
  {cta}

  <h2>このようなときにご相談ください</h2>
  <ul>
    <li>中古装置の整備や再生で、セラミック部品が1点だけ足りない</li>
    <li>旧型装置（200mm以下のラインなど）の保守部品が手に入りにくい</li>
    <li>量産工場で消耗部品の第二調達先（セカンドソース）を確保したい</li>
    <li>自社で設計した装置のセラミック部品を、図面どおりに加工してほしい</li>
    <li>大学や研究機関のクリーンルームで、少量の交換部品が必要</li>
  </ul>

  <h2>製作できる部品</h2>
  <table class="grp"><tbody>
    <tr><th style="width:30%">チャンバー用部品</th><td>フォーカスリング、カバーリング、デポジションリング、ドーム、ノズル、シャワーヘッド、ヒーターカバー、リフトピン、絶縁部品</td></tr>
    <tr><th>ウェハ搬送用部品</th><td>ロボットブレード、エンドエフェクタ、SiCキャリア、SiCコート黒鉛キャリア</td></tr>
    <tr><th>吸着用部品</th><td>多孔質セラミック真空チャック</td></tr>
    <tr><th>石英部品</th><td>チューブ、槽、ボート、窓、リング</td></tr>
    <tr><th>その他</th><td>セラミックねじ、スペーサー、PVD用の防着板やクランプリングなど一部の金属部品、PEEK・PTFE部品</td></tr>
  </tbody></table>

  <h2>材料</h2>
  <p>主にアルミナ（96%、99%、99.5%以上）、炭化ケイ素（SiC）、石英を加工しています。窒化アルミニウム、窒化ケイ素、窒化ホウ素、ジルコニア、多孔質セラミック、快削性セラミックにも対応いたします。材料が決まっていない場合は、使用温度、プラズマや薬液に触れるかどうか、絶縁の要否をお知らせください。お見積りの際に材質とグレードを確認いたします。</p>

  <h2>加工精度と納期</h2>
  <table class="grp"><tbody>
    <tr><th style="width:30%">寸法公差</th><td>±0.02～0.1mm（形状と材料による）</td></tr>
    <tr><th>平面度</th><td>最高1μm</td></tr>
    <tr><th>最小穴径</th><td>0.1mm</td></tr>
    <tr><th>大型部品の実績</th><td>アルミナ円板 直径800mm、SiC円板 直径430mm、石英管 長さ約2.3m</td></tr>
    <tr><th>数量</th><td>試作から量産まで</td></tr>
    <tr><th>標準納期</th><td>約30日（受注生産）</td></tr>
    <tr><th>価格の目安</th><td>通常、OEM品より20～40%低い水準</td></tr>
    <tr><th>添付書類</th><td>適合証明書（COC）、寸法検査報告書</td></tr>
  </tbody></table>
  <p>実際の精度は、図面を確認したうえで決定いたします。</p>

  <h2 id="parts">対応しているOEM部品番号の例</h2>
  <table class="grp"><thead><tr><th style="width:26%">装置</th><th style="width:28%">OEM部品番号</th><th style="width:auto">部品名</th></tr></thead><tbody>
{rows}  </tbody></table>
  <p>上の表は一部です。すべての番号は<a href="/en/oem-parts/">部品番号一覧（英語）</a>、または装置別の対照表（<a href="/files/Bilateral_OEM_Cross_Reference_by_Model.pdf">PDF</a>、<a href="/files/Bilateral_OEM_Cross_Reference_by_Model.xlsx">Excel</a>）でご確認いただけます。表にない部品も、図面または現物があれば検討いたします。</p>

  <h2 id="repair">摩耗したセラミック部品の再生</h2>
  <p>新品に交換する前に、再研磨で使えるようになる部品もあります。この1年で600点以上を再生いたしました。</p>
  <table class="grp"><thead><tr><th style="width:46%">部品</th><th style="width:auto">再生したサイズ</th></tr></thead><tbody>
    <tr><td>アルミナプレート（貼り付け、ラップ、研磨用）</td><td>直径305～485mm</td></tr>
    <tr><td>修正リング、加工用リング</td><td>外径220～525mm</td></tr>
    <tr><td>セラミック真空チャック</td><td>直径390mm</td></tr>
    <tr><td>エッチング用SiCキャリア</td><td>直径330mm、380mm</td></tr>
  </tbody></table>
  <p>標準の精密研削で平面度15μm以内に仕上げます。より高い精度が必要な場合はお知らせください。写真、外径、残りの厚さをお送りいただければ、再生できるかどうかを24時間以内にご回答します。割れている部品や厚さが足りない部品は、新規製作でお見積りいたします。詳しくは<a href="/en/ceramic-repair/">再生のご案内（英語）</a>をご覧ください。</p>

  <h2>ご依頼の流れ</h2>
  <ol>
    <li>部品番号、図面、または写真と主要寸法をメールでお送りください。</li>
    <li>24時間以内に、価格、納期、材質をご回答いたします。</li>
    <li>重要寸法、材質、表面粗さなどの検収基準を事前に取り決めます。</li>
    <li>初品を製作し、COCと寸法検査報告書を添えて出荷いたします。</li>
    <li>貴社でご確認のうえ、2回目以降は同じ図面で製作いたします。</li>
  </ol>

  <h2>会社概要</h2>
  <table class="grp"><tbody>
    <tr><th style="width:30%">会社名</th><td>Shanghai Bilateral Electronics Technology Co., Ltd.（上海百蘭朵電子科技有限公司）</td></tr>
    <tr><th>設立</th><td>2009年</td></tr>
    <tr><th>工場</th><td>浙江省寧波市（精密加工、約6,000㎡）、江西省萍郷市（成形・焼結、約4,500㎡）</td></tr>
    <tr><th>設備</th><td>加工・検査設備 50台以上</td></tr>
    <tr><th>品質</th><td>会社としてISO 9001認証を取得</td></tr>
    <tr><th>資料</th><td><a class="t" href="/files/Bilateral_Company_Profile_EN.pdf">会社案内（英語、PDF）</a></td></tr>
  </tbody></table>
  <p>日本国内で装置の整備や部品販売をされている企業様からの、お取り扱いのご相談も歓迎いたします。</p>

  <h2>よくあるご質問</h2>
{faq}
  <h2 id="contact">お問い合わせ</h2>
  <p>部品番号だけでもかまいません。日本語でお送りください。</p>
  {I.Q.form("ja")}
  <p>メール：<a href="mailto:sales@bilateral.top">sales@bilateral.top</a><br>電話・WeChat ID（英語・中国語）：<a href="tel:+8615316555536">+86 153 1655 5536</a></p>
  <p class="legal">{e(LEGAL)}</p>
</main>
<footer><div class="wrap">
  <p><b>Shanghai Bilateral Electronics</b> — 半導体製造装置用セラミック部品の製作・再生</p>
  <p><a href="mailto:sales@bilateral.top">sales@bilateral.top</a> · <a href="tel:+8615316555536">+86 153 1655 5536</a> · Bldg 20, No.136 Yuhai East Rd, Qianwan, Ningbo, Zhejiang, China</p>
  <p>© 2009–2026 Shanghai Bilateral Electronics Technology Co., Ltd.</p>
</div></footer>
</body>
</html>
"""


def build(I, parts):
    d = I.ROOT / "ja"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(I, parts), encoding="utf-8")


if __name__ == "__main__":
    import build_insights as I
    build(I, I.B.load_parts())
    print("已生成 ja/index.html")
