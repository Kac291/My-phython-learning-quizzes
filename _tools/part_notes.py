"""件号页上「这个件」一段：每个件自己的说明，免得几十页长得一样。

NOTES[件号] = {"en": [段落...], "zh": [段落...]}，段落里可以用 HTML，@/ 会换成当前语言的件号目录。
写法：起什么作用 → 换之前看哪里 → 同一组还有哪些件号 → 报价要发什么。
不写材料、价格、客户和出货数量；拿不准的用途不写。
"""


def link(brand, pn, text=None):
    return f'<a style="white-space:nowrap" href="@/{(brand + "-" + pn).lower()}/">{text or pn}</a>'


def join(items, last):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + last + items[-1]


N = {}


def add(pn, en, zh):
    N[pn] = {"en": en, "zh": zh}


# ---- 加热丝绝缘块：换之前看什么 ----
FILM_EN = ("Look at the used pieces first. Change them if you see cracks, chips or a dark film on the surface. "
           "A film can conduct and let current leak from the filament.")
FILM_ZH = "下单前先看拆下来的旧件。有裂纹、崩边，或者表面发黑，就该换了。发黑的那层可能导电，会让加热丝漏电。"
HOLD_EN = "holds the heater filament {where} and keeps it electrically separate from the parts around it."
HOLD_ZH = "用来固定{where}的加热丝，并让它和周围的零件保持绝缘。"

# Veeco 中圈
V = "veeco"
MID = ["1097649", "1097476", "1096699"]
for pn in MID:
    rest = [link(V, x) for x in MID if x != pn]
    add(pn,
        ["This insulator " + HOLD_EN.format(where="in the middle zone"),
         f"We make three part numbers for the middle zone. The other two are {rest[0]} and {rest[1]}. "
         "If you are not sure which one you have, send a photo of the used piece next to a ruler.", FILM_EN],
        ["这个绝缘块" + HOLD_ZH.format(where="加热器中圈"),
         f"中圈我们做 3 个件号，另外两个是 {rest[0]} 和 {rest[1]}。分不清手上是哪个，就把旧件和直尺放在一起拍张照片发来。", FILM_ZH])
add("1097377",
    ["This insulator sits between the middle and outer heater zones and keeps them electrically separate.",
     f"For the middle zone itself we make {link(V, MID[0])}, {link(V, MID[1])} and {link(V, MID[2])}. "
     "If you are changing a full set, send the list and we quote it together.", FILM_EN],
    ["这个绝缘块装在加热器的中圈和外圈之间，让两圈保持绝缘。",
     f"中圈用的是 {link(V, MID[0])}、{link(V, MID[1])}、{link(V, MID[2])}。整套更换时把清单发来，一起报价。", FILM_ZH])
add("1093042",
    ["This pin holds the heat shields at a set distance from each other.",
     "Check the ends for wear and the body for cracks. If one pin is shorter than the rest, the shields no longer sit level, "
     "so measure the whole set when you change one.",
     "For a quote, send the quantity and a photo of a used pin next to a ruler."],
    ["这根支撑柱让几层隔热屏之间保持固定的距离。",
     "换之前看两端有没有磨短，柱身有没有裂纹。有一根变短，隔热屏就不平了，所以换一根时最好把整组都量一遍。",
     "报价请发数量，再拍一张旧件和直尺放在一起的照片。"])

# Veeco 电极
ELEC = [("1093414", "isolator", "隔离件"), ("1095582", "insulator", "绝缘件"), ("1093090", "insulator", "绝缘件"),
        ("1093089", "screw insulator", "螺丝绝缘件"), ("1093054", "post", "电极柱"), ("1093055", "ring", "电极环"), ("1093056", "nut", "螺母")]
TRACK_EN = ("Check it for cracks, burn marks and fine dark lines on the surface. "
            "Those lines are tracks left by leakage current, and the part should be changed when they appear.")
TRACK_ZH = "换之前看有没有裂纹、烧痕，或者表面有没有细黑线。细黑线是漏电留下的痕迹，出现了就该换。"
OWN = {
    "1093414": (["This part isolates the heater electrode from the metal parts around it.", TRACK_EN],
                ["这个件把加热器电极和周围的金属零件隔开。", TRACK_ZH]),
    "1095582": (["This part insulates the electrode that feeds current to the heater.", TRACK_EN],
                ["这个件给加热器的供电电极做绝缘。", TRACK_ZH]),
    "1093090": (["This insulator is part of the electrode assembly that feeds current to the heater.", TRACK_EN],
                ["这个绝缘件是加热器供电电极组件的一部分。", TRACK_ZH]),
    "1093089": (["This part insulates the screws that hold the heater electrode.", TRACK_EN],
                ["这个件给固定加热器电极的螺丝做绝缘。", TRACK_ZH]),
    "1093054": (["This post is part of the electrode that feeds current to the heater.",
                 "Check the contact faces for arcing marks and discoloration. A rough contact face runs hotter, "
                 "so change the post and the ring together if both are marked."],
                ["这根柱子是加热器供电电极的一部分。",
                 "换之前看接触面有没有打火的痕迹和变色。接触面变粗糙，工作时会更热；电极柱和电极环都有痕迹时，最好一起换。"]),
    "1093055": (["This ring is part of the electrode that feeds current to the heater.",
                 "Check both faces for arcing marks and discoloration. A marked face makes a poor contact, and the joint runs hot."],
                ["这个环是加热器供电电极的一部分。",
                 "换之前看两个面有没有打火的痕迹和变色。面上有痕迹，接触就不好，接头会发热。"]),
    "1093056": (["This nut fastens the electrode that feeds current to the heater.",
                 "Check the thread and the contact face. A nut that no longer tightens fully makes a poor contact, and the joint runs hot."],
                ["这个螺母用来锁紧加热器的供电电极。",
                 "换之前看螺纹和接触面。螺母拧不紧，接触就不好，接头会发热。"]),
}
for pn, (en, zh) in OWN.items():
    re_ = [link(V, p, f"{p} ({n})") for p, n, _ in ELEC if p != pn]
    rz = [link(V, p, f"{p}（{n}）") for p, _, n in ELEC if p != pn]
    add(pn, en + [f"Other electrode parts we supply for Veeco MOCVD reactors: {join(re_, ' and ')}. Send the list and we quote them together."],
        zh + [f"Veeco MOCVD 的电极件我们还供这些：{'、'.join(rz)}。把清单发来，一起报价。"])
