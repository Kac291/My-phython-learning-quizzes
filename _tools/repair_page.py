"""英文修复专页 en/ceramic-repair/ 的内容（build_insights.py 会调用）。

数字来源：ERP 完工检验 2025-12-25 至 2026-12-25，陶瓷盘/环/吸盘、碳化硅载盘、石英盖的修复和重工约 690 件
（已去掉一项用途不明的 187 件和 1 批委外），网页写 more than 600。每年更新一次。
"""
import html

e = html.escape
PATH = "/en/ceramic-repair/"
TITLE = "Ceramic plate, ring and vacuum chuck repair for semiconductor tools | Bilateral Electronics"
DESC = ("Regrinding, polishing and refinishing of worn alumina plates, conditioning rings, ceramic vacuum chucks, SiC wafer "
        "carriers and quartz covers. More than 600 parts repaired in the past 12 months. Send photos for a quote within 24 hours.")
FAQ = [
    ("How do I know if my part can be repaired?", "Send photos, the outside diameter and the remaining thickness, and tell us where it is worn. We reply within 24 hours with whether a repair makes sense and what it costs."),
    ("What cannot be repaired?", "Grinding removes material, so a part already at its minimum thickness, or one that is cracked through or broken, usually needs replacing. We can make the replacement from the same part."),
    ("How flat is the part after repair?", "Our standard fine grinding holds flatness within 15 μm. If your process needs better, tell us the figure and we confirm it against the part before starting."),
    ("Can you repair one piece?", "Yes, single pieces and regular batches. Most of our repair work is repeat batches of the same plates and rings."),
    ("Do you coat parts?", "We grind, polish, mark and clean in our own plant. If the part needs a coating restored, tell us which one and we check it before quoting."),
    ("How long does it take?", "It depends on the part, the wear and the quantity. We confirm the turnaround with the quote, before you ship anything."),
]


def page(I):
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": "Ceramic part repair and refinishing", "serviceType": "Ceramic plate, ring and vacuum chuck repair",
         "description": DESC, "url": I.SITE + PATH, "provider": I.ORG, "areaServed": "Worldwide"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    h = I.head(TITLE, DESC, PATH, ld).replace('content="article"', 'content="website"')
    h = h.replace("</style>", ".art h3{font-family:var(--serif);font-size:17px;font-weight:600;margin:26px 0 0;max-width:780px}.art h3+p{margin-top:6px}</style>", 1)
    mail = "mailto:sales@bilateral.top?subject=Ceramic%20part%20repair"
    cta = f'<div class="cta-row"><a class="cta" href="#quote">Send photos for a repair quote →</a><span class="cta-line">or email <a href="{mail}">sales@bilateral.top</a></span></div>'
    faq = "".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>\n" for q, a in FAQ)
    return h + f"""<main class="wrap art">
  <p class="crumb"><a href="/en/">Home</a> / Ceramic repair</p>
  <h1>Don't scrap it yet. We repair worn ceramic parts.</h1>
  <p class="lead">Alumina plates, conditioning rings, vacuum chucks and SiC wafer carriers, reground flat, repolished, cleaned and ready to run again. We repaired more than 600 of them in the past 12 months.</p>
  {cta}

  <h2>What we repair</h2>
  <table class="grp"><thead><tr><th style="width:36%">Part</th><th style="width:auto">Typical problem</th><th style="width:26%">Sizes we have repaired</th></tr></thead><tbody>
    <tr><td>Alumina plates for wafer mounting, lapping and polishing</td><td>Lost flatness, scratches, worn surface finish</td><td>305 to 485 mm diameter</td></tr>
    <tr><td>Conditioning and working rings</td><td>Uneven wear on the working face</td><td>220 to 525 mm outside diameter</td></tr>
    <tr><td>Ceramic vacuum chucks</td><td>Scratched or worn holding face</td><td>390 mm diameter</td></tr>
    <tr><td><a href="/en/sic-wafer-carriers/">Silicon carbide wafer carriers</a> for etch</td><td>Worn or damaged surface and pockets</td><td>330 and 380 mm diameter</td></tr>
    <tr><td>Quartz chamber covers</td><td>Local surface damage</td><td>580 mm diameter</td></tr>
  </tbody></table>
  <p>Something else? Send a photo. We make new ceramic, SiC and quartz parts in the same plant, so if a repair is not worth it we can quote a replacement straight away.</p>

  <h2>What happens to your part</h2>
  <ol>
    <li><b>Check.</b> We measure thickness and flatness and look for cracks before any grinding.</li>
    <li><b>Fine grinding.</b> The worn face is ground flat, within 15 μm as standard.</li>
    <li><b>Polishing.</b> Matte or bright, to the roughness on your drawing.</li>
    <li><b>Marking.</b> Part numbers or codes can be marked again if they were ground away.</li>
    <li><b>Cleaning.</b> Ultrasonic and pure-water cleaning.</li>
    <li><b>Inspection and packing.</b> Each part is wrapped separately and cushioned in a wooden case.</li>
  </ol>

  <h2>Repair or replace?</h2>
  <table class="grp"><tbody>
    <tr><th style="width:50%">Repair usually makes sense when</th><th style="width:auto">Replace when</th></tr>
    <tr><td>The part is worn, scratched or out of flat</td><td>It is cracked through or broken</td></tr>
    <tr><td>There is still thickness to grind</td><td>It is already at minimum thickness</td></tr>
    <tr><td>You have a set that wears at the same rate</td><td>The design needs to change anyway</td></tr>
  </tbody></table>

  <h2>What to send for a quote</h2>
  <ul>
    <li>Photos of both faces and of the worn area</li>
    <li>Outside diameter and remaining thickness</li>
    <li>The flatness and roughness you need, or the drawing</li>
    <li>How many pieces, and how often they wear out</li>
  </ul>
  <p>Please don't ship the part until we have confirmed it can be repaired.</p>
  {I.Q.form("en", title="Send photos for a repair quote")}

  <h2>Common questions</h2>
{faq}
  <p>Need new parts as well? See <a href="/en/refurbishers/">ceramic parts for equipment refurbishers</a> or the <a href="/en/oem-parts/">part number index</a>.</p>
  <p class="legal">{e(I.LEGAL)}</p>
</main>
""" + I.FOOT
