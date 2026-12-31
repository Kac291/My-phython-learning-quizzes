"""英文碳化硅载盘专页 en/sic-wafer-carriers/ 的内容（build_insights.py 会调用）。

尺寸、片数和工艺来自 ERP 产品记录（2024-12 至 2026-12 的碳化硅盘、载盘、托盘和来料加工），不写客户、件号和金额。
"""
import html

e = html.escape
PATH = "/en/sic-wafer-carriers/"
TITLE = "Silicon carbide (SiC) wafer carriers, made or reworked | Bilateral Electronics"
DESC = ("Multi-pocket silicon carbide wafer carriers for ICP etch, PVD, PECVD and RTP, made to drawing or sample. "
        "We also rework carriers you already have. Quote within 24 hours.")
FAQ = [
    ("Can you make a carrier from a used one, without a drawing?", "Often, yes. Send photos of both faces with the outside diameter, thickness, pocket diameter, pocket depth and pocket count. If we need the carrier itself to measure, we say so before you ship it. We confirm the dimensions with you before machining."),
    ("Can you change the pockets on carriers we already have?", "Yes, if there is enough thickness left. We deepen pockets, rework the lip around them, cut relief on the back and regrind the faces. Send the current dimensions and the ones you want."),
    ("Is there a minimum order?", "No fixed minimum. We quote single trial carriers as well as batches. The price per piece depends on the quantity, and we show that in the quote."),
    ("Which grade of silicon carbide do you use?", "We confirm the type and grade with you at quotation and state it on the Certificate of Conformance. For a replacement, the starting point is the material of the original carrier."),
    ("Do you make SiC-coated graphite carriers?", "Yes. Tell us the wafer size, the pocket layout, the process temperature and the gases, and we quote it to your drawing."),
    ("Do you sell SiC wafers or powder?", "No. We make ceramic parts: carriers, trays, discs, covers and rings."),
]