add("1099380",
    ["This filter element goes in the exhaust line of the reactor and catches process dust before it reaches the pump.",
     "For a quote, send the quantity and a photo of both ends of the element, so we can check the seal and the connection. "
     "Tell us how often you change it too."],
    ["这个滤芯装在反应室的尾气管路上，在粉尘进泵之前把它拦下来。",
     "报价请发数量，再拍一下滤芯两端，我们好核对密封和接口。多久换一次也请告诉我们。"])

# ---- 中微 AMEC ----
A = "amec"
SZ = [("625-01671-000", "12.3"), ("625-01672-000", "13.5"), ("625-01673-000", "14"), ("625-01674-000", "14.5")]
for pn, mm in SZ:
    re_ = [link(A, p, f"{p} ({m} mm)") for p, m in SZ if p != pn]
    rz = [link(A, p, f"{p}（{m} mm）") for p, m in SZ if p != pn]
    add(pn,
        ["This insulator " + HOLD_EN.format(where="in the middle zone"),
         f"We make four sizes for the middle zone, and this page is the {mm} mm one. The others are {join(re_, ' and ')}. "
         "Tell us how many of each you need and we quote them together.", FILM_EN],
        ["这个绝缘块" + HOLD_ZH.format(where="加热器中圈"),
         f"中圈我们做 4 种尺寸，这一页是 {mm} mm 的。另外三种是 {'、'.join(rz)}。告诉我们每种要多少，一起报价。", FILM_ZH])
UNI = [("625-02587-000", "9.6"), ("625-02588-000", "10.65"), ("625-03307-000", "17.5")]
for pn, mm in UNI:
    re_ = [link(A, p, f"{p} ({m} mm)") for p, m in UNI if p != pn]
    rz = [link(A, p, f"{p}（{m} mm）") for p, m in UNI if p != pn]
    near = mm != "17.5"   # 9.6 和 10.65 只差 1 mm
    add(pn,
        ["This insulator " + HOLD_EN.format(where="on UniMax reactors"),
         f"This page is the {mm} mm size. We also make {join(re_, ' and ')}. "
         + ("The 9.6 and 10.65 mm pieces are hard to tell apart by eye, so measure yours before you order. " if near else "")
         + "If your piece measures differently, send the dimensions and we make it to those.", FILM_EN],
        ["这个绝缘块" + HOLD_ZH.format(where=" UniMax 机台加热器"),
         f"这一页是 {mm} mm 的。UniMax 我们还做 {'、'.join(rz)}。"
         + ("9.6 和 10.65 mm 的用眼睛不好分，下单前先量一下。" if near else "")
         + "手上的件如果尺寸不一样，把尺寸发来，按您的尺寸做。", FILM_ZH])
add("625-02224-000",
    ["This T-shaped insulator " + HOLD_EN.format(where="in the outer-middle zone"),
     "The T shape has two shoulders that can chip when the filament is taken out, so check those first. "
     f"For the middle zone we make {join([link(A, p, f'{p} ({m} mm)') for p, m in SZ], ' and ')}.", FILM_EN],
    ["这个 T 形绝缘块" + HOLD_ZH.format(where="加热器外中圈"),
     "T 形的两个台肩在拆加热丝时容易碰崩，换之前先看这里。"
     f"中圈用的是 {'、'.join(link(A, p, f'{p}（{m} mm）') for p, m in SZ)}。", FILM_ZH])
add("625-01691-000",
    ["This block isolates the metal ring in the outer heater zone from the parts next to it.",
     "Look for cracks and chips. When you change one, measure the whole set, so all the blocks stay the same height.",
     "For a quote, send the quantity and a photo of a used block next to a ruler."],
    ["这个绝缘块把加热器外圈的金属环和旁边的零件隔开。",
     "换之前看有没有裂纹和崩边。换一个时最好把整组都量一遍，高度要一致。",
     "报价请发数量，再拍一张旧件和直尺放在一起的照片。"])
add("625-02598-000",
    ["This part isolates the outer support leg from the water-cooled plate on UniMax reactors.",
     "It sits between a hot part and a cooled one, so cracks are the first thing to look for. "
     "Check that both faces are still flat.",
     "For a quote, send the quantity and a photo of the used part next to a ruler."],
    ["这个件用在 UniMax 机台上，把外圈支撑腿和水冷板隔开。",
     "它一面热、一面冷，换之前先看有没有裂纹，再看两个面还平不平。",
     "报价请发数量，再拍一张旧件和直尺放在一起的照片。"])
