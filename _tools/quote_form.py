"""落地页询价表：繁體页、件号页、英文页、日文页、韩文页共用。HTML 和样式在这里，发送逻辑在 /bld-quote.js。

2026-12-31 加的：广告和搜索来的访客停在这些页面看完就走，因为询价表只在首页。现在不用跳转就能填。
提交走和首页同一条送达通道，询盘照样进 bilateral.top/admin/ 和 sales@。
"""
import html
from urllib.parse import quote

e = html.escape
MAIL = '<a href="mailto:sales@bilateral.top">sales@bilateral.top</a>'
ACCEPT = "image/*,.pdf,.dwg,.dxf,.step,.stp,.igs,.iges,.zip"
# 微信号就是首页“电话 / 微信”那个手机号。带 +86，海外的微信才搜得到。按钮的动作在 /bld-wechat.js
WX, WX_SHOW = "+8615316555536", "+86 153 1655 5536"

T = {
    "tw": dict(title="上傳圖面或照片，24 小時內回覆", need="需要什麼零件",
               need_ph="材質、尺寸、數量。沒有圖面也可以，寫一下零件用在哪裡", need_pn="料號 {pn}，數量：",
               file="圖面或照片", file_hint="PDF、DWG、STEP、JPG，10 MB 以內", mail="電子信箱", tel="電話", co="公司與姓名",
               btn="送出詢價", wx="微信號：", wx_tip="在微信「新增朋友」搜尋這個號碼，就能直接傳圖面或照片", wx_btn="複製微信號", wx_fab="微信", note=f"圖面只用於報價，可以先簽 NDA。也可以直接寄到 {MAIL}", fab="詢價"),
    "zh": dict(title="上传图纸或照片，24 小时内回复", need="需要什么零件",
               need_ph="件号、数量、交期要求。没有图纸也可以，先发旧件照片", need_pn="件号 {pn}，数量：",
               file="图纸或照片", file_hint="PDF、DWG、STEP、JPG，10 MB 以内", mail="邮箱", tel="手机或微信", co="公司与姓名",
               btn="发送询价", wx="微信号：", wx_tip="在微信“添加朋友”里搜这个号码，就能直接发图纸或照片", wx_btn="复制微信号", wx_fab="微信", note=f"图纸只用于报价，可以先签 NDA。也可以直接发到 {MAIL}", fab="询价"),
    "en": dict(title="Send a drawing, photo or part number", need="What do you need?",
               need_ph="Part, material, quantity. No drawing? Tell us where it is used.",
               need_pn="Part number {pn}, quantity: ",
               file="Drawing or photo", file_hint="PDF, DWG, STEP or JPG, up to 10 MB", mail="Work email", tel="Phone (optional)",
               co="Company and name (optional)", btn="Get a quote", wx="WeChat ID: ", wx_tip="In WeChat, choose Add Contacts and search this number.", wx_btn="Copy WeChat ID",
               note=f"We reply within 24 hours. Drawings are used for quoting only, and we can sign an NDA first. Or email {MAIL}", fab="Get a quote"),
    "ja": dict(title="図面・写真・部品番号で見積依頼", need="必要な部品",
               need_ph="部品番号、材質、数量など。図面がない場合は使用箇所をご記入ください", need_pn="部品番号 {pn}、数量：",
               file="図面または写真", file_hint="PDF、DWG、STEP、JPG（10MBまで）", mail="メールアドレス", tel="電話番号（任意）",
               co="会社名とお名前（任意）", btn="見積を依頼する", wx="WeChat ID：", wx_tip="WeChatの友だち追加画面で、この番号を検索してください。", wx_btn="IDをコピー",
               note=f"24時間以内にご回答いたします。図面は見積以外には使用せず、秘密保持契約にも対応いたします。メールでも承ります：{MAIL}", fab="見積依頼"),
    "ko": dict(title="도면, 사진, 부품 번호로 견적 요청", need="필요한 부품",
               need_ph="부품 번호, 소재, 수량 등. 도면이 없으면 사용하는 위치를 적어 주십시오", need_pn="부품 번호 {pn}, 수량: ",
               file="도면 또는 사진", file_hint="PDF, DWG, STEP, JPG (10MB 이하)", mail="이메일", tel="전화번호 (선택)",
               co="회사명과 성함 (선택)", btn="견적 요청하기", wx="WeChat ID: ", wx_tip="WeChat의 친구 추가 화면에서 이 번호를 검색해 주십시오.", wx_btn="ID 복사",
               note=f"24시간 이내에 회신합니다. 도면은 견적 용도로만 사용하며, 비밀유지계약(NDA)도 체결할 수 있습니다. 이메일로 보내셔도 됩니다: {MAIL}", fab="견적 요청",
               agree=("[선택] 광고성 정보 수신 동의", "새로 추가되는 부품 번호와 재생 서비스 안내를 이메일로 받겠습니다.",
                      "보내는 곳: Shanghai Bilateral Electronics (중국). 이용 목적: 위 안내 메일 발송. 이용 항목: 이메일, 회사명, 성함. 보유 기간: 동의를 철회하실 때까지. "
                      "동의하지 않으셔도 견적을 받으실 수 있으며, 수신 거부는 언제든지 가능합니다.")),
}

