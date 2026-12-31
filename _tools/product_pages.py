"""七个英文产品页 en/products/<slug>/（和七条 ChatGPT 广告一一对应）。

用法：在仓库根目录跑 python3 _tools/product_pages.py ，再跑 python3 _tools/check_page.py en/products/*/index.html
只生成这七页的 index.html；不动首页、route.js、parts.css、图片和 sitemap（sitemap 由 build_parts.py 的 sitemap() 写，已包含这几页）。
询价表用全站通用的 quote_form.py + /bld-quote.js；从 ChatGPT 广告来的访客，表里会多一个可选的统计勾选框（/bld-measure.js）。
sic-wafer-carriers 这页是广告落地用的短版，canonical 指向长版 /en/sic-wafer-carriers/，所以不进 sitemap。
内容依据：官网碳化硅载盘页、修复页、件号页和 ERP 产品记录。件号所在的页面写明“材料同原厂件，报价时确认”，不写某个件号用什么材料。
照片上的编号 1–3 对应 “What to send” 的前三项；坐标以 600×500 的画面为准（MARKS）。
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import quote_form as Q  # noqa: E402

e = html.escape
SITE = "https://bilateral.top"
OEM = "Same material and grade as the OEM part, confirmed at quotation"
ref = lambda slug, name: f'<a class="ref" data-route href="/en/oem-parts/{slug}/">{name}</a>'

P = [
    dict(k="sic_carrier", slug="sic-wafer-carriers", nav="SiC Wafer Carriers", sub="Multi-pocket, made to your layout", canon="/en/sic-wafer-carriers/",
         title="SiC Wafer Carriers, Made to Drawing", h="Silicon carbide <em>wafer carriers</em>",
         desc="Multi-pocket silicon carbide wafer carriers, made to your wafer size and pocket layout. Send a drawing or photos and get a quote within 24 hours.",
         lead="Multi-pocket SiC carriers, made to your wafer size and pocket layout. Send a top view and a cross section, or photos of the carrier you use now. Our engineers check the geometry before they quote.",
         cta="Request a quote", ft="Send a drawing or photos of your carrier", ph="Wafer size, pocket count and depth, plate diameter and thickness, quantity.", cap="SiC carrier with a main pocket and a small pocket. Representative part.", alt="Silicon carbide wafer carrier with one large and one small pocket",
         facts=[("Quote", "Within 24 hours"), ("Lead time", "About 30 days"), ("Order size", "From one trial piece")],
         send=[("Pocket diameter", "State the wafer size and the clearance you want around it, plus the flat or notch position."),
               ("Pocket count and depth", "Give the depth with a tolerance, because it decides how the wafer sits. If the wafer thickness is changing, send the old and the new value."),
               ("Plate diameter and thickness", "A cross section shows this best. Mark any area that has to stay clear."),
               ("Quantity and target date", "We can quote a single trial carrier first if you want to check the fit before a batch.")],
         th="Carriers we have made",
         rows=[("4-inch wafers", "3 to 12 pockets per carrier, some with extra 2-inch pockets"), ("2-inch wafers", "9 to 27 pockets"), ("6-inch wafers", "2 or 3 pockets"),
               ("Adapter carriers", "6-inch to 4-inch, 6-inch to 1-inch and 8-inch to 6-inch"), ("Largest SiC disc", "430 mm in diameter")],
         more=("More sizes, rework options and materials", "/en/sic-wafer-carriers/"), rel=[2, 3, 4],
         faq=[("What if the wafer count changes?", "Mark the new pocket positions and any areas that must stay clear. Include the largest outer diameter you can accept, so that we can check the revised layout."),
              ("Can you rework the carriers we already have?", "Yes, if there is enough thickness left. We can deepen the pockets, rework the lip around them, cut relief on the back and regrind a worn face. Send the current dimensions and the ones you want."),
              ("Can you copy a used carrier without a drawing?", "Often, yes. Start with photos of both faces, the outside diameter, the thickness, and the pocket diameter, depth and count. We confirm the dimensions with you before machining.")]),
    dict(k="alumina", slug="custom-ceramic-carriers", nav="Custom Ceramic Carriers", sub="Alumina, made to drawing", ink=1,
         title="Custom Alumina Wafer Carriers", h="Custom alumina <em>wafer carriers</em>",
         desc="Alumina wafer carriers and plates made to your drawing or sample, in 96%, 99% and 99.5% or higher grades. Get a quote within 24 hours.",
         lead="Alumina carriers and plates made to your drawing. If there is no drawing, send a sample, or photos with the main dimensions, and we work from those.",
         cta="Request a quote", ft="Send a drawing or photos of your plate", ph="Plate diameter and thickness, alumina grade if you know it, quantity.", cap="Eight-pocket alumina plate. Representative part.", alt="Alumina plate with eight perforated wafer pockets, locating holes and a center bore",
         facts=[("Quote", "Within 24 hours"), ("Lead time", "About 30 days"), ("Alumina", "96% to 99.5% and higher")],
         send=[("Faces that touch the wafer", "Mark them with the flatness and finish you need. Other surfaces can stay at general tolerance, which keeps the price down."),
               ("Locating holes", "Say which holes locate the part and which only pass gas or vacuum. Locating holes need the closer tolerance."),
               ("Plate diameter and thickness", "Add the overall flatness if the plate has to seal or sit against another part."),
               ("Grade and drawing revision", "Give the alumina grade if you know it. For a repeat order, the revision tells us which version you are running."),
               ("Quantity and target date", "Tell us if you want a trial piece before the batch.")],
         th="What we can work to",
         rows=[("Alumina grades", "96%, 99%, and 99.5% or higher"), ("Flatness", "Down to 1 µm, depending on size and geometry"), ("Smallest hole", "0.1 mm in diameter"),
               ("Largest alumina disc", "800 mm in diameter"), ("Starting point", "A drawing, a part number or a used part")],
         more=("Compare alumina with other semiconductor ceramics", "/en/insights/ceramic-materials-semiconductor-equipment/"), rel=[0, 3, 6],
         faq=[("Can I start with a sample?", "Yes. Send photographs of both faces with a scale and point out the surfaces that need close tolerances. If we need the part itself to measure, we say so before you ship it."),
              ("Which alumina grade should I ask for?", "If you are replacing a part, start from the grade on the original drawing. If the grade is unknown, tell us the process, the temperature and whether the part has to insulate, and we suggest one with the quote."),
              ("When is silicon carbide the better choice?", "Silicon carbide conducts heat better and is stiffer, so it suits carriers that need an even wafer temperature. Alumina is an electrical insulator, so if the part has to insulate, alumina is usually the place to start.")]),
    dict(k="icp_pvd", slug="icp-pvd-sic-carriers", nav="ICP & PVD SiC Carriers", sub="Replacements checked against your tool",
         title="SiC Carriers for ICP Etch and PVD", h="SiC carriers for <em>ICP etch and PVD</em>",
         desc="Replacement SiC carriers for ICP etch and PVD tools, made to order from a drawing, a part number or a used part. Request a fit review.",
         lead="Replacement SiC carriers for etch and PVD chambers, made to order from a drawing, a part number or a used part. We check mounting points and edge clearances before we confirm that a carrier will fit.",
         cta="Request a fit review", ft="Send your drawing or part number for a fit review", ph="Etch or PVD, tool and chamber model, part number if there is one, quantity.", cap="SiC disc with edge notches and grooves. Representative part.", alt="Silicon carbide disc with edge notches, a center hole and ring grooves",
         facts=[("Quote", "Within 24 hours"), ("Lead time", "About 30 days"), ("Supplied for", "ICP etch, PVD, PECVD, RTP")],
         send=[("Edge notches and clamp area", "Position, width and depth, and the plate thickness where the clamp lands."),
               ("Center and pin holes", "Diameter and depth, and which of them locate the carrier."),
               ("Grooves on the face", "Width, depth and spacing. Photos of both faces help us spot differences early."),
               ("Process, tool and chamber", "Etch or PVD, the tool and chamber model, and the gases and temperature if you can share them."),
               ("Quantity and target date", "A trial piece or a batch, and how often you replace them.")],
         th="Carrier part numbers we cross-reference",
         rows=[("PVD, 7 × 4-inch", ref("naura-10150-000914c", "NAURA 10150-000914C")), ("Etch, 9 × 4-inch", ref("naura-10150-001103a", "NAURA 10150-001103A")),
               ("Material", OEM), ("Photo on this page", "A representative SiC disc, not one of these part numbers")],
         more=("Search the full part number index", "/en/oem-parts/"), rel=[0, 4, 3],
         faq=[("Will a carrier fit a different chamber?", "Diameter alone cannot establish fit. Two carriers can share a diameter and a pocket count and still differ in the notches, the pin holes, the back face or the edge thickness. If you are moving between tools, send the details of both."),
              ("My part number is not in your index. Can you still quote?", "Yes. The index is only a sample of what we make. Send the full number with its revision letter, plus a drawing or photos with the main dimensions."),
              ("What should I tell you about the process?", "Etch or PVD, the gases and the temperature if you can share them, and how the carrier is held or clamped. These affect the surface finish, the edge design and the material we propose.")]),
    dict(k="repair", slug="wafer-carrier-repair", nav="Wafer Carrier Repair", sub="Regrinding, repolishing, cleaning", full=1,
         title="Wafer Carrier Repair and Resurfacing", h="Wafer carrier <em>resurfacing and repair</em>",
         desc="Worn SiC and alumina wafer carriers reground, repolished and cleaned. Send photos and the remaining thickness for a repair review within 24 hours.",
         lead="Worn carriers and plates reground, repolished and cleaned, so that a part with thickness left does not have to be scrapped. Send photos and the remaining thickness, and we tell you whether a repair makes sense.",
         cta="Request a repair review", ft="Send photos of the worn part", ph="What is worn, current and minimum thickness, how many pieces.", cap="SiC carrier, close-up of the face, pocket and rim. Representative part.", alt="Close-up of a silicon carbide wafer carrier showing the face, the pocket wall and the outer rim",
         facts=[("Reply", "Within 24 hours"), ("Flatness", "Within 15 µm"), ("Parts repaired", "600+ in 12 months")],
         send=[("The worn face", "Photos of both faces and close-ups of the damage, with a scale in the picture."),
               ("Pocket depth", "The depth you need after the repair. Grinding the face makes each pocket shallower, and we can deepen the pockets in the same job if the thickness allows."),
               ("Thickness left", "The current thickness and the minimum you can accept. For a set, measure every piece and send the lowest figure."),
               ("Flatness and finish", "The figures you need, or the drawing."),
               ("Quantity and target date", "How many pieces, and how often they wear out.")],
         th="What we have repaired",
         rows=[("SiC wafer carriers for etch", "330 and 380 mm in diameter"), ("Alumina mounting and polishing plates", "305 to 485 mm in diameter"), ("Ceramic vacuum chucks", "390 mm in diameter"),
               ("Conditioning and working rings", "220 to 525 mm outside diameter")],
         more=("See the repair process step by step", "/en/ceramic-repair/"), rel=[0, 1, 2], oh="How a repair runs", band="Have a worn carrier on the shelf?",
         order=[("Fine grinding", "Worn face ground flat, within 15 µm as standard"), ("Polishing and cleaning", "Matte or bright finish, then ultrasonic and pure-water cleaning"), ("Quantity", "Single pieces and regular batches"),
                ("Turnaround", "Confirmed with the quote, before you ship anything"), ("Packing", "Each part wrapped separately in a cushioned wooden case")],
         faq=[("Can every worn plate be restored?", "No. Cracks, deep wear or too little thickness can rule out resurfacing. Include close-ups of the damaged areas and the minimum finished thickness you can accept."),
              ("Should I ship the part now?", "Please wait until we have confirmed from the photos and dimensions that it can be repaired. That avoids paying freight on a part that has to be replaced."),
              ("What if it cannot be repaired?", "We can quote a new part made to the same dimensions, so that you can compare the two before you decide.")]),
    dict(k="rtp", slug="rtp-sic-trays", nav="SiC Trays for RTP", sub="Raised-platform and thin-ring profiles",
         title="8-inch SiC Trays for RTP", h="8-inch SiC trays for <em>RTP tools</em>",
         desc="Replacement SiC trays for 8-inch RTP tools, in raised-platform and thin-ring profiles. Send a section view and get a quote within 24 hours.",
         lead="Replacement SiC trays for 8-inch rapid thermal processing, made with a raised platform or a thin ring. Send a section view of the wafer support, and we review the profile before we quote.",
         cta="Request a quote", ft="Send a section view or photos of your tray", ph="Tool model, raised platform or thin ring, rim height, quantity.", cap="SiC tray with a raised rim and lift-pin holes. Representative profile.", alt="Silicon carbide tray with a raised rim and three lift-pin holes",
         facts=[("Quote", "Within 24 hours"), ("Lead time", "About 30 days"), ("Wafer size", "8-inch, also 6-inch")],
         send=[("Rim height", "Give the overall height and the rim height as separate dimensions, each with its own tolerance."),
               ("Wafer support", "Raised platform or thin ring, with the step height and width. A top view alone can hide this, so send a section."),
               ("Lift-pin holes", "Number, position and diameter."),
               ("Tool model", "If the tray works with a cover or a base, add those dimensions or a photo of the full stack."),
               ("Quantity and target date", "A trial piece or a batch, and how often you replace them.")],
         th="RTP parts we have made",
         rows=[("8-inch trays", "Raised-platform and thin-ring profiles"), ("Covers and bases", "Covers and flat bases for 8-inch wafers"), ("6-inch trays", "Made to drawing or sample"),
               ("Material", "Silicon carbide, with the grade confirmed at quotation")],
         more=("More on silicon carbide carriers and trays", "/en/sic-wafer-carriers/"), rel=[0, 2, 3],
         faq=[("Which support profile do I have?", "A cross section shows it best. If you are not sure, send photos of both faces, with the height at the center, at the wafer support and at the rim, and we tell you which profile it is."),
              ("Why is silicon carbide used for RTP trays?", "It conducts heat well and stays stiff when hot, so a thin tray can hold its shape while the wafer sits at an even temperature."),
              ("What should I measure on the old tray?", "Outside diameter, overall height, the height and width of the wafer support, and the position of any holes. Note any warp or worn contact areas, so that we do not copy the wear.")]),
    dict(k="blade", slug="ceramic-robot-blades", nav="Ceramic Robot Blades", sub="By part number or drawing", ink=1,
         title="Ceramic Robot Blades for Wafer Transfer", h="Ceramic <em>robot blades</em> for wafer transfer",
         desc="Alumina robot blades for wafer transfer, made to a part number, a drawing or your current blade. Request a blade review within 24 hours.",
         lead="Alumina blades made to a part number, a drawing or the blade you have now. Tell us how it mounts on the arm and where it touches the wafer, and we check the design before we quote.",
         cta="Request a blade review", ft="Send a part number, drawing or photos", ph="Part number if there is one, blade length and thickness, quantity.", cap="Alumina robot blade. Representative part.", alt="Alumina robot blade with a fork end and a mounting end",
         facts=[("Quote", "Within 24 hours"), ("Lead time", "About 30 days"), ("Order size", "From one trial piece")],
         send=[("Wafer contact points", "Position and height of each point. A small change in height can use up the clearance in a cassette or a chamber slot."),
               ("Blade length and thickness", "Include a side view. Give the original dimensions if you have them, not the worn ones."),
               ("Mounting holes", "Hole size and spacing, and how the blade is located on the arm: by pins, by screws or by a machined edge."),
               ("Part number", "The full reference with its revision, if there is one."),
               ("Quantity and target date", "Tell us if you want a trial piece before the batch.")],
         th="Robot part numbers we cross-reference",
         rows=[("Thin blade, robot", ref("amat-0200-40126", "AMAT 0200-40126")), ("Robot finger", ref("naura-10150-002788c", "NAURA 10150-002788C")), ("Material", OEM),
               ("Photo on this page", "A representative alumina blade, not one of these part numbers")],
         more=("Search the full part number index", "/en/oem-parts/"), rel=[6, 1, 0],
         faq=[("Can you check an OEM reference?", "Yes. Include the full reference and revision. We compare it with your drawing or photos before we confirm that a replacement matches."),
              ("Our blade is chipped. Can you still measure it?", "Usually, as long as the mounting end and the contact points are intact. Photograph it next to a scale and mark the damaged area, so that we leave it out of the new design."),
              ("Our robot was taught to a worn blade. Does that matter?", "Yes, so please mention it. We make the new blade to the original dimensions, and the robot position may need to be checked again after you fit it.")]),
    dict(k="fork", slug="wafer-end-effectors", nav="Wafer End Effectors", sub="Alumina forks, made to your spacing", ink=1,
         title="Custom Ceramic Wafer End Effectors", h="Custom ceramic <em>end effectors</em>",
         desc="Custom alumina end effectors for wafer handling, made to your fork opening and contact points. Send a drawing or sketch for a quote within 24 hours.",
         lead="Alumina forks for wafer handling, made to your fork opening and contact points. Send a drawing, or a sketch with the wafer size and the robot interface, and we quote from that.",
         cta="Request a quote", ft="Send a drawing or a sketch of your fork", ph="Wafer size, fork opening, robot interface, quantity.", cap="Alumina transfer forks. Representative parts.", alt="Six alumina wafer transfer forks arranged in a circle",
         facts=[("Quote", "Within 24 hours"), ("Lead time", "About 30 days"), ("Order size", "From one trial piece")],
         send=[("Fork opening", "The distance between the tips and the length of the tips, with the wafer size."),
               ("Wafer contact points", "Where the fork may touch the wafer, and any area it must avoid. The rest of the shape follows from this."),
               ("Robot interface", "Hole pattern, locating features and the thickness of the mounting end."),
               ("Clearance", "A side view with the space above and below the fork, so that it clears the neighboring wafer."),
               ("Quantity and target date", "Tell us if you want a trial piece before the batch.")],
         th="What we can work to",
         rows=[("Alumina grades", "96%, 99%, and 99.5% or higher"), ("Smallest hole", "0.1 mm in diameter"), ("Starting point", "A drawing, a sketch or a used part"),
               ("Other materials", "Metal fingers and PEEK parts, also to drawing")],
         more=("What to include when you ask for a quote", "/en/insights/how-to-get-a-quote-replacement-ceramic-part/"), rel=[5, 1, 0],
         faq=[("Can one design cover two wafer sizes?", "Sometimes. It depends on whether both wafers can rest on separate contact points without blocking each other. Send both wafer sizes and the slot dimensions, and we check it on the drawing."),
              ("Our current fork is metal. Can you make it in ceramic?", "Often, but not as a direct copy. Ceramic is stiff but brittle, so thin sections and the mounting area may need more thickness. Send the current drawing and we mark what should change."),
              ("Can we order one piece to test first?", "Yes. We quote single trial pieces as well as batches. Tell us the planned quantity too, so that the quote can show both prices.")]),
]

ORDER = [("Machining tolerance", "±0.02–0.1 mm, depending on geometry, confirmed on drawing review"), ("Quantity", "Single trial pieces and batches, all made to order"),
         ("Lead time", "About 30 days, confirmed with the quote"), ("Documents", "Certificate of Conformance and dimensional report with every lot"), ("Drawings", "We sign an NDA as standard")]

# 照片在 600×500 画面里的位置 img=(左, 上, 宽)，以及三个编号的文字、标签位置、引线和端点
MARKS = json.loads((Path(__file__).parent / "product_marks.json").read_text(encoding="utf-8"))

GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-3X69MHYF3K"></script>
<script>
window.dataLayer=window.dataLayer||[];
function gtag(){dataLayer.push(arguments);}
gtag('js',new Date());
gtag('config','G-3X69MHYF3K');
gtag('config','AW-18467829651');
/* 点击统计：询价按钮、邮箱、电话（邮箱和电话的事件名与首页相同） */
document.addEventListener('click',function(ev){try{
 var a=ev.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';
 if(a.hasAttribute('data-ask'))gtag('event','product_quote_click',{product:a.getAttribute('data-ask')});
 else if(h.indexOf('mailto:')===0)gtag('event','email_click');
 else if(h.indexOf('tel:')===0)gtag('event','phone_click');
}catch(x){}},true);
/* 询盘来源：和首页用同一个 bld_src，从这里点到首页表单时来源不丢 */
(function(){try{
 var keys=['gclid','gbraid','wbraid','utm_source','utm_medium','utm_campaign','utm_term','utm_content'],q=new URLSearchParams(location.search);
 var hit=keys.filter(function(k){return q.get(k);}).map(function(k){return k+'='+q.get(k);}).join('; ');
 if(!hit){if(sessionStorage.getItem('bld_src'))return;var r='';try{r=document.referrer?new URL(document.referrer).hostname:'';}catch(x){}if(r&&r!==location.hostname)hit='referrer='+r;}
 if(hit)sessionStorage.setItem('bld_src',hit);
}catch(x){}})();
</script>"""
ARROW = '<svg viewBox="0 0 18 10" width="18" height="10" aria-hidden="true"><path d="M0 5h16M12 1l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'