add("625-00888-000",
    ["This post supports the heater filament and keeps it electrically separate from the parts around it.",
     "If you change the posts as a set, tell us how many one heater takes and we quote full sets. "
     f"We also make the filament insulators: {join([link(A, p, f'{p} ({m} mm)') for p, m in SZ], ' and ')}.", FILM_EN],
    ["这根支撑柱托住加热丝，并让它和周围的零件保持绝缘。",
     "整组更换的话，告诉我们一台加热器用几根，我们按整套报价。"
     f"加热丝绝缘块我们也做：{'、'.join(link(A, p, f'{p}（{m} mm）') for p, m in SZ)}。", FILM_ZH])
SP = [("625-00887-000", "5"), ("625-00889-000", "32")]
for i, (pn, mm) in enumerate(SP):
    op, om = SP[1 - i]
    add(pn,
        [f"This spacer sets a fixed {mm} mm gap. The {om} mm version is {link(A, op)}, and {link(A, '625-01491-000')} comes in 17 and 47 mm.",
         "Spacers in one position should all have the same length, so measure the used ones before you mix old and new. "
         "If yours measure differently, send the outside diameter, the hole and the length. We make them to your dimensions."],
        [f"这个垫圈用来保持 {mm} mm 的固定间距。{om} mm 的是 {link(A, op)}，17 mm 和 47 mm 的是 {link(A, '625-01491-000')}。",
         "同一个位置的垫圈长度要一致，新旧混用之前先把旧的量一下。手上的尺寸如果不一样，把外径、孔径和长度发来，按您的尺寸做。"])
add("625-01491-000",
    ["This spacer keeps two parts a fixed distance apart. We make this part number in two lengths, 17 mm and 47 mm. Measure your used piece and tell us which one you need.",
     "Measure the whole set when you change one. If a single spacer is longer or shorter than the rest, the parts they hold apart are no longer level.",
     f"We also make a 5 mm spacer, {link(A, '625-00887-000')}, and a 32 mm one, {link(A, '625-00889-000')}. For any other length, send the outside diameter, the hole and the length."],
    ["这个垫圈让两个零件之间保持固定的距离。这个件号我们做两种长度，17 mm 和 47 mm。下单前请量一下旧件，告诉我们要哪种。",
     "换一个时把整组都量一遍。只要有一个长短不一样，被它们隔开的两个零件就不平行了。",
     f"5 mm 的 {link(A, '625-00887-000')} 和 32 mm 的 {link(A, '625-00889-000')} 我们也做。要别的长度，把外径、孔径和长度发来就行。"])

# ---- 北方华创 ----
add("10130-001085",
    ["This part supports the clamp ring.",
     "Send the tool model and the wafer size with your request, so we can match the right version. "
     f"We also make the clamp ring {link('naura', '10150-001105C')}.",
     "Check that the supports in one set are still the same height. If they are not, the clamp ring does not press evenly."],
    ["这个件用来支撑压环。",
     f"询价时请一起发机台型号和晶圆尺寸，我们好对上版本。压环 {link('naura', '10150-001105C')} 我们也做。",
     "换之前看同一组的几个支撑件是不是还一样高。高度不一样，压环就压不匀。"])

# ---- AMAT PVD 套件：防着板、压件、环、挡片、基座 ----
a = lambda pn: link("amat", pn)

add("0020-02345",
    ["The inner shield lines the inside of a PVD chamber. It catches the metal that misses the wafer, so the film builds up on the shield and not on the chamber wall.",
     "Change it when the film starts to flake, when the rim is dented, or when the surface has gone smooth after many cleanings. Film does not grip a smooth surface well, and the flakes land on wafers.",
     f"We also make the lower shield {a('0020-02344')}, the upper shield {a('0020-23549')} and an inner shield clamp, {a('0020-08299')}. Send the list and we quote them together."],
    ["内防着板衬在 PVD 腔体里面，接住没落到晶圆上的金属，让膜长在防着板上，不长在腔壁上。",
     "膜开始起皮、边缘磕碰，或者洗的次数多了表面发滑，就该换了。表面太滑，膜挂不住，碎屑会掉到晶圆上。",
     f"下防着板 {a('0020-02344')}、上防着板 {a('0020-23549')} 和内防着板压件 {a('0020-08299')} 我们也做。把清单发来，一起报价。"])
add("0020-02344",
    ["The lower shield surrounds the pedestal in the lower part of the chamber. In most PVD chambers the cover ring rests on its inner lip while the pedestal is down.",
     "Check the inner lip first. If it is bent or thickly coated, the cover ring sits at an angle and the gap between the two is uneven. Then check that the row of holes near the rim is open, because gas has to pass through them.",
     "Public listings describe this number as a lower shield for 300 mm SIP chambers. SIP kits differ by process, so tell us which metal the chamber runs, such as Ti or Cu, and the revision on the label if you still have it."],
    ["下防着板围在腔体下部、基座周围。多数 PVD 腔体里，基座降下去的时候，盖环就搁在它的内沿上。",
     "换之前先看内沿。内沿变形或者膜太厚，盖环放不平，两者之间的间隙就不均匀。再看靠近上边缘的那一圈孔有没有被堵住，气体要从这里过。",
     "公开资料里，这个件号是 300 mm SIP 腔体的下防着板。SIP 套件按工艺分好几种，询价时请告诉我们腔体做什么金属（比如 Ti 或 Cu）。标签上的版本号还在的话，也一起发来。"])
