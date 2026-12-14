"""英文技术文章内容（给 _tools/build_insights.py 用）。

口径要求（和外联邮件一致）：
- 交期 30–60 天；全部按单生产，不备库存；COC 随每批；通常比原厂便宜 20–40%；收到件号或图纸 24 小时内报价；图纸默认签 NDA
- 不写具体件号对应的材料（材料按件确认，保密）
- 不说 authorized / official / genuine OEM；品牌名和件号只用于识别兼容性
- 不点客户名
"""

DATE = "2026-12-14"

ARTICLES = [
{
"slug": "ultima-hdp-cvd-ceramic-parts",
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
<li><b>Covers and collars</b> line and close the chamber body. Their sealing faces and the fit to the surrounding hardware matter more than appearance.</li>
<li><b>Domes</b> form the top of the chamber, under the RF coil. They are the largest and most valuable ceramic part in an HDP chamber, and are often replaced on a planned schedule.</li>
</ul>

<h2>What to check before qualifying a replacement</h2>
<ol>
<li><b>Material and grade.</b> A replacement should match the original material and purity grade. We confirm the material for each part number at quotation, and state it on the Certificate of Conformance (COC) that ships with every lot.</li>
<li><b>Critical dimensions.</b> For nozzles: hole diameter, hole angle and positional tolerance. For covers, collars and domes: sealing-face flatness and the mating diameters. Every lot ships with a dimensional report.</li>
<li><b>Surface condition.</b> Surface finish on plasma-facing and sealing faces, and cleanliness. Parts are cleaned and packed in a Class 100 cleanroom.</li>
<li><b>A first-article trial.</b> Most teams start with one part number on one chamber before moving volume. That is the lowest-risk way to compare fit, particle performance and life against the part you use today.</li>
</ol>

<h2>Lead time, price and documentation</h2>
<p>All parts are made to order. Lead time is 30–60 days depending on complexity, and pricing is typically 20–40% below what OEM-sourced ceramics cost. Machining tolerances run ±0.02–0.1 mm depending on geometry and material, with flatness down to 1 μm and holes down to 0.1 mm diameter.</p>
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
<p>Same material and grade as the original part, confirmed at quotation and stated on the COC. Made to order, 30–60 day lead time, typically 20–40% below OEM pricing, with a quote within 24 hours of receiving a part number or drawing. If your heater uses a different cover plate or pin, send the part number plus a drawing or a used sample and we will quote it.</p>
""",
},
{
"slug": "endura-pvd-ceramic-parts",
"title": "Endura PVD ceramic parts: Vectra IMP coil supports, deposition rings, shutter disks and shields",
"desc": "OEM-equivalent replacement parts for Applied Materials Endura PVD chambers: Vectra IMP coil supports, feedthroughs and labyrinths, CleanCoat deposition rings and shields, cover rings and Encore shutter disks. Part numbers and ordering.",
"kicker": "Tool guide · PVD",
"pns": ["0200-00299", "0200-20175", "0200-20217", "0200-06870", "0021-95245", "0020-45231", "0021-64644"],
"body": """
<p>Physical vapor deposition chambers on the Applied Materials Endura platform use a kit of rings, shields and insulators around the target and the wafer. Some of these parts collect deposited metal and are swapped at every kit change; others, such as the coil-support insulators in ionized-metal-plasma (IMP) sources, isolate RF hardware and must hold their shape and insulation over many cycles.</p>

<h2>Endura PVD part numbers we make</h2>
{PARTS}

<h2>Vectra IMP coil hardware</h2>
<p>In a Vectra IMP chamber an RF coil inside the chamber ionizes the sputtered metal. The coil is held by insulating supports and fed through the chamber wall, with labyrinth parts that block a line-of-sight path for deposition. These ceramic insulators are small but critical: if they crack or become coated, the coil can short or arc. Replacements need the original dimensions, the same insulating material grade and clean, defect-free surfaces.</p>

<h2>Process kit: deposition rings, cover rings, shields and shutter disks</h2>
<ul>
<li><b>Deposition and cover rings</b> sit around the wafer edge and catch film that would otherwise reach the pedestal.</li>
<li><b>Shields</b> line the chamber and are usually the largest kit part.</li>
<li><b>Shutter disks</b> cover the pedestal during target burn-in and pasting.</li>
</ul>
<p>For kit parts the fit to the pedestal and adjacent rings, and the surface prepared for film adhesion, are what decide kit life.</p>

<h2>How we supply them</h2>
<p>We make ceramic and metal PVD parts to the OEM part number, a drawing or a used sample. Same material and grade as the original, COC with every lot, dimensional report, NDA on customer drawings as standard. Lead time is 30–60 days depending on complexity, typically 20–40% below OEM pricing.</p>
""",
},
{
"slug": "qualify-second-source-chamber-ceramics",
"title": "How to qualify a second source for semiconductor chamber ceramics: a buyer's checklist",
"desc": "A practical checklist for fab MRO, procurement and equipment refurbishers qualifying a second source for ceramic chamber parts: documentation, material, dimensions, first-article trial, confidentiality and lead time.",
"kicker": "Buyer's guide",
"pns": [],
"body": """
<p>Ceramic chamber parts (rings, domes, nozzles, liners, lift pins, insulators) are some of the highest-spend consumables on etch and deposition tools. Many teams look for a second source to cut cost, shorten lead time or reduce supply-chain risk, but switching a part that sits in the plasma needs a careful, low-risk process. This is the checklist we see experienced buyers use.</p>

<h2>1. Start from the part number and the drawing</h2>
<p>The OEM part number identifies the part; a drawing or a used sample defines it. If you hold the drawing, share it under NDA. If you do not, a used part can be measured and mapped. A capable supplier will tell you which features are critical and how they will measure them.</p>

<h2>2. Match the material and grade, not just the name</h2>
<p>"Alumina" or "silicon carbide" covers a wide range of purities and grain structures, and the grade affects plasma erosion, particles and metal contamination. Ask the supplier to confirm the material and grade for each part number in writing, and to state it on the Certificate of Conformance.</p>

<h2>3. Ask for documentation with every lot</h2>
<ul>
<li>A <b>Certificate of Conformance (COC)</b> for each shipment</li>
<li>A <b>dimensional report</b> covering the critical features (flatness, hole sizes and positions, mating diameters)</li>
<li>The supplier's <b>quality system</b> (for example ISO 9001) and how non-conforming parts are handled</li>
</ul>

<h2>4. Run a first-article trial on one part</h2>
<p>Pick one part number with a high spend or a long OEM lead time, install it on one chamber and compare it with your current part: fit, particles, process results and life. One successful part is the evidence you need before moving more volume.</p>

<h2>5. Protect your drawings</h2>
<p>An NDA on customer drawings should be standard, not a negotiation.</p>

<h2>6. Agree lead time and repeat supply</h2>
<p>Second-source parts are usually made to order. Agree the lead time for first articles and for repeat orders, and whether the supplier keeps the program (drawings, fixtures, inspection plan) ready for re-orders.</p>

<h2>How Bilateral works</h2>
<p>We follow exactly this process: quote within 24 hours of a part number or drawing, same material and grade as the original, COC and dimensional report with every lot, NDA as standard, made to order with a 30–60 day lead time, typically 20–40% below OEM pricing. Most customers start with a single part.</p>
""",
},
{
"slug": "ceramic-materials-semiconductor-equipment",
"title": "Alumina, SiC, AlN, quartz and more: ceramics used in semiconductor equipment",
"desc": "An overview of the advanced ceramics used in semiconductor process chambers: alumina, silicon carbide, aluminum nitride, silicon nitride, boron carbide, boron nitride, quartz, cordierite and zirconia, and where each is typically used.",
"kicker": "Materials",
"pns": [],
"body": """
<p>Semiconductor equipment uses ceramics wherever a part must survive plasma, high temperature or aggressive chemistry while staying dimensionally stable and electrically insulating. No single ceramic does everything; each family trades off erosion resistance, thermal behavior, strength and cost. This is a practical overview of the materials we work with and where they are typically used.</p>

<h2>Alumina (Al₂O₃)</h2>
<p>The workhorse of chamber ceramics: good plasma and corrosion resistance, electrically insulating, and machinable to tight tolerances. Typical uses include rings, nozzles, covers, insulators and domes. Purity grade matters: higher-purity alumina generally erodes more slowly and releases fewer contaminants.</p>

<h2>Silicon carbide (SiC)</h2>
<p>High thermal conductivity, high stiffness and good high-temperature strength. Used for carriers, rings and components that must stay flat and stiff at temperature, including in epitaxy and power-device processes.</p>

<h2>Aluminum nitride (AlN)</h2>
<p>Combines high thermal conductivity with electrical insulation, which makes it a common choice for heater and electrostatic chuck components where heat must move but current must not.</p>

<h2>Silicon nitride (Si₃N₄)</h2>
<p>High strength and fracture toughness with good thermal-shock resistance, used where parts see mechanical load or fast temperature changes.</p>

<h2>Boron carbide (B₄C) and boron nitride (BN)</h2>
<p>Boron carbide is extremely hard and suits wear parts and some ion-implant applications. Boron nitride is easy to machine, stable at high temperature and electrically insulating.</p>

<h2>Quartz (SiO₂), cordierite and zirconia (ZrO₂)</h2>
<p>Quartz offers low thermal expansion and high purity for diffusion, optical and some etch applications. Cordierite has near-zero thermal expansion and suits precision fixtures. Zirconia is tough and wear resistant.</p>

<h2>Material is confirmed part by part</h2>
<p>For an OEM-equivalent replacement the rule is simple: use the same material and grade as the original part. We confirm the material for each part number at quotation and state it on the Certificate of Conformance. Formulation, sintering and machining run under one ISO 9001 quality system across our Pingxiang and Ningbo plants.</p>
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
<li><b>Production and inspection.</b> Made to order in 30–60 days depending on complexity, with a full dimensional report.</li>
<li><b>Delivery.</b> Cleaned and packed in a Class 100 cleanroom, shipped with a Certificate of Conformance.</li>
</ol>

<h2>Check the cross-reference first</h2>
<p>We already cross-reference nearly 40 OEM part numbers across Applied Materials, Lam Research, NAURA and SPTS, mapped to tool and chamber where known. You can browse them in the <a href="/en/oem-parts/">part index</a> or download the <a href="/files/Bilateral_OEM_Cross_Reference_by_Model.pdf">cross-reference by tool model (PDF)</a>. Parts not on the list can still be quoted from a part number plus a drawing or sample.</p>
""",
},
]