# 韩国：先得到对方明确同意，才能发营销邮件（정보통신망법 제50조）。这个框默认不勾，勾了会写进询盘的“备注 Note”
AGREE_CSS = """
.qf label.qf-ad{display:flex;align-items:flex-start;gap:10px;cursor:pointer}
.qf input.qf-agree{flex:none;width:18px;height:18px;margin:3px 0 0;padding:0;accent-color:var(--red);cursor:pointer}
.qf .qf-ad>span{margin:0;font-size:14px;line-height:1.65}
.qf-ad b{font-weight:600;color:var(--ink)}
.qf-ad small{display:block;margin-top:3px;font-size:12.5px;line-height:1.6;color:var(--ink-50)}
"""

CSS = """
.qf-box{max-width:780px;margin:30px 0 0;padding:22px clamp(16px,3vw,28px) 20px;background:var(--bg2);border-top:3px solid var(--red);scroll-margin-top:14px}
.qf-box .qf-t{font-family:var(--serif);font-weight:600;font-size:20px;line-height:1.45;color:var(--ink);margin:0 0 14px}
.qf{display:grid;grid-template-columns:1fr 1fr;gap:13px 14px}
.qf label{display:block;min-width:0}
.qf label>span{display:block;font-size:13.5px;line-height:1.5;color:var(--ink-70);margin:0 0 5px}
.qf label>span i{font-style:normal;color:var(--ink-50)}
.qf .w,.qf-b,.qf-box .qf-m{grid-column:1/-1}
.qf input,.qf textarea{display:block;width:100%;font:inherit;font-size:16px;line-height:1.5;color:var(--ink);background:#fffdf8;border:1px solid rgba(25,22,19,.34);border-radius:2px;padding:10px 12px}
.qf textarea{min-height:78px;resize:vertical}
.qf input[type=file]{font-size:14px;padding:9px 10px;background:transparent;border-style:dashed;cursor:pointer}
.qf input:focus,.qf textarea:focus{outline:2px solid var(--red);outline-offset:-1px}
.qf .bad{border-color:var(--red);box-shadow:inset 0 0 0 1px var(--red)}
.qf .qf-h{position:absolute;left:-9999px;width:1px;height:1px;padding:0;border:0}
.qf-b{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px}
.qf-b .cta{border:0;font:inherit;font-weight:500;letter-spacing:.04em;cursor:pointer}
.qf-b .cta:disabled{opacity:.6;cursor:default}
.qf-n{flex:1 1 250px;font-size:13px;line-height:1.65;color:var(--ink-50)}
.qf-box .qf-m{display:none;margin:0;font-size:15px;line-height:1.7;color:var(--red)}
.qf-box .qf-m.on{display:block}
.qf-box.done .qf{display:block}.qf-box.done .qf>:not(.qf-m){display:none}
.qf-box.done .qf-m{color:var(--ink);font-size:16px}
.qf-fab{position:fixed;right:16px;bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:9;background:var(--red);color:#fff;text-decoration:none;font-weight:500;font-size:15px;line-height:1;padding:15px 22px;border-radius:999px;box-shadow:0 4px 16px rgba(25,22,19,.28);opacity:0;pointer-events:none;transition:opacity .2s}
.qf-fab.on,.qf-fab.on+.qf-fabx{opacity:1;pointer-events:auto}
.qf-fabx{right:104px;border:0;font-family:inherit;background:var(--ink);cursor:pointer}
.qf-box .qf-wx{grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:0;font-size:15px;line-height:1.6;color:var(--ink-70);scroll-margin-top:96px}
.qf-wx span{white-space:nowrap;font-size:16px;font-weight:500;color:var(--ink)}
.qf-wx b{font-family:var(--mono);font-weight:500;font-size:16.5px;color:var(--ink)}
.qf-wx small{flex:1 1 100%;font-size:13.5px;line-height:1.6;color:var(--ink-70)}
.qf-box .qf-wx1{padding:12px 14px;background:#fffdf8}
.qf-wx button{font:inherit;font-size:14px;line-height:1.4;color:var(--ink);background:#fffdf8;border:1px solid rgba(25,22,19,.34);border-radius:2px;padding:8px 14px;cursor:pointer}
.qf-wx button:hover{border-color:var(--red);color:var(--red)}
.qf-box .qf-wx:target{padding:12px 14px;background:#fffdf8;box-shadow:inset 3px 0 0 var(--red)}
@media(prefers-reduced-motion:reduce){.qf-fab{transition:none}}
@media print{.qf-box,.qf-fab{display:none}}
"""