add("0020-23549",
    ["The upper shield is the one closest to the target. It keeps metal off the upper part of the chamber.",
     "Look along the top edge for dents and arc marks. The gap between this edge and the target should be the same all the way round, and a dent makes it smaller in one place.",
     f"Order it alone, or send us the list if you are also changing the inner shield {a('0020-02345')} and the lower shield {a('0020-02344')}."],
    ["上防着板是离靶材最近的一块，用来挡住腔体上部，不让金属落上去。",
     "换之前沿着上边缘看一圈，有没有磕碰和打火的痕迹。这条边和靶材之间的间隙要一圈都一样，磕了一处，那里的间隙就变小了。",
     f"可以单独买。内防着板 {a('0020-02345')} 和下防着板 {a('0020-02344')} 也要换的话，把清单一起发来。"])
add("0020-08299",
    ["This clamp holds the inner shield in place in 300 mm SIP chambers. Some part lists call it the upper clamp.",
     "Put the old clamp on a flat surface and see if it rocks, then check the screw holes. A shield that is not held tightly moves each time the chamber heats up and cools down, and the film on it cracks loose.",
     f"For a quote, send the quantity and a photo of both faces. We also make the inner shield {a('0020-02345')}."],
    ["这个压件用来固定 300 mm SIP 腔体里的内防着板。有的清单把它叫作 Upper Clamp（上压件）。",
     "把旧件放在平面上，看它晃不晃，再看螺丝孔有没有磨大。防着板没压紧，腔体每次升温降温它都会动，上面的膜就容易裂开脱落。",
     f"报价请发数量，再拍一下正反两面。内防着板 {a('0020-02345')} 我们也做。"])
add("0020-02348",
    ["This clamp is a one-piece ring for the lower part of a PVD chamber, where it holds parts of the shield kit in place.",
     "Check that the ring is still round and flat, and look at the mounting ears on the outside. If one ear is bent, the others carry the load.",
     f"Kits differ from chamber to chamber, so send the tool model with your request, and a photo of the ring in place if you can take one. For the upper part we make clamp {a('0020-08299')}."],
    ["这个压件是一整圈的环，用在 PVD 腔体下部，固定防着板这组零件。",
     "换之前看环还圆不圆、平不平，再看外圈的几个安装耳有没有弯。有一个弯了，力就都压到其他几个上。",
     f"不同腔体的套件不一样，询价时请发机台型号，方便的话再拍一张装在腔体里的照片。上部的压件 {a('0020-08299')} 我们也做。"])
add("0020-02343",
    ["The adapter is the ring-shaped section between the chamber body and the target. This clamp is fixed to the lower adapter.",
     "It comes as curved segments that make up a ring. Tell us whether you need the full ring or only some of the segments.",
     f"Check the screw holes and the clamping face on each segment. One that has bent no longer presses evenly. For the upper adapter we make {a('0021-19688')}."],
    ["适配器是腔体和靶材之间那一段环形的结构，这个压件装在下适配器上。",
     "它由几段弧形件拼成一圈。询价时请说明要整圈，还是只要其中几段。",
     f"换之前逐段看螺丝孔和压紧面，弯了的那一段压不匀。上适配器用的是 {a('0021-19688')}。"])
add("0021-19688",
    ["This clamp is fixed to the upper adapter, the ring-shaped section just below the target. It is made up of curved segments.",
     "Clean off the film before you judge a used one. Film on the clamping face keeps a segment from lying flat even when the part itself is fine.",
     f"Count the segments that are missing or damaged and tell us how many you need. The clamp for the lower adapter is {a('0020-02343')}."],
    ["这个压件装在上适配器上，也就是紧挨着靶材下面的那一段环形结构。它由几段弧形件拼成一圈。",
     "旧件要先把膜清掉再判断。压紧面上有膜，就算零件没坏也放不平。",
     f"下单前先数一下缺几段、坏几段，告诉我们数量。下适配器用的是 {a('0020-02343')}。"])
add("0200-02916",
    ["The deposition ring sits around the wafer on the pedestal and keeps metal off the pedestal edge.",
     "Check the inner edge for chips, and see how thick the film is next to the wafer. Once the film is high enough to touch the wafer, the wafer can stick to it or pick up particles.",
     f"Deposition rings differ by chuck, so tell us the wafer size and whether the pedestal is an electrostatic chuck or a heater. We also make the cover ring {a('0200-01326')} and deposition ring {a('0200-06870')}."],
    ["沉积环套在基座上、晶圆的外圈，不让金属落到基座边缘。",
     "换之前看内沿有没有崩边，再看靠近晶圆的地方膜有多厚。膜高到碰着晶圆，晶圆就会粘住，或者沾上颗粒。",
     f"沉积环跟着基座走，询价时请告诉我们晶圆尺寸，以及基座是静电卡盘还是加热器。盖环 {a('0200-01326')} 和另一款沉积环 {a('0200-06870')} 我们也做。"])
add("0200-01326",
    ["The cover ring closes the gap between the deposition ring and the lower shield, so that metal does not get underneath the pedestal.",
     "Lay the old ring on a flat surface. If it rocks, the gap is wider on one side and film builds up below. Check the inner edge for chips as well.",
     f"We make two cover rings for PVD, this one and {a('0021-95245')}. If you are not sure which one you have, send a photo of both faces with a ruler next to the ring."],
    ["盖环盖住沉积环和下防着板之间的缝隙，不让金属跑到基座下面去。",
     "把旧环放在平面上，如果会晃，说明一边的缝隙变大了，膜会长到下面。内沿有没有崩边也看一下。",
     f"PVD 用的盖环我们做两款，这一款和 {a('0021-95245')}。分不清手上是哪款，就把环和直尺放在一起，正反两面各拍一张发来。"])
