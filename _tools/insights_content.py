"""英文技术文章内容（给 _tools/build_insights.py 用）。

口径要求（和外联邮件一致）：
- 交期约 30 天（用户 2026-12-31 定）；全部按单生产，不备库存；COC 随每批；通常比原厂便宜 20–40%；收到件号或图纸 24 小时内报价；图纸默认签 NDA
- 不写具体件号对应的材料（材料按件确认，保密）
- 不说 authorized / official / genuine OEM；品牌名和件号只用于识别兼容性
- 不点客户名
"""

DATE = "2026-12-14"

ARTICLES = [
{
"slug": "ultima-hdp-cvd-ceramic-parts",
"updated": "2027-01-02",
"title": "Ultima HDP-CVD ceramic parts: nozzles, covers, collars and domes",
"desc": "OEM-equivalent ceramic replacement parts for Applied Materials Ultima HDP-CVD chambers: 4-hole baffle nozzles, side gas nozzles, low-profile covers, chamber collars and domes. Part numbers, what to check, and how to order.",
"kicker": "Tool guide · HDP-CVD",
"pns": ["0200-01009", "0200-18093", "0200-18081", "0200-18109", "0200-01006"],
"body": """
<p>High-density plasma CVD chambers such as the Applied Materials Ultima on the Centura platform are among the hardest environments a ceramic part sees: a dense plasma sits directly against the dome and gas-delivery hardware, and every chamber clean adds more wear. That makes the chamber ceramics some of the most frequently replaced, and most expensive, consumables on an HDP-CVD tool.</p>
<p>This page lists the Ultima and HDP-CVD ceramic parts we already cross-reference, what refurbishers and fab maintenance teams usually check before switching to a second source, and how to get a quote.</p>

<h2>Ultima / HDP-CVD part numbers we make</h2>
{PARTS}

<h2>Where these parts sit in the chamber</h2>
<ul>
<li><b>Gas nozzles</b> (top baffle nozzles and side nozzles) inject process gas around the wafer. Hole size, hole angle and the position of each hole relative to the mounting face set the gas distribution, so these are machined to tight positional tolerances and checked hole by hole.</li>
<li><b>Covers and collars</b> are rings that sit around the electrostatic chuck. The collar is next to the wafer and the cover goes around it. Together they keep the plasma off the chuck flange and the parts below, so how they fit each other and the chuck matters more than appearance.</li>
<li><b>Domes</b> form the top of the chamber, under the RF coil. They are the largest and most valuable ceramic part in an HDP chamber, and are often replaced on a planned schedule.</li>
</ul>

<h2>What to check before qualifying a replacement</h2>
<ol>
<li><b>Material and grade.</b> A replacement should match the original material and purity grade. We confirm the material for each part number at quotation, and state it on the Certificate of Conformance (COC) that ships with every lot.</li>
<li><b>Critical dimensions.</b> For nozzles: hole diameter, hole angle and positional tolerance. For covers and collars: the mating diameters and the flatness of the faces they rest on. For domes: the sealing face and the inside diameter. Every lot ships with a dimensional report.</li>
<li><b>Surface condition.</b> Surface finish on plasma-facing and sealing faces, and cleanliness. Parts are cleaned and packed in a Class 100 cleanroom.</li>
<li><b>A first-article trial.</b> Most teams start with one part number on one chamber before moving volume. That is the lowest-risk way to compare fit, particle performance and life against the part you use today.</li>
</ol>

<h2>Lead time, price and documentation</h2>
<p>All parts are made to order. Lead time is about 30 days depending on complexity, and pricing is typically 20–40% below what OEM-sourced ceramics cost. Machining tolerances run ±0.02–0.1 mm depending on geometry and material, with flatness down to 1 μm and holes down to 0.1 mm diameter.</p>
<p>Not on the list? Send us the OEM part number together with a drawing or a used sample. We measure and map the part, then quote it the same way.</p>
""",
},
{
"slug": "dxz-txz-cvd-heater-cover-plates-lift-pins",
"title": "DxZ and TxZ CVD chambers: replacement heater cover plates and ceramic lift pins",
"desc": "OEM-equivalent replacement heater cover plates (plain and dimpled) for 200 mm DxZ CVD chambers and ceramic lift pins for 300 mm TxZ heaters. What matters for flatness, fit and wafer contact, and how to order.",
"kicker": "Tool guide · CVD",
"pns": ["0200-36630", "0200-36631", "0200-02398"],
"body": """
<p>In single-wafer thermal and plasma CVD chambers such as the Applied Materials DxZ and TxZ, the wafer sits on a heater. The ceramic parts between the heater and the wafer, the cover plate on top and the lift pins that raise and lower the wafer, decide how evenly heat reaches the wafer and how cleanly it is handled. They wear, crack or pick up deposits over time and are replaced regularly.</p>

<h2>DxZ / TxZ part numbers we make</h2>
{PARTS}

<h2>Heater cover plates: what matters</h2>
<ul>
<li><b>Flatness and thickness uniformity.</b> A cover plate that is not flat, or varies in thickness, changes the gap to the wafer and shows up as non-uniform film thickness. We machine to flatness down to 1 μm and report it for every lot.</li>
<li><b>Surface pattern.</b> Dimpled cover plates carry a pattern of raised contact points that reduces the wafer contact area. The pattern height and spacing are part of the drawing and are measured, not just inspected visually.</li>
<li><b>Fit to the heater.</b> Outer diameter, pin holes and any locating features must line up with the heater and lift-pin positions.</li>
</ul>

<h2>Lift pins: what matters</h2>
<ul>
<li><b>Length and head geometry</b>, so all pins lift the wafer level.</li>
<li><b>Straightness and surface finish</b>, so pins slide freely in the heater without sticking or generating particles.</li>
<li><b>Lot-to-lot consistency.</b> Pins are usually replaced as a set; a dimensional report with every lot makes it easy to confirm a new set matches.</li>
</ul>

<h2>How we supply them</h2>
<p>Same material and grade as the original part, confirmed at quotation and stated on the COC. Made to order, lead time about 30 days, typically 20–40% below OEM pricing, with a quote within 24 hours of receiving a part number or drawing. If your heater uses a different cover plate or pin, send the part number plus a drawing or a used sample and we will quote it.</p>
""",
},
{
"slug": "endura-pvd-ceramic-parts",
"updated": "2027-01-01",
"title": "Endura PVD ceramic parts: Vectra IMP coil supports, deposition rings, shutter disks and shields",
"desc": "OEM-equivalent replacement parts for Applied Materials Endura PVD chambers: Vectra IMP coil supports, feedthroughs and labyrinths, CleanCoat deposition rings and shields, cover rings and Encore shutter disks. Part numbers and ordering.",
"kicker": "Tool guide · PVD",
"pns": ["0200-00299", "0200-20175", "0200-20217", "0200-06870", "0021-95245", "0020-45231", "0021-64644",
        "0020-23549", "0020-02345", "0020-02344", "0020-08299", "0020-02348", "0021-19688", "0020-02343", "0200-02916", "0200-01326",
        "0021-25014", "0020-47196", "0020-22586", "0040-70836", "0020-28937", "0020-29202", "0042-13115"],
"body": """
<p>Physical vapor deposition chambers on the Applied Materials Endura platform use a kit of rings, shields and insulators around the target and the wafer. Some of these parts collect deposited metal and are swapped at every kit change; others, such as the coil-support insulators in ionized-metal-plasma (IMP) sources, isolate RF hardware and must hold their shape and insulation over many cycles.</p>

<h2>Endura PVD part numbers we make</h2>
{PARTS}
<p>Where the last column only says PVD, open the part page to see whether the chamber is confirmed. If it is not, send your tool model with the request and we check it.</p>

<h2>Vectra IMP coil hardware</h2>
<p>In a Vectra IMP chamber an RF coil inside the chamber ionizes the sputtered metal. The coil is held by insulating supports and fed through the chamber wall, with labyrinth parts that block a line-of-sight path for deposition. These ceramic insulators are small but critical: if they crack or become coated, the coil can short or arc. Replacements need the original dimensions, the same insulating material grade and clean, defect-free surfaces.</p>

<h2>Process kit: deposition rings, cover rings, shields and shutter disks</h2>
<ul>
<li><b>Deposition and cover rings</b> sit around the wafer edge and catch film that would otherwise reach the pedestal.</li>
<li><b>Shields</b> line the chamber and are usually the largest kit part. 300 mm SIP kits split them into an upper, an inner and a lower shield, with separate clamps to hold them.</li>
<li><b>Shutter disks</b> cover the pedestal during target burn-in and pasting. A shutter arm moves the disk in and out.</li>
<li><b>Clamp rings</b> hold the wafer down in chambers without an electrostatic chuck, and <b>pedestal covers</b> keep metal off the pedestal. You mostly find them on 150 mm and 200 mm tools.</li>
</ul>
<p>For kit parts the fit to the pedestal and adjacent rings, and the surface prepared for film adhesion, are what decide kit life.</p>

<h2>How we supply them</h2>
<p>We make ceramic and metal PVD parts to the OEM part number, a drawing or a used sample. Same material and grade as the original, COC with every lot, dimensional report, NDA on customer drawings as standard. Lead time is about 30 days depending on complexity, typically 20–40% below OEM pricing.</p>
""",
},
{
"slug": "p5000-ceramic-parts",
"date": "2026-12-29",
"title": "P5000 ceramic parts: a guide for Precision 5000 etch and CVD chambers",
"desc": "Which ceramic and quartz parts wear in Applied Materials P5000 etch and CVD chambers, how to identify them by chamber and wafer size, what to measure, and how to get replacements made.",
"kicker": "Tool guide · P5000",
"pns": ["0200-36630", "0200-36631"],
"body": """
<p>The Applied Materials Precision 5000, usually called the P5000, is a single-wafer cluster tool that still runs in 150 mm and 200 mm fabs, university cleanrooms and refurbishing shops. The mainframe is simple and can be kept going for a long time. What tends to stop a chamber is a small insulating part: a cracked lift finger, a worn clamp ring cover, a chipped quartz ring.</p>
<p>This guide covers where those parts sit, how to describe one so that a supplier can quote it, and what to measure before you order.</p>

<h2>First, identify the chamber</h2>
<p>“P5000” names the mainframe, not the chamber. One tool can carry etch and CVD chambers side by side, and two P5000s with the same label can need different parts. Three questions settle most of it:</p>
<ol>
<li><b>What does the chamber do?</b> Dielectric etch, silicon or metal etch, sputter etch, or CVD (oxide, nitride, TEOS). Each has its own kit.</li>
<li><b>Which wafer size is it set up for now?</b> Many tools were converted between 150 mm and 200 mm, so go by the installed kit, not the original order.</li>
<li><b>How is the wafer held?</b> Some etch chambers clamp the wafer mechanically at the edge, others use an electrostatic chuck. The parts around the wafer are different.</li>
</ol>

<h2>Parts that wear in etch chambers</h2>
<p>P5000 etch chambers are reactive ion etchers with a magnetic field that makes the plasma denser. The insulating parts around the wafer are exposed to that plasma on every run.</p>
<table class="grp"><thead><tr><th style="width:27%">Part</th><th style="width:36%">What it does</th><th style="width:auto">What usually ends its life</th></tr></thead><tbody>
<tr><td>Clamp ring and clamp ring cover</td><td>Holds the wafer edge down against helium pressure on the back side, and shields the clamp from plasma</td><td>Erosion at the inner edge, chipped contact points, uneven contact and helium leak errors</td></tr>
<tr><td>Rings and shields around the pedestal</td><td>Keep the plasma over the wafer and off the metal parts</td><td>Thinning, a step worn at the wafer edge, cracks after cleaning</td></tr>
<tr><td>Lift pins or lift fingers</td><td>Raise the wafer so the robot blade can reach under it</td><td>Broken tips, uneven height, rough contact faces that shed particles</td></tr>
<tr><td>Windows and small insulators</td><td>Let the endpoint signal out, isolate RF hardware</td><td>Clouding, coating, cracks</td></tr>
</tbody></table>

<h2>Parts that wear in CVD chambers</h2>
<p>Many P5000 CVD chambers heat the susceptor with lamps, and the chamber is cleaned regularly with fluorine-based gases. Ceramic parts see heat cycles and cleaning chemistry together.</p>
<ul>
<li><b>Lift fingers and susceptor supports.</b> Thin, long and loaded at one end, so they break in handling more often than they wear out. All fingers in a set have to sit at the same height, or the wafer slides or lands off centre.</li>
<li><b>Rings around the susceptor and the pumping channel.</b> They guide gas flow at the wafer edge. A chipped or warped ring shows up as an edge thickness problem.</li>
<li><b>Windows.</b> In lamp-heated chambers a clouded or coated window changes how much heat reaches the susceptor.</li>
<li><b>Heater cover plates and lift pins,</b> where the chamber uses a resistive heater, as DxZ chambers do.</li>
</ul>

<h2>Part names and numbers you may come across</h2>
<p>These numbers appear in public second-source and surplus lists as P5000 items. We give them to help you identify what you have. They are not on our cross-reference list, so for these we would work from a drawing or a sample.</p>
<table class="grp"><thead><tr><th style="width:27%">Number in listings</th><th style="width:auto">Described as</th><th style="width:24%">Wafer size</th></tr></thead><tbody>
<tr><td>0200-09735</td><td>Cover, clamping ring (etch)</td><td>150 mm</td></tr>
<tr><td>0200-09759</td><td>Shield, pedestal (etch)</td><td>150 mm</td></tr>
<tr><td>0200-09086</td><td>Ring, sputter etch</td><td>200 mm</td></tr>
<tr><td>0200-09087</td><td>Ring, thick, sputter etch</td><td>150 mm</td></tr>
<tr><td>0200-09933</td><td>Pin, wafer lift, heater (CVD)</td><td>200 mm</td></tr>
<tr><td>0200-10464</td><td>Adapter ring, common silane</td><td>200 mm</td></tr>
</tbody></table>
<p>Listings copy each other and are sometimes wrong. Check the number against the part itself, and see our note on <a href="/en/insights/applied-materials-part-number-guide/">reading Applied Materials part numbers</a>.</p>

<h2>DxZ parts already on our list</h2>
<p>If your chamber is a 200 mm DxZ, we already cross-reference these heater cover plates:</p>
{PARTS}
<p>There is more on them in the <a href="/en/insights/dxz-txz-cvd-heater-cover-plates-lift-pins/">DxZ and TxZ guide</a>.</p>

<h2>What to measure before you ask for a quote</h2>
<table class="grp"><thead><tr><th style="width:27%">Part</th><th style="width:auto">Dimensions that decide whether it works</th></tr></thead><tbody>
<tr><td>Lift finger or pin</td><td>Overall length, height from the mounting face to the wafer contact, tip shape, mounting hole size and position. Measure the whole set.</td></tr>
<tr><td>Clamp ring or cover</td><td>Inner diameter, contact width at the wafer edge, flatness, flat or notch position, mounting holes</td></tr>
<tr><td>Focus or edge ring</td><td>Inner and outer diameter, step height and depth, thickness on an area that never faced the plasma</td></tr>
<tr><td>Window</td><td>Diameter, thickness, sealing face finish, edge chamfer</td></tr>
</tbody></table>
<p>Worn faces are no longer at their design height, so note which face saw the plasma. If you have an unused part, measure that one. Our note on <a href="/en/insights/reverse-engineering-ceramic-chamber-parts/">making a part from a used sample</a> explains the limits.</p>

<h2>Replace, repair or remake?</h2>
<ul>
<li><b>Broken fingers and pins:</b> replace, and as a set, so the heights match.</li>
<li><b>Worn flat plates and rings:</b> sometimes they can be reground if enough thickness is left and the assembly can take a thinner part. See <a href="/en/ceramic-repair/">ceramic part repair</a>.</li>
<li><b>Parts nobody lists any more:</b> have your last good one measured before it goes back into the chamber. A confirmed drawing turns the next failure into a normal order.</li>
</ul>

<h2>How we can help</h2>
<p>We make replacement parts in alumina, quartz, silicon carbide and other technical ceramics, from a drawing or a used part. Tell us the chamber, the wafer size and the wafer clamping type, and send photos with a few dimensions. We reply within 24 hours and confirm the material and grade with the quote. Single pieces can be quoted, which suits labs with one tool. Parts are made to order in about 30 days and ship with a Certificate of Conformance and a dimensional report. Please have used parts cleaned and decontaminated before you ship them.</p>
""",
},
{
"slug": "qualify-second-source-chamber-ceramics",
"updated": "2026-12-26",
"title": "Second source for semiconductor consumables: how to qualify ceramic chamber parts",
"desc": "How to qualify a second source for semiconductor consumables such as ceramic rings, nozzles and lift pins: which part to start with, what documents to ask for, how to run the trial, and warning signs.",
"kicker": "Buyer's guide",
"pns": [],
"body": """
<p>A second source for a semiconductor consumable is another manufacturer, besides the tool maker, that can supply the same wear part to the same fit and material. For ceramic chamber parts (rings, domes, nozzles, lift pins, insulators) the usual reasons are cost, lead time and the risk of depending on one supplier. The risk is that these parts sit in or near the plasma, so a poor match shows up as particles, drift or a tool that is down. The steps below keep that risk small.</p>

<h2>Which consumable to second-source first</h2>
<p>Do not start with the most expensive part. Start with one where a mistake is cheap and easy to see, then move up.</p>
<table class="grp"><thead><tr><th style="width:18%">Order</th><th style="width:36%">Typical parts</th><th style="width:auto">Why</th></tr></thead><tbody>
<tr><td>First</td><td>Lift pins, spacers, insulators, simple cover plates</td><td>Few critical dimensions, easy to inspect, quick to swap back</td></tr>
<tr><td>Next</td><td>Gas nozzles, cover rings, clamp rings, deposition rings</td><td>Fit and surface finish matter more; compare particles and service life</td></tr>
<tr><td>Last</td><td>Focus rings, domes, large parts close to the wafer</td><td>Direct effect on the process, higher part cost, longer trial</td></tr>
</tbody></table>
<p>Within each group, choose a part you replace often. You get a result sooner, and the saving repeats.</p>

<h2>1. Start from the part number and the drawing</h2>
<p>The OEM part number identifies the part; a drawing or a used sample defines it. If you own the drawing, share it under NDA. If you do not, a used part can be measured, with <a href="/en/insights/reverse-engineering-ceramic-chamber-parts/">some limits on what a worn sample can tell you</a>. Include the revision, the tool model and the wafer size, because the same number can exist in more than one version.</p>

<h2>2. Match the material and grade, not just the name</h2>
<p>“Alumina” or “silicon carbide” covers a wide range of purities and grain structures, and the grade affects plasma erosion, particles and metal contamination. Ask the supplier to confirm the material and grade for your part in writing, and to state it on the certificate.</p>

<h2>3. Ask for the same documents with every lot</h2>
<table class="grp"><thead><tr><th style="width:32%">Document</th><th style="width:auto">What to look for</th></tr></thead><tbody>
<tr><td>Certificate of Conformance (COC)</td><td>Part number, lot, material and grade, for the lot you received</td></tr>
<tr><td>Dimensional report</td><td>Measured values for the critical features, not only “pass”</td></tr>
<tr><td>Quality system certificate</td><td>For example ISO 9001, with its scope and expiry date</td></tr>
<tr><td>Change notice</td><td>An agreement that you are told before the material, the process or the site changes</td></tr>
</tbody></table>
<p>The change notice is the one buyers forget. A part that passed the trial is only qualified as long as it is still made the same way.</p>

<h2>4. Run a first-article trial on one chamber</h2>
<ol>
<li>Record a baseline with the current part: particle counts, process results and hours or wafers to replacement.</li>
<li>Inspect the first article against the drawing before it goes near the tool. Our <a href="/en/insights/first-article-inspection-ceramic-parts/">first-article inspection guide</a> lists what to measure.</li>
<li>Clean it with your normal procedure, install it on one chamber and change nothing else.</li>
<li>Agree the pass limits before the trial starts, and keep a known good part ready to swap back.</li>
<li>Run to the normal replacement point, then compare wear as well as process results.</li>
</ol>
<p>A trial that stops after the first week proves fit. It does not prove service life.</p>

<h2>5. Compare cost per wafer, not price per part</h2>
<p>A cheaper part that lasts half as long is not cheaper. Divide the part price by the wafers it ran, and add the downtime for each change. There is a worked comparison in <a href="/en/insights/oem-vs-second-source-vs-used-ceramic-parts/">OEM, second source or used</a>.</p>

<h2>6. Agree drawings, lead time and repeat orders</h2>
<p>An NDA on customer drawings should be standard. Second-source parts are usually made to order, so agree the lead time for the first article and for repeat orders, and place the repeat order before you run low on the original part.</p>

<h2>Warning signs in a second-source supplier</h2>
<ul>
<li>A price for a complex part with no question about revision, wafer size or critical dimensions</li>
<li>“Same as OEM” with no material grade in writing</li>
<li>A report that shows only ticks, or the same numbers for every lot</li>
<li>Claims of OEM approval that the supplier cannot document</li>
</ul>

<h2>How Bilateral works</h2>
<p>We make OEM-equivalent ceramic parts from a part number, a drawing or a used sample. We reply with a quote within 24 hours, confirm material and grade at quotation, and ship every lot with a COC and a dimensional report. NDA is standard. Parts are made to order in about 30 days, single trial pieces included, and pricing is typically 20–40% below OEM. You can check the <a href="/en/oem-parts/">part numbers we already cross-reference</a>; if yours is not there, send the number and photos.</p>
""",
},
{
"slug": "ceramic-materials-semiconductor-equipment",
"title": "Alumina, SiC, AlN, quartz and more: ceramics used in semiconductor equipment",
"desc": "An overview of the advanced ceramics used in semiconductor process chambers: alumina, silicon carbide, aluminum nitride, silicon nitride, boron carbide, boron nitride, quartz, zirconia and porous ceramic, and where each is typically used.",
"kicker": "Materials",
"pns": [],
"body": """
<p>Semiconductor equipment uses ceramics wherever a part must survive plasma, high temperature or aggressive chemistry while staying dimensionally stable and electrically insulating. No single ceramic does everything; each family trades off erosion resistance, thermal behavior, strength and cost. This is a practical overview of the materials we work with and where they are typically used.</p>

<h2>Alumina (Al₂O₃)</h2>
<p>The workhorse of chamber ceramics: good plasma and corrosion resistance, electrically insulating, and machinable to tight tolerances. Typical uses include rings, nozzles, covers, insulators and domes. Purity grade matters: higher-purity alumina generally erodes more slowly and releases fewer contaminants.</p>

<h2>Silicon carbide (SiC)</h2>
<p>High thermal conductivity, high stiffness and good high-temperature strength. Used for carriers, rings and components that must stay flat and stiff at temperature, including in epitaxy and power-device processes. See <a href="/en/sic-wafer-carriers/">SiC wafer carriers</a>.</p>

<h2>Aluminum nitride (AlN)</h2>
<p>Combines high thermal conductivity with electrical insulation, which makes it a common choice for heater and electrostatic chuck components where heat must move but current must not.</p>

<h2>Silicon nitride (Si₃N₄)</h2>
<p>High strength and fracture toughness with good thermal-shock resistance, used where parts see mechanical load or fast temperature changes.</p>

<h2>Boron carbide (B₄C) and boron nitride (BN)</h2>
<p>Boron carbide is extremely hard and suits wear parts and some ion-implant applications. Boron nitride is easy to machine, stable at high temperature and electrically insulating.</p>

<h2>Quartz (SiO₂) and zirconia (ZrO₂)</h2>
<p>Quartz offers low thermal expansion and high purity for diffusion, optical and some etch applications: tubes, boats, tanks, windows and rings. Zirconia is tough and wear resistant, and suits small structural and wear parts.</p>

<h2>Porous ceramic and SiC-coated graphite</h2>
<p>Porous ceramic lets air pass through a flat surface, so a vacuum chuck can hold a thin wafer evenly without grooves or large holes. SiC-coated graphite is used for wafer carriers and susceptors that need fast heating with a sealed surface.</p>

<h2>Material is confirmed part by part</h2>
<p>For an OEM-equivalent replacement the rule is simple: use the same material and grade as the original part. We confirm the material for each part number at quotation and state it on the Certificate of Conformance. The company is ISO 9001 certified.</p>
""",
},
{
"slug": "how-to-get-a-quote-replacement-ceramic-part",
"title": "How to get a quote for an OEM-equivalent ceramic part",
"desc": "What to send to get a fast, accurate quote for an OEM-equivalent ceramic replacement part (part number, quantity, drawing or sample) and what happens from quotation to delivery.",
"kicker": "How to order",
"pns": [],
"body": """
<p>Most quotes we send start from a single line: an OEM part number and a quantity. This page explains what helps us quote quickly and accurately, and what happens between the quote and delivery.</p>

<h2>What to send</h2>
<ol>
<li><b>The OEM part number</b> (for example AMAT 0200-01009) and the tool or chamber it is used on, if you know it.</li>
<li><b>Quantity</b>, and whether it is a one-off, a first article or a recurring need.</li>
<li><b>Required date.</b></li>
<li><b>A drawing, or photos of the used part.</b> For parts we have not made before, a drawing or a physical sample lets us measure and map the part.</li>
</ol>
<p>Drawings are covered by an NDA as standard.</p>

<h2>What happens next</h2>
<ol>
<li><b>Quote within 24 hours.</b> Price, lead time and any questions about critical features.</li>
<li><b>Technical review.</b> We confirm material and grade, critical dimensions and the inspection plan; if needed we ask for a sample.</li>
<li><b>Production and inspection.</b> Made to order in about 30 days depending on complexity, with a full dimensional report.</li>
<li><b>Delivery.</b> Cleaned and packed in a Class 100 cleanroom, shipped with a Certificate of Conformance.</li>
</ol>

<h2>Check the cross-reference first</h2>
<p>We already cross-reference more than 90 OEM part numbers across Applied Materials, Lam Research, NAURA, SPTS, Veeco and AMEC, mapped to tool and chamber where known. You can browse them in the <a href="/en/oem-parts/">part index</a> or download the <a href="/files/Bilateral_OEM_Cross_Reference_by_Model.pdf">cross-reference by tool model (PDF)</a>. Parts not on the list can still be quoted from a part number plus a drawing or sample.</p>
""",
},
{
"slug": "oem-vs-second-source-vs-used-ceramic-parts",
"date": "2026-12-24",
"title": "OEM, second source or used: what a ceramic chamber part really costs",
"desc": "How to compare OEM, second-source and used ceramic chamber parts on cost per hour of service instead of purchase price, where each option makes sense, and what to ask before comparing quotes.",
"kicker": "Buyer's guide",
"pns": [],
"body": """
<p>Quotes for the same ceramic ring can be far apart, and the lowest one is not always the cheapest part. What matters on a production tool is what the part costs for every hour it runs, including the work of getting it qualified and the risk of it failing early. This is a simple way to compare an OEM part, a second-source part and a used one.</p>

<h2>What you are really comparing</h2>
<table class="grp"><thead><tr><th style="width:20%">Option</th><th style="width:27%">Strong point</th><th style="width:auto">What to watch</th></tr></thead><tbody>
<tr><td>New, from the OEM</td><td>Known fit, no qualification work</td><td>Price, lead time, and whether the part is still supported for older tools</td></tr>
<tr><td>New, second source</td><td>Lower price, made to order even when the OEM has stopped</td><td>One-time qualification; material and dimensions must be documented</td></tr>
<tr><td>Used or surplus</td><td>Fast and cheap if the exact part is on a shelf</td><td>Unknown hours, hidden cracks, old deposits, no certificate</td></tr>
</tbody></table>

<h2>Work out cost per hour, not price per part</h2>
<p>For any part that wears, compare this number:</p>
<p><b>(part price + install and requalification cost) ÷ service life</b></p>
<p>Here is an example with index numbers, taking the OEM price as 100:</p>
<table class="grp"><thead><tr><th style="width:28%">&nbsp;</th><th style="width:22%">OEM</th><th style="width:25%">Second source</th><th style="width:auto">Used</th></tr></thead><tbody>
<tr><td>Part price</td><td>100</td><td>70</td><td>35</td></tr>
<tr><td>Extra qualification, per part</td><td>0</td><td>5</td><td>5</td></tr>
<tr><td>Service life</td><td>1,000 h</td><td>1,000 h</td><td>300 h</td></tr>
<tr><td><b>Cost per 100 h</b></td><td><b>10.0</b></td><td><b>7.5</b></td><td><b>13.3</b></td></tr>
</tbody></table>
<p>The numbers are only an illustration, but they show the pattern. A second source pays off when the part lasts as long as the original, so service life is the first thing to verify. A used part can be the most expensive option once you count how little life is left in it. Put your own prices and hours in and the ranking often changes.</p>

<h2>Where each option makes sense</h2>
<ul>
<li><b>OEM:</b> tools still under a service contract or warranty that specifies OEM parts, and parts you replace so rarely that qualification is not worth the effort.</li>
<li><b>Second source:</b> parts you buy again and again, parts with long OEM lead times, and parts for tools the OEM no longer supports well.</li>
<li><b>Used or surplus:</b> parts that do not wear and are easy to inspect, or a stop-gap to get a tool back up while a new part is being made.</li>
</ul>

<h2>Questions to ask before comparing quotes</h2>
<ol>
<li>Is the material the same type and grade as the original, and is that stated on a certificate for the lot?</li>
<li>Does the quote include a dimensional report with measured values?</li>
<li>If the original part is coated or has a specified surface finish, is that included?</li>
<li>How is the part cleaned and packed?</li>
<li>What happens if the first article does not pass your inspection?</li>
<li>Will the next order be made to the same drawing revision, by the same process?</li>
</ol>

<h2>How we quote</h2>
<p>Bilateral makes OEM-equivalent ceramic parts to an OEM part number, a drawing or a used sample. Material and grade match the original, every lot ships with a Certificate of Conformance (COC) and dimensional report, and pricing is typically 20–40% below what OEM-sourced ceramics cost. Lead time is about 30 days. See also our <a href="/en/insights/qualify-second-source-chamber-ceramics/">checklist for qualifying a second source</a>.</p>
""",
},
{
"slug": "first-article-inspection-ceramic-parts",
"date": "2026-12-24",
"title": "First-article inspection for replacement ceramic parts: what to measure and record",
"desc": "What to agree before machining, which features to measure on a first-article ceramic part, how each is usually checked, what the report should contain, and how to run the on-tool trial.",
"kicker": "Quality",
"pns": [],
"body": """
<p>A first article is the first part made to a new drawing or by a new supplier, checked in full before anyone orders more. For ceramic chamber parts it is the cheapest insurance available: ceramics cannot be reworked by adding material, and a part that is slightly wrong in ten places is hard to diagnose once it is inside a chamber.</p>

<h2>Agree these points before machining starts</h2>
<ul>
<li>Drawing number and revision, or the sample the part will be made from</li>
<li>Critical-to-function dimensions: the five to ten features that decide fit and process result</li>
<li>Datums, so both sides measure from the same place</li>
<li>Material and grade, and the certificate that will come with the part</li>
<li>Surface finish on each face, edge breaks, and which surfaces must stay as machined</li>
<li>Cleaning, packing and part marking</li>
</ul>
<p>Mark the critical features on the drawing. A sheet where every dimension is critical usually means none of them gets special attention, and it raises the price.</p>

<h2>What to measure, and how it is usually checked</h2>
<table class="grp"><thead><tr><th style="width:32%">Feature</th><th style="width:34%">Typical method</th><th style="width:auto">Why it matters</th></tr></thead><tbody>
<tr><td>Outer and inner diameters, thickness</td><td>CMM or micrometer</td><td>Fit to mating parts, gaps around the wafer</td></tr>
<tr><td>Flatness and parallelism</td><td>Optical or CMM measurement on a supported part</td><td>Sealing, heat transfer, film uniformity</td></tr>
<tr><td>Hole diameter and position</td><td>Pin gauges, vision system or CMM</td><td>Gas distribution, bolt and pin alignment</td></tr>
<tr><td>Surface roughness</td><td>Profilometer, on the faces named in the drawing</td><td>Film adhesion, particles, sealing</td></tr>
<tr><td>Edges and surfaces</td><td>Visual check under magnification with side light</td><td>Chips and fine cracks grow in service</td></tr>
<tr><td>Material</td><td>Certificate for the lot, density check if needed</td><td>Etch rate, purity, electrical behaviour</td></tr>
</tbody></table>
<p>Ask for measured values rather than a list of ticks. “Pass” tells you nothing when you want to know whether the second lot matches the first.</p>

<h2>What a useful report contains</h2>
<ul>
<li>Part number, drawing revision, lot or serial number and date</li>
<li>Each critical dimension with nominal, tolerance and measured value</li>
<li>The instrument used</li>
<li>The material certificate for the same lot</li>
<li>Any deviation, stated openly, with a decision from the customer</li>
</ul>

<h2>The on-tool trial</h2>
<ol>
<li>Fit the part cold and check gaps and seating before pumping down.</li>
<li>Compare base pressure or leak rate with the last known good value.</li>
<li>Run your normal seasoning, then check particles and film or etch uniformity against the baseline of the old part.</li>
<li>Note the running hours when the part is removed, and keep it. A worn first article is the best evidence of how the design behaves.</li>
</ol>
<p>When the first article passes, freeze the drawing revision. Later lots can be checked on a reduced set of dimensions.</p>

<h2>What we ship with every lot</h2>
<p>Parts from Bilateral ship with a Certificate of Conformance (COC) and a dimensional report. If you send us your critical dimensions with the drawing, we report exactly those. We are happy to start with a single part.</p>
""",
},
{
"slug": "reverse-engineering-ceramic-chamber-parts",
"date": "2026-12-24",
"title": "Making a ceramic chamber part from a used sample: what can and can't be measured",
"desc": "When there is no drawing, a used part can be measured and remade. What a worn ceramic part still tells you, what it doesn't, how to fill the gaps, and how to prepare and ship a sample safely.",
"kicker": "Technical note",
"pns": [],
"body": """
<p>Refurbishers and labs often have the part but not the drawing. A used ceramic part is a good starting point for a replacement, as long as everyone is clear about which features can be trusted. This note covers what we look for and what helps us most.</p>

<h2>What a used part still tells you</h2>
<ul>
<li>Overall shape, bolt pattern, pin holes and locating features</li>
<li>Thickness and diameters measured on areas that were covered or never faced the plasma</li>
<li>Surface finish on protected faces</li>
<li>The type of ceramic, from density and, where needed, composition analysis</li>
</ul>

<h2>What it doesn't</h2>
<ul>
<li><b>Worn faces.</b> A plasma-facing surface may have lost material. Its current height is the end of its life, not the design value.</li>
<li><b>Rounded or chipped edges.</b> The original edge break is usually gone.</li>
<li><b>Coated or deposited areas.</b> Film build-up makes a part look thicker, and removing it can take some ceramic with it.</li>
<li><b>Tolerances.</b> A sample shows one value inside the tolerance band, never the band itself.</li>
</ul>

<h2>How to fill the gaps</h2>
<ol>
<li><b>Send more than one part if you can,</b> ideally one with few hours on it. Comparing two parts shows which dimensions moved with wear.</li>
<li><b>Give us the mating dimensions.</b> The heater, pedestal or lid the part sits on is often easier to measure than the part, and it sets the fit.</li>
<li><b>Tell us what the part has to do.</b> The gap to the wafer, the sealing face and the insulating distance are worth more than ten extra dimensions.</li>
<li><b>Share any number you find on it.</b> A part number and tool model let us check against parts we have already mapped.</li>
</ol>
<p>We then confirm the dimensions and tolerances with you before anything is machined. Once agreed, they are the reference for every later order.</p>

<h2>Drawing, photo or sample?</h2>
<table class="grp"><thead><tr><th style="width:26%">You have</th><th style="width:auto">What we can do with it</th></tr></thead><tbody>
<tr><td>Drawing (PDF, DWG, STEP)</td><td>Quote directly, usually within 24 hours</td></tr>
<tr><td>Photos and a few dimensions</td><td>Say whether we can make it and give a first estimate</td></tr>
<tr><td>Small used part</td><td>Measure it, then confirm the dimensions with you</td></tr>
<tr><td>Large used part</td><td>Start from photos, dimensions or a drawing first; shipping a dome or large ring is slow, costly and risky</td></tr>
</tbody></table>

<h2>Before you ship a used part</h2>
<p>Parts from implant, etch or CVD chambers can carry toxic or reactive residue. Have the part cleaned and decontaminated by a qualified service first, state in writing what process it came from, and check your own site rules and the carrier's rules. Please don't send contaminated parts. Pack ceramics so they cannot touch each other or the box wall, and mark which side faced the wafer.</p>

<h2>Confidentiality</h2>
<p>Customer drawings are covered by an NDA as standard. We make OEM-compatible replacement parts and do not copy OEM logos or markings.</p>
""",
},
{
"slug": "legacy-200mm-tool-ceramic-parts",
"date": "2026-12-24",
"title": "Ceramic parts for 200 mm and older tools: what to do when supply dries up",
"desc": "A practical plan for fabs, labs and refurbishers running 150 mm and 200 mm tools whose ceramic parts are discontinued or on long lead times: rank the risk, capture drawings early, and set up a second source.",
"kicker": "Legacy tools",
"pns": ["0200-01009", "0200-18081", "0200-36630", "0200-36631", "0200-35081", "0010-24500", "0200-40126"],
"body": """
<p>Many power, MEMS, analog and research lines still run on 150 mm and 200 mm tools designed in the 1990s and early 2000s, such as the <a href="/en/insights/p5000-ceramic-parts/">Applied Materials P5000</a>. The tools can be kept running for many more years. The ceramic parts inside them are the weak point: they wear or break, original suppliers drop them one at a time, and surplus stock gets thinner every year.</p>

<h2>Step 1: find out which ceramic parts could stop you</h2>
<p>List every ceramic part on each tool, then ask three questions about each one:</p>
<ol>
<li>How many do we use in a year, and how many are on the shelf?</li>
<li>What is the lead time today, and is there more than one place to buy it?</li>
<li>If the last one breaks, does the tool stop?</li>
</ol>
<p>The parts to deal with first are those where the shelf stock covers less time than the lead time and there is only one source.</p>

<h2>Step 2: capture the design while you still have good parts</h2>
<p>It is far easier to make a drawing from a new or lightly used part than from the last worn one. Keep one good part of each critical type as a master sample, and have it measured now. A confirmed drawing on file turns an emergency into a normal order. Our note on <a href="/en/insights/reverse-engineering-ceramic-chamber-parts/">making a part from a used sample</a> explains what can be measured.</p>

<h2>Step 3: qualify a second source on one part</h2>
<p>Start with a smaller, lower-risk part such as a nozzle, lift pin, insulator or cover plate. Check documentation, fit and service life, then move to the more expensive parts. The process is described in our <a href="/en/insights/qualify-second-source-chamber-ceramics/">second-source checklist</a>.</p>

<h2>Step 4: order in sensible sets</h2>
<p>Ceramic parts are made in batches, and part of the cost is setup. Ordering a year's use of a wear part, or combining several part numbers in one order, normally gives a better price than single emergency orders. Dense ceramic parts keep well on the shelf if they are packed and stored properly.</p>

<h2>Part numbers for 150 mm and 200 mm tools we already cross-reference</h2>
{PARTS}
<p>This is only a sample of what we make. If your part is not listed, send the part number, the tool model and a drawing or photo.</p>

<h2>What to send us</h2>
<ul>
<li>Tool make and model, chamber type and wafer size</li>
<li>OEM part number if you have it</li>
<li>Drawing, photos with dimensions, or a small used part</li>
<li>Yearly usage, so we can suggest an order size</li>
</ul>
<p>We quote within 24 hours. Parts are made to order in about 30 days and ship with a COC and dimensional report.</p>
""",
},
{
"slug": "applied-materials-part-number-guide",
"date": "2026-12-24",
"title": "Reading Applied Materials part numbers: what 0200, 0021 and 0010 usually tell you",
"desc": "What the first four digits of an Applied Materials part number usually indicate, how to search a number correctly, why the revision matters, and what else you need before ordering a replacement ceramic part.",
"kicker": "Reference",
"pns": ["0200-01009", "0200-02398", "0200-00299", "0021-95245", "0020-45231", "0010-24500"],
"body": """
<p>If you maintain or refurbish Applied Materials tools, you search for parts by number. The number itself carries a small amount of information, and knowing how to read it saves time when a listing is badly described. The patterns below come from how parts are described in public listings. They are not an official Applied Materials definition, and there are exceptions.</p>

<h2>The first four digits</h2>
<table class="grp"><thead><tr><th style="width:18%">Prefix</th><th style="width:auto">What it usually is</th></tr></thead><tbody>
<tr><td>0200-</td><td>Ceramic, quartz and other insulating parts: domes, rings, nozzles, covers, lift pins, insulators</td></tr>
<tr><td>0020- and 0021-</td><td>Individually machined parts, mostly metal: shields, shutter disks, cover rings, clamps. Some quartz parts appear here too</td></tr>
<tr><td>0010-</td><td>Assemblies made of several parts, such as heaters, pedestals and polishing heads</td></tr>
</tbody></table>
<p>So a number starting with 0200- is a good hint that you are looking at a ceramic or quartz part, even when the listing only says “ring”.</p>

<h2>Examples we cross-reference</h2>
{PARTS}

<h2>What the number does not tell you</h2>
<ul>
<li><b>The revision.</b> The same number can exist in several revisions with different dimensions or coatings. If the label or the part shows a revision, include it.</li>
<li><b>Wafer size and chamber.</b> Two parts with neighbouring numbers can belong to different chambers. Check the tool model and wafer size.</li>
<li><b>Replacement numbers.</b> Parts are sometimes superseded. If a number returns nothing, look for it in older parts lists or on the part itself.</li>
</ul>

<h2>Search tips</h2>
<ul>
<li>Search with and without the hyphen, and with the number in quotation marks.</li>
<li>Add the chamber name (Ultima, DxZ, Vectra, Encore) if the number alone gives too many results.</li>
<li>Compare photos before ordering. Descriptions on surplus listings are often copied from one another.</li>
</ul>

<h2>What to send with the number</h2>
<p>For a ceramic replacement we need the part number and, wherever possible, a drawing or a used part. The number alone tells us what the part is, but not every dimension. See our <a href="/en/oem-parts/">list of cross-referenced part numbers</a>, or send us yours and we will check it.</p>
""",
},
]