path = lambda i: f"/en/products/{P[i]['slug']}/"
plain = lambda s: s.replace("<em>", "").replace("</em>", "")
link = lambda i: f'<a data-route href="{path(i)}">{e(P[i]["nav"])}</a>'
nb = lambda s: re.sub(r"(\d-inch)", r'<span class="nb">\1</span>', s)  # “8-inch” 不在连字符处换行
table = lambda rows: "<table>" + "".join(f'<tr><th scope="row">{nb(a)}</th><td>{nb(b)}</td></tr>' for a, b in rows) + "</table>"


def stage(p):
    m = MARKS[p["k"]]
    x, y, w = m["img"]
    lines = "".join(f'<path d="{d}"/>' for d in m["lines"])
    dots = "".join(f'<circle cx="{cx}" cy="{cy}" r="5"/>' for cx, cy in m["dots"])
    tags = "".join(f'<span class="tag" style="{t["at"]}"><b>{n}</b>{t["t"]}</span>' for n, t in enumerate(m["tags"], 1))
    cls = "stage" + (" ink" if p.get("ink") else "") + (" full" if p.get("full") else "")
    return (f'<div class="{cls}"><img src="part.webp" width="{m["px"][0]}" height="{m["px"][1]}" alt="{e(p["alt"])}" fetchpriority="high" style="left:{x/6:.2f}%;top:{y/5:.2f}%;width:{w/6:.2f}%">'
            f'<svg viewBox="0 0 600 500" aria-hidden="true"><g class="halo">{lines}</g><g class="lead">{lines}</g>{dots}</svg>{tags}</div>')