add("0021-25014",
    ["The shutter disk covers the pedestal while the target is being cleaned and there is no wafer in the chamber. It takes the metal that would otherwise land on the pedestal.",
     "Public listings describe this number as a center-pin disk for RPG chambers on Endura tools. The pin locates the disk, so check it for wear along with the film on the face.",
     f"Other shutter disks we make: {a('0020-47196')} (300 mm), {a('0020-22586')} and {a('0020-45231')} (Encore). We also make a shutter arm, {a('0040-70836')}."],
    ["清洗靶材的时候腔体里没有晶圆，挡片就盖在基座上，替它挡住金属。",
     "公开资料里，这个件号是 Endura 机台 RPG 腔体用的中心销挡片。挡片靠中心销定位，所以除了看表面的膜，也要看销子有没有磨损。",
     f"其他挡片我们还做 {a('0020-47196')}（300 mm）、{a('0020-22586')} 和 {a('0020-45231')}（Encore）。挡片臂 {a('0040-70836')} 也做。"])
add("0020-47196",
    ["This is a shutter disk for 300 mm PVD chambers. It protects the pedestal whenever the target runs without a wafer.",
     "A thick film pulls on the disk and can bend it. Put the used disk on a flat surface. If it rocks, it will not sit level on the pedestal either, and it is time to change it.",
     f"If you are not sure whether you need this one or {a('0021-25014')}, send the diameter and a photo of each face that shows the center."],
    ["这是 300 mm PVD 腔体用的挡片。只要靶材在工作、腔体里又没有晶圆，就靠它保护基座。",
     "膜厚了会把挡片拉弯。把旧件放在平面上，如果会晃，放到基座上也不会平，就该换了。",
     f"分不清要这款还是 {a('0021-25014')}，就把直径发来，再把正反两面各拍一张，中心位置要拍到。"])
add("0020-22586",
    ["This shutter disk is used in PVD chambers. It is parked to one side while wafers run and moves over the pedestal when the target is cleaned.",
     "Look at the underside as well as the top. Scratches there show where the arm and the pedestal touch the disk. If they are all off to one side, check the arm too.",
     f"Send the tool model and the wafer size with your request, so that we can match the right version. We also make a shutter arm, {a('0040-70836')}."],
    ["这款挡片用在 PVD 腔体里。跑晶圆时它停在旁边，清洗靶材时移到基座上方。",
     "正面要看，背面也要看。背面的划痕就是挡片臂和基座碰到它的地方，如果都偏在一边，挡片臂也要查一下。",
     f"询价时请一起发机台型号和晶圆尺寸，我们好对上版本。挡片臂 {a('0040-70836')} 我们也做。"])
add("0040-70836",
    ["The shutter arm swings the shutter disk over the pedestal and back to its parking position.",
     "If the disk lands off center, check the arm before you replace the disk. Look for play at the pivot end, and lay the arm on a flat surface to see if it is still straight.",
     f"For a quote, send a photo of the pivot end and one of the end that carries the disk. The shutter disks we make are {a('0021-25014')}, {a('0020-47196')}, {a('0020-22586')} and {a('0020-45231')}."],
    ["挡片臂带着挡片转到基座上方，用完再转回停放的位置。",
     "挡片总是放偏，先别急着换挡片，先查臂。看转轴那一端有没有松动，再把臂放在平面上，看它还直不直。",
     f"报价请拍两张照片，一张拍转轴端，一张拍托挡片的那一端。挡片我们做 {a('0021-25014')}、{a('0020-47196')}、{a('0020-22586')} 和 {a('0020-45231')}。"])
add("0042-13115",
    ["This kit goes with the wafer heater in 300 mm PVD chambers. It is made up of several different pieces.",
     "You may not need all of them. Lay the pieces out, take one photo and mark the ones you want. We quote the full kit or single pieces.",
     "If you still have the parts list that came with the kit, send it too. It shows the revision, and the pieces can change from one revision to the next."],
    ["这套件配 300 mm PVD 腔体的晶圆加热器，由好几种零件组成。",
     "不一定每件都要换。把零件摊开拍一张照片，标出要哪几件，我们可以报整套，也可以单件报。",
     "原来随套件来的零件清单还在的话，也请发来。清单上有版本号，版本不同，里面的零件可能也不一样。"])
add("0020-28937",
    ["This cover sits on top of the pedestal in 200 mm PVD chambers that run the Advanced 101 process kit. It takes the metal that lands around the wafer, so the pedestal underneath stays clean.",
     "Check the stepped edge for thick film, and see that the cover still lies flat on the pedestal.",
     "Some lists simply call this number a pedestal. If you need the pedestal itself and not its cover, tell us and send a photo."],
    ["基座盖装在 200 mm PVD 腔体的基座上面，配 Advanced 101 工艺套件。晶圆周围的金属落在盖子上，下面的基座就不会脏。",
     "换之前看边缘台阶上的膜厚不厚，再看盖子放在基座上还平不平。",
     "有的清单把这个件号直接写成 Pedestal（基座）。如果您要的是基座本体，不是这个盖子，请说明一下，再拍张照片。"])