def page(I):
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": "Silicon carbide wafer carriers", "serviceType": "SiC wafer carrier manufacturing and rework",
         "description": DESC, "url": I.SITE + PATH, "provider": I.ORG, "areaServed": "Worldwide"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{I.SITE}/en/"},
            {"@type": "ListItem", "position": 2, "name": "SiC wafer carriers", "item": I.SITE + PATH}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    h = I.head(TITLE, DESC, PATH, ld).replace('content="article"', 'content="website"')
    h = h.replace("</style>", ".art h3{font-family:var(--serif);font-size:17px;font-weight:600;margin:26px 0 0;max-width:780px}.art h3+p{margin-top:6px}"
                  ".pics{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:34px 0 0}.pics img{width:100%;height:auto;display:block}"
                  "@media(max-width:640px){.pics{gap:8px}}</style>", 1)
    mail = "mailto:sales@bilateral.top?subject=SiC%20wafer%20carrier"
    cta = f'<div class="cta-row"><a class="cta" href="#quote">Send a drawing or photos →</a><span class="cta-line">or email <a href="{mail}">sales@bilateral.top</a></span></div>'
    faq = "".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>\n" for q, a in FAQ)
    pic = lambda n, a: f'<img src="/img/social/{n}.jpg" alt="{a}" width="640" height="640" loading="lazy">'
    return h + f"""<main class="wrap art">
  <p class="crumb"><a href="/en/">Home</a> / SiC wafer carriers</p>
  <h1>Silicon carbide wafer carriers, made to your drawing</h1>
  <p class="lead">Multi-pocket SiC carriers, trays and discs for etch, deposition and RTP. New from a drawing or a sample, or your existing carriers reworked.</p>
  {cta}
  <div class="pics">{pic("sic-tray", "Silicon carbide tray with raised rim and lift pin holes")}{pic("sic-carrier", "Silicon carbide wafer carrier with one large and one small pocket")}{pic("sic-divided-disc", "Silicon carbide disc with ring grooves and edge notches")}</div>

  <h2>What we make</h2>
  <table class="grp"><thead><tr><th style="width:36%">Part</th><th style="width:auto">What we have made</th></tr></thead><tbody>
    <tr><td>Multi-pocket carriers for 4-inch wafers</td><td>3 to 12 pockets per carrier, some with extra 2-inch pockets</td></tr>
    <tr><td>Multi-pocket carriers for 2-inch and 6-inch wafers</td><td>9 to 27 pockets for 2-inch, 2 or 3 pockets for 6-inch</td></tr>
    <tr><td>Adapter carriers</td><td>To run smaller wafers on a larger tool: 6-inch to 4-inch, 6-inch to 1-inch and 8-inch to 6-inch</td></tr>
    <tr><td>RTP trays and covers</td><td>Trays, covers and flat bases for 8-inch wafers, and trays for 6-inch</td></tr>
    <tr><td>Rings</td><td>For 8-inch and 12-inch wafers</td></tr>
    <tr><td>Discs and square plates</td><td>Flat, grooved or with through holes</td></tr>
    <tr><td>SiC-coated graphite carriers</td><td>Round and square multi-pocket plates</td></tr>
  </tbody></table>
  <p>Processes these carriers went into: ICP etch, PVD, PECVD and RTP. The largest SiC disc we have supplied is 430 mm in diameter. For other sizes, send the drawing and we review it.</p>
  <p>For MOCVD reactors we also make heater insulators and electrode parts by part number: see <a href="/en/oem-parts/#veeco">Veeco</a> and <a href="/en/oem-parts/#amec">AMEC</a>.</p>

  <h2>Rework on carriers you already have</h2>
  <p>A new carrier is not always needed. If the thickness allows it, we can change the one you have:</p>
  <ul>
    <li>Deepen the pockets, for example when the wafer thickness changes</li>
    <li>Cut relief on the back face</li>
    <li>Rework the lip around each pocket</li>
    <li>Regrind and clean a worn face</li>
  </ul>
  <p>Worn carriers, plates and rings are covered on the <a href="/en/ceramic-repair/">ceramic part repair</a> page.</p>

  <h2>Rework or replace?</h2>
  <table class="grp"><tbody>
    <tr><th style="width:50%">Rework usually makes sense when</th><th style="width:auto">Replace when</th></tr>
    <tr><td>The face is worn but there is thickness left</td><td>The carrier is cracked, or chipped into a pocket</td></tr>
    <tr><td>Only the pocket depth or the lip has to change</td><td>It is already at minimum thickness</td></tr>
    <tr><td>You have a set with the same problem</td><td>The pocket layout itself has to change</td></tr>
  </tbody></table>

  <h2>What to send for a quote</h2>
  <ol>
    <li><b>Carrier:</b> outside diameter and thickness.</li>
    <li><b>Pockets:</b> diameter, depth, how many, and the flat or notch position.</li>
    <li><b>Wafer:</b> size, thickness and material, for example sapphire, SiC or silicon.</li>
    <li><b>Process:</b> etch, PVD, PECVD or RTP, with the temperature and gases if you can share them.</li>
    <li><b>Quantity:</b> a trial piece or a batch, and how often you replace them.</li>
  </ol>
  <p>A drawing covers most of this. Without one, photos of both faces and the main dimensions are enough to start. An NDA on drawings is standard.</p>
  {I.Q.form("en", title="Send a drawing or photos of your carrier")}

  <h2>Why silicon carbide</h2>
  <p>SiC is stiff and conducts heat well, so a thin carrier stays flat and the wafers sit at an even temperature. It is also hard, which helps in etch. It is a semiconductor, not an insulator, so where the part has to insulate, alumina or aluminum nitride is the usual choice. See the <a href="/en/insights/ceramic-materials-semiconductor-equipment/">comparison of semiconductor ceramics</a>.</p>

  <h2>Tolerances, paperwork and lead time</h2>
  <table class="grp"><tbody>
    <tr><th style="width:36%">Machining tolerance</th><td>±0.02–0.1 mm, depending on geometry, confirmed on drawing review</td></tr>
    <tr><th>Quantity</th><td>Single trial pieces and batches, all made to order</td></tr>
    <tr><th>Documents</th><td>Certificate of Conformance (COC) and dimensional report with every lot</td></tr>
    <tr><th>Lead time</th><td>About 30 days for new carriers. Rework time is confirmed with the quote.</td></tr>
  </tbody></table>

  <h2>Common questions</h2>
{faq}
  <p>Looking for other parts? See <a href="/en/refurbishers/">ceramic parts for equipment refurbishers</a> or the <a href="/en/oem-parts/">part number index</a>.</p>
  <p class="legal">{e(I.LEGAL)}</p>
</main>
""" + I.FOOT