def card(i):
    q = P[i]
    return (f'<a class="card" data-route href="{path(i)}"><span class="thumb{" ink" if q.get("ink") else ""}{" full" if q.get("full") else ""}{" left" if q["k"] == "icp_pvd" else ""}"><img src="{path(i)}thumb.webp" width="320" height="320" alt="" loading="lazy"></span>'
            f'<span class="name">{e(q["nav"])}</span><span class="sub">{e(q["sub"])}</span></a>')


def page(i):
    p = P[i]
    url, h = SITE + path(i), plain(p["h"])
    ask = f'data-ask="{p["k"]}" href="#quote"'
    mail = f'mailto:sales@bilateral.top?subject={p["nav"].replace("&", "and").replace(" ", "%20")}'
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/en/"}, {"@type": "ListItem", "position": 2, "name": h, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]}, ensure_ascii=False)
    send = "".join(f'<li{" class=on" if n <= 3 else ""}><h3>{t}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(p["send"], 1))
    faq = "".join(f"<div><h3>{q}</h3><p>{a}</p></div>" for q, a in p["faq"])
    facts = "".join(f"<div><dt>{a}</dt><dd>{nb(b)}</dd></div>" for a, b in p["facts"])
    review = "a repair review" if p["k"] == "repair" else "a quote"
    en = Q.T["en"]
    form = Q.form("en", title=p["ft"], subject=p["nav"]).replace(e(en["need_ph"]), e(p["ph"])).replace(f'>{en["btn"]}</button>', f'>{p["cta"]}</button>')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])} | Bilateral Electronics</title>