add("0020-29202",
    ["The clamp ring presses the edge of the wafer onto the pedestal. Chambers without an electrostatic chuck use one.",
     "Look closely at the edge that touches the wafer. When film bridges the two, the wafer can stick to the ring and lift with it.",
     "Public listings describe this number as a 6-inch ring for Durasource TTN. Clamp rings follow the shape of the wafer, so tell us whether yours have a SEMI flat, a JEIDA flat or a notch."],
    ["压环把晶圆边缘压在基座上，没有静电卡盘的腔体要用它。",
     "重点看和晶圆接触的那条边。膜把两者连在一起时，晶圆会粘在压环上，跟着一起被带起来。",
     "公开资料里，这个件号是 Durasource TTN 用的 6 寸压环。压环的形状跟着晶圆走，询价时请告诉我们晶圆是 SEMI 平边、JEIDA 平边，还是缺口（notch）。"])

# ---- 北方华创 ICP380 托盘 ----
add("10000-906832A",
    ["This tray carries several 4-inch wafers through the ICP380 etcher in one batch.",
     "The number stands for an assembly, not a single plate. Tell us whether you need the whole assembly or only one piece of it, and mark the piece on a photo.",
     f"On the old tray, check the pocket edges for wear and the sealing faces for scratches. For loading the wafers we also make fixture {link('naura', '10110-652590A')}."],
    ["这个托盘一次装多片 4 寸晶圆，整盘送进 ICP380 刻蚀机。",
     "这个件号是一套组件，不是单独一块板。请说明要整套，还是只要其中一件，在照片上标出来就行。",
     f"旧托盘重点看片槽边缘有没有磨损，密封面有没有划伤。往托盘里摆片用的工装 {link('naura', '10110-652590A')} 我们也做。"])
add("10110-652590A",
    ["This fixture is used to place wafers in the tray before the tray goes into the ICP380 etcher. It keeps each wafer in the middle of its pocket.",
     "If wafers no longer drop in cleanly, check the guide edges for wear first. A wafer that sits off center can chip, or etch unevenly near the edge.",
     f"Send the wafer size and the part number of the tray it has to fit. The 4-inch tray assembly we make is {link('naura', '10000-906832A')}."],
    ["这个工装用来往托盘里摆片，摆好再把托盘送进 ICP380 刻蚀机。有了它，每片晶圆都能落在片槽中间。",
     "晶圆放得不顺了，先看工装的导向边有没有磨损。晶圆摆偏了容易崩边，靠边的地方也刻不匀。",
     f"询价请发晶圆尺寸，以及要配的托盘件号。4 寸托盘组件我们做的是 {link('naura', '10000-906832A')}。"])

add("10140-001007A",
    ["This cover plate belongs to the 9-wafer tray kit for the G380C etcher. It lies on the tray and leaves only the wafers exposed, so the plasma etches the wafers and not the tray.",
     "The edges of the openings wear first. When an opening has etched wider, more of the tray is exposed and the wafer edge is covered unevenly. Measure the openings as well as the thickness before you decide to keep a used one.",
     f"For a quote, send the quantity, the thickness and the diameter of the openings. We also make the wafer tray assembly {link('naura', '10000-906832A')} and the 9-wafer carrier {link('naura', '10150-001103A')}."],
    ["这块盖板是 G380C 刻蚀机 9 片托盘套件里的一件。它盖在托盘上，只露出晶圆，让等离子体刻晶圆，不刻托盘。",
     "开孔的边缘最先磨损。孔刻大了，托盘露出来的地方变多，晶圆边缘也盖不匀。旧件能不能接着用，除了量厚度，还要量孔径。",
     f"报价请发数量、厚度和孔径。晶圆托盘组件 {link('naura', '10000-906832A')} 和 9 片载盘 {link('naura', '10150-001103A')} 我们也做。"])

# ---- Lam ----
add("716-037794-838",
    ["Public parts lists describe another version of this number, 716-037794-003, as an insulator ring for Flex 45 etch chambers. An insulator ring keeps the RF-powered parts of the chamber electrically separate from the grounded metal around them.",
     "Check the inside edge and both faces for chips, cracks and fine dark lines. Arcing leaves those lines, and it tends to come back in the same place, so change the ring when you see them.",
     f"This number comes in several versions, and only the last three digits differ. Send the full number from the label with the outside diameter, the inside diameter and the thickness, so that we make the right one. We also make the 300 mm inner electrode {link('lam', '716-162898-005')} for Lam etch tools."],
    ["公开的备件清单里，这个件号的另一个版本 716-037794-003 写的是 Flex 45 刻蚀腔体用的绝缘环。绝缘环的作用，是把腔体里通射频的零件和旁边接地的金属隔开。",
     "换之前看内沿和两个面，有没有崩边、裂纹和细黑线。细黑线是打火留下的，打过火的地方还容易再打，看到了就该换。",
     f"这个件号有好几个版本，只有最后三位不一样。询价时请把标签上的号码写全，再发外径、内径和厚度，免得做错版本。Lam 刻蚀机的 300 mm 内电极 {link('lam', '716-162898-005')} 我们也做。"])