def form(lang, pn="", title="", subject=""):
    """lang: tw / zh / en / ja / ko。pn 有值时预填件号，subject 是邮件链接的主题。一个页面放一次（id=quote）。"""
    t = T[lang]
    need = t["need_pn"].format(pn=pn) if pn else ""
    note = t["note"].replace("mailto:sales@bilateral.top", "mailto:sales@bilateral.top?subject=" + quote(subject)) if subject else t["note"]
    first = lang in ("tw", "zh")   # 台湾和大陆客户常用微信，放在表的最上面，右下角也多一个按钮；其他语言放在表下面
    wx = f'<p class="qf-wx{" qf-wx1" if first else ""}" id="wechat"><span>{e(t["wx"])}<b>{WX_SHOW}</b></span><button type="button" data-wx="{WX}">{e(t["wx_btn"])}</button><small>{e(t["wx_tip"])}</small></p>'
    fab = f'\n<button type="button" class="qf-fab qf-fabx" data-wx="{WX}">{e(t["wx_fab"])}</button>' if first else ""
    agree = ""
    if t.get("agree"):
        a, b, c = map(e, t["agree"])
        agree = f'\n    <label class="w qf-ad"><input class="qf-agree" type="checkbox"><span><b>{a}</b> {b}<small>{c}</small></span></label>'
    return f'''<div class="qf-box" id="quote">
  <form class="qf" data-lang="{lang}" data-pn="{e(pn)}" action="https://formsubmit.co/3e1df4376c519106335da6f5a4b9415a" method="POST" enctype="multipart/form-data" novalidate>
    <p class="qf-t w">{e(title or t["title"])}</p>{"\n    " + wx if first else ""}
    <label class="w"><span>{e(t["need"])}</span><textarea class="qf-need" name="需求 Message" rows="2" placeholder="{e(t["need_ph"])}">{e(need)}</textarea></label>
    <label class="w"><span>{e(t["file"])} <i>{e(t["file_hint"])}</i></span><input class="qf-file" type="file" name="attachment" accept="{ACCEPT}"></label>
    <label class="w"><span>{e(t["mail"])}</span><input class="qf-mail" type="email" name="email" autocomplete="email" inputmode="email" placeholder="name@company.com"></label>
    <label><span>{e(t["tel"])}</span><input class="qf-tel" type="text" name="电话 Phone" autocomplete="tel"></label>
    <label><span>{e(t["co"])}</span><input class="qf-co" type="text" name="公司 Company" autocomplete="organization"></label>{agree}
    <input class="qf-h" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
    <input type="hidden" name="_subject" value="【官网询盘】新客户询盘 New Website Inquiry"><input type="hidden" name="_template" value="table">
    <div class="qf-b"><button class="cta" type="submit">{e(t["btn"])}</button><span class="qf-n">{note}</span></div>{"" if first else "\n    " + wx}
    <p class="qf-m" role="status" aria-live="polite"></p>
  </form>
</div>
<a class="qf-fab" href="#quote">{e(t["fab"])}</a>{fab}
<script defer src="/bld-quote.js"></script>
<script defer src="/bld-wechat.js"></script>'''