<meta name="description" content="{e(p["desc"])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE + p["canon"] if p.get("canon") else url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Shanghai Bilateral Electronics">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/en/products/seal.webp" type="image/webp">
<link rel="preload" href="/en/products/fonts/serif-900.woff2" as="font" type="font/woff2" crossorigin>
<style>{Q.CSS.strip()}</style>
<link rel="stylesheet" href="/en/products/parts.css">
<script type="application/ld+json">{ld}</script>
{GA}
<script defer src="/en/products/route.js"></script>
<script defer src="/bld-measure.js"></script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" data-route href="/en/"><img src="/en/products/seal.webp" width="25" height="34" alt="">Bilateral Electronics</a>
<nav aria-label="Main"><details class="menu"><summary>All products</summary><div>{"".join(map(link, range(7)))}</div></details><a class="opt" data-route href="/en/oem-parts/">Part index</a><a class="ask" {ask}>Inquiry</a></nav>
</div></header>
<main>
<section class="hero wrap">
<div class="say">
<p class="crumb"><a data-route href="/en/">Home</a> / {e(p["nav"])}</p>
<h1>{nb(p["h"])}</h1>
<p class="intro">{nb(p["lead"])}</p>
<div class="act"><a class="cta" {ask}>{p["cta"]} {ARROW}</a><a class="mail" href="{mail}">sales@bilateral.top</a></div>
<dl class="facts">{facts}</dl>
</div>
<figure>{stage(p)}<figcaption>{p["cap"]}</figcaption></figure>
</section>
<section class="two wrap">
<div><h2>What to send for {review}</h2><p class="hint">Items 1 to 3 are marked on the photo above. Photos and rough dimensions are enough to start.</p><ol class="send">{send}</ol></div>
<div class="ask-col">{form}</div>
</section>
<section class="two even wrap">
<div><h2>{p["th"]}</h2>{table(p["rows"])}<p class="more"><a class="ref" data-route href="{p["more"][1]}">{p["more"][0]}</a></p></div>
<div><h2>{p.get("oh", "Tolerances and delivery")}</h2>{table(p.get("order", ORDER))}</div>
</section>
<section class="wrap rule"><h2>Common questions</h2><div class="faq">{faq}</div></section>
<section class="wrap rule rel"><h2>Related parts</h2><div class="cards">{"".join(map(card, p["rel"]))}</div></section>
</main>
<section class="band"><div class="wrap"><p>{p.get("band", "Have a drawing waiting for a quote?")}</p><a class="cta" {ask}>{p["cta"]} {ARROW}</a></div></section>
<footer><div class="wrap">
<p><b>Shanghai Bilateral Electronics</b> Ceramic and metal parts for semiconductor equipment, made to drawing, sample or part number.</p>
<p><a href="{mail}">sales@bilateral.top</a> · Phone / WeChat ID: <a href="tel:+8615316555536">+86 153 1655 5536</a> · Bldg 20, No.136 Yuhai East Rd, Qianwan, Ningbo, Zhejiang, China</p>
<p class="legal">All OEM brand names and part numbers are trademarks of their respective owners and are used for identification only. Shanghai Bilateral Electronics is an independent supplier and is not affiliated with, authorized by, or endorsed by the original equipment manufacturers.</p>
<p class="legal">© 2009–2027 Shanghai Bilateral Electronics Technology Co., Ltd.</p>
</div></footer>
<script>
(function(){{var m=document.querySelector('.menu');
 document.addEventListener('click',function(e){{if(m.open&&!m.contains(e.target))m.open=false;}});
 document.addEventListener('keydown',function(e){{if(e.key==='Escape')m.open=false;}});}})();
</script>
</body>
</html>
'''


if __name__ == "__main__":
    for i in range(7):
        f = Path("." + path(i) + "index.html")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(page(i), encoding="utf-8")
        print("写好", f)