# ---- AMAT HDP-CVD：喷嘴、盖、套环、穹顶（2027-01-02；套环和盖的位置见专利 US6189483，写法来自公开清单）----
add("0200-01009",
    ["This nozzle feeds process gas into the top of the chamber. It has four holes set at 60 degrees, and public listings describe it as the baffle nozzle for 200 mm Ultima chambers.",
     "The holes matter most. Every chamber clean wears them a little, and once one hole is wider than the others the gas no longer spreads evenly over the wafer. Measure all four with pin gauges, and look for chips where they open.",
     f"For a quote, send the quantity and a photo of the end with the holes. The chamber also has side nozzles, and we make {a('0200-18093')}. You can change both at the same service."],
    ["这个喷嘴从腔体顶部送工艺气体。它有 4 个孔，角度 60°，公开清单里写的是 200 mm Ultima 腔体用的挡板喷嘴（baffle nozzle）。",
     "最要紧的是孔。腔体每清洗一次，孔就磨损一点。有一个孔比别的大了，气体在晶圆上就分布不匀。换之前用针规把 4 个孔都量一遍，再看孔口有没有崩边。",
     f"报价请发数量，再拍一张带孔那一端的照片。腔体侧面还有一圈喷嘴，{a('0200-18093')} 我们也做，可以在同一次保养里一起换。"])
add("0200-18093",
    ["Side nozzles sit around the chamber wall and feed gas in from the edge of the wafer. Public listings describe this number as an all-ceramic nozzle, with the length marked 2.55L.",
     "Change them as a set where you can. If one nozzle is shorter or its hole is wider, that side of the wafer gets a different gas flow. Check the tip for wear, the hole for deposits and the mounting end for cracks.",
     f"Side nozzles with other part numbers can look the same, so measure the overall length of a used one and send it with the quantity. The top nozzle we make is {a('0200-01009')}."],
    ["侧喷嘴装在腔壁一圈，从晶圆边缘的方向送气。公开清单里，这个件号写的是全陶瓷喷嘴，长度标的是 2.55L。",
     "最好整组一起换。有一个喷嘴变短了，或者孔变大了，晶圆那一边的气流就和别处不一样。换之前看尖端有没有磨损、孔里有没有沉积物、安装端有没有裂纹。",
     f"别的件号的侧喷嘴看起来可能差不多。询价时请量一下旧件的总长，和数量一起发来。顶部的喷嘴我们做 {a('0200-01009')}。"])
add("0200-18081",
    ["This ring-shaped cover goes around the electrostatic chuck, outside the collar. It shields the parts under the chuck from the plasma. Public listings call it the low-profile cover for 200 mm Ultima chambers.",
     "Oxide builds up on the top face. When the layer gets thick it flakes, and the flakes land on wafers. Check the inner edge for chips too, because that is where the cover meets the collar.",
     f"Ask for the low-profile version by its full number, since a cover of a different height changes the step next to the wafer. If you are changing the collar as well, we make {a('0200-18109')}."],
    ["这是一个环形的盖，套在静电卡盘外面、套环的外圈，替卡盘下面的零件挡住等离子体。公开清单里写的是 200 mm Ultima 腔体用的低位盖（low profile）。",
     "氧化物会长在上表面。长厚了会起皮，碎屑掉到晶圆上。内沿是和套环相接的地方，有没有崩边也要看。",
     f"盖的高度不同，晶圆旁边的台阶就不一样，所以询价时请写全件号，说明要低位的。套环也要换的话，{a('0200-18109')} 我们也做。"])
add("0200-18109",
    ["The collar is the ring right next to the wafer. It sits on the flange of the electrostatic chuck and keeps the plasma off the metal there. Public listings show it on 200 mm Ultima and 5200 HDP-CVD chambers.",
     "Clean the underside before you judge a used one. The collar sits very close to the chuck, and a small deposit below is enough to tilt it. Then check the inner edge for chips and the top face for flaking oxide.",
     f"The inner edge follows the shape of the wafer, so tell us whether your 200 mm wafers have a notch or a flat. The cover that goes around this collar is {a('0200-18081')}."],
    ["套环是紧挨着晶圆的那一圈。它搁在静电卡盘的法兰上，不让等离子体碰到那里的金属。公开清单里，它用在 200 mm 的 Ultima 和 5200 HDP-CVD 腔体上。",
     "旧件先把背面清干净再判断。套环离卡盘很近，下面有一点沉积物就会放歪。然后看内沿有没有崩边，上表面的氧化物有没有起皮。",
     f"内沿的形状跟着晶圆走，询价时请告诉我们 200 mm 晶圆是缺口（notch）还是平边（flat）。套在它外面的盖是 {a('0200-18081')}。"])
add("0200-01006",
    ["The dome closes the top of the chamber. The RF coil sits outside it and the plasma burns inside, so the wall has to let the RF energy through and hold vacuum at the same time.",
     "Check the sealing face first. A scratch across it can leak, even when the rest of the dome looks fine. Then look at the inside for rough or eroded areas, and shine a light through the wall to find cracks.",
     "HDP-CVD tools use more than one dome, and this number is the one with a 14-inch inside diameter. Measure yours before you order. A dome is heavy and breaks easily, so send photos and dimensions first. We will tell you if we need the old one."],
    ["穹顶封住腔体的顶部。射频线圈在外面，等离子体在里面，所以这层壁既要让射频能量通过，又要保住真空。",
     "先看密封面。只要有一道横穿的划痕就可能漏气，哪怕别的地方都好好的。再看内壁有没有变粗糙、被腐蚀的地方，用灯从一侧照过去找裂纹。",
     "HDP-CVD 机台用的穹顶不止一种，这个件号是内径 14 英寸的，下单前请量一下。穹顶又重又容易碎，先发照片和尺寸就行，需要旧件时我们再告诉您。"])

# ---- AMAT DxZ / TxZ：加热器盖板、顶针 ----
add("0200-36630",
    ["This plate lies on top of the heater in a 200 mm DxZ chamber, and the wafer sits on it. All the heat that reaches the wafer goes through this plate.",
     "If film thickness has drifted across the wafer, check the plate along with the heater. Lay it on a flat surface to see if it has warped, measure the thickness at several points, and look at the lift pin holes for chips.",
     f"We make two cover plates for this heater. The other one, {a('0200-36631')}, has small raised dimples on the top face. Look at yours from the side under a lamp before you order, because the two are easy to mix up."],
    ["这块板盖在 200 mm DxZ 腔体的加热器上，晶圆就放在它上面，传到晶圆的热都要经过它。",
     "膜厚在晶圆上开始不均匀时，除了查加热器，也要查这块板。把它放在平面上看有没有翘，多量几个点的厚度，再看顶针孔有没有崩边。",
     f"这种加热器的盖板我们做两款，另一款 {a('0200-36631')} 上表面有一颗颗小凸点。两款容易弄混，下单前在灯下从侧面看一眼。"])
add("0200-36631",
    ["This is the dimpled cover plate for the 200 mm DxZ heater. Some listings call it the patterned plate. The wafer rests on the dimples and not on the whole face, so it touches the plate in far fewer places.",
     "The dimples wear down with use. When some are lower than others, the wafer no longer sits level and heats unevenly. Measure the height of a few dimples near the center and a few near the edge, and compare.",
     f"For a quote, send the quantity and a close-up photo of the dimples. If your plate is the one without them, you need {a('0200-36630')}."],
    ["这是 200 mm DxZ 加热器用的带凸点盖板，有的清单写作 patterned（带图案）。晶圆搁在凸点上，不贴着整个面，接触的地方少很多。",
     "凸点用久了会磨低。高低不一，晶圆就放不平，受热也不均匀。在中间和边缘各挑几颗量一下高度，比一比就知道了。",
     f"报价请发数量，再拍一张凸点的近照。手上那块如果没有凸点，要的就是 {a('0200-36630')}。"])
add("0200-02398",
    ["This pin lifts the wafer off the heater so that the robot can pick it up. Public listings describe it as the 300 mm pin for the TxZ chamber with the stainless steel (SST) heater.",
     "Change the pins as a set. If one is shorter, the wafer tilts when it is lifted and can slide. Roll each pin on a flat surface to see if it is straight, and check the head for chips, because a sharp edge scratches the back of the wafer.",
     "If a pin sticks in the heater, clean the hole before you fit a new one, or the new pin will stick too. TxZ chambers take different pins for different heaters, so tell us which heater you have and how many pins one set needs."],
    ["这根顶针把晶圆从加热器上顶起来，好让机械手取走。公开清单里，它是 300 mm TxZ 腔体、配不锈钢（SST）加热器的那一款。",
     "顶针要整组换。有一根短了，晶圆顶起来是斜的，可能会滑。把每根放在平面上滚一滚，看直不直，再看头部有没有崩口，锋利的边会划伤晶圆背面。",
     "顶针卡在加热器里的话，先把孔清干净再装新的，不然新的也会卡。TxZ 腔体的加热器不同，顶针也不同，询价时请告诉我们是哪种加热器、一组要几根。"])

# ---- AMAT EPI 预热环、机械手叶片 ----
add("0200-35081",
    ["The pre-heat ring sits around the susceptor in a 200 mm Centura EPI chamber. The lamps heat it, and it warms the process gas just before the gas reaches the wafer.",
     "Look at the gap between the ring and the susceptor. It should be the same all the way round. If the ring has warped or moved, gas slips through the wider side, and film can grow on the back of the wafer.",
     "Check the surface for pinholes, worn patches and chips as well. For a quote, send the quantity, the inside and outside diameters, and a photo of both faces. If your ring is in two pieces or has a cut in it, show that in the photo."],
    ["预热环围在 200 mm Centura EPI 腔体的基座（susceptor）外面。灯管把它加热，工艺气体流过它，到晶圆之前就先热起来。",
     "重点看环和基座之间的间隙，一圈都要一样。环翘了或者移位了，气体会从宽的那边漏下去，晶圆背面可能长膜。",
     "表面有没有针孔、磨损和崩边也要看。报价请发数量、内径和外径，正反两面各拍一张。环如果是两片拼的，或者上面有开口，请拍清楚。"])
add("0200-40126",
    ["This blade carries the wafer on the VHP+ transfer robot. Public listings describe it as the thin blade for 6-inch and 8-inch wafers, without a pocket.",
     "Without a pocket, no edge holds the wafer in place. It rests on a flat face, so that face has to be clean and even. If wafers start to shift, look for worn or polished spots where they sit, then check that the blade is still straight. A thin blade that sags can touch the wafer below it in the cassette.",
     "Check the mounting holes for cracks before you tighten the screws on a used blade. For a quote, send the quantity and a photo of the mounting end, and tell us if you need the version with a pocket instead."],
    ["这个叶片装在 VHP+ 传输机械手上，用来托晶圆。公开清单里写的是 6 寸和 8 寸通用的薄型叶片，没有凹槽（w/o pocket）。",
     "没有凹槽，就没有边挡住晶圆，晶圆只是平放在上面，所以这个面要干净、平整。晶圆开始跑偏时，先看放晶圆的地方有没有磨亮、磨损，再看叶片还直不直。薄叶片下垂了，在片盒里会碰到下面那片晶圆。",
     "旧叶片拧螺丝之前，先看安装孔有没有裂纹。报价请发数量，再拍一张安装端的照片。如果要的是带凹槽的，请说明。"])

NOTES = N
