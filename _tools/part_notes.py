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
UNI = [("625-02587-000", "9.6"), ("625-03307-000", "17.5")]
for i, (pn, mm) in enumerate(UNI):
    op, om = UNI[1 - i]
    add(pn,
        ["This insulator " + HOLD_EN.format(where="on UniMax reactors"),
         f"This page is the {mm} mm size. We also make {link(A, op, f'{op} ({om} mm)')}. "
         "If your piece measures differently, send the dimensions and we make it to those.", FILM_EN],
        ["这个绝缘块" + HOLD_ZH.format(where=" UniMax 机台加热器"),
         f"这一页是 {mm} mm 的。UniMax 我们还做 {link(A, op, f'{op}（{om} mm）')}。手上的件如果尺寸不一样，把尺寸发来，按您的尺寸做。", FILM_ZH])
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
        [f"This spacer sets a fixed {mm} mm gap. The {om} mm version is {link(A, op)}.",
         "Spacers in one position should all have the same length, so measure the used ones before you mix old and new. "
         "If yours measure differently, send the outside diameter, the hole and the length. We make them to your dimensions."],
        [f"这个垫圈用来保持 {mm} mm 的固定间距。{om} mm 的是 {link(A, op)}。",
         "同一个位置的垫圈长度要一致，新旧混用之前先把旧的量一下。手上的尺寸如果不一样，把外径、孔径和长度发来，按您的尺寸做。"])

# ---- 北方华创 ----
add("10130-001085",
    ["This part supports the clamp ring.",
     "Send the tool model and the wafer size with your request, so we can match the right version. "
     f"We also make the clamp ring {link('naura', '10150-001105C')}.",
     "Check that the supports in one set are still the same height. If they are not, the clamp ring does not press evenly."],
    ["这个件用来支撑压环。",
     f"询价时请一起发机台型号和晶圆尺寸，我们好对上版本。压环 {link('naura', '10150-001105C')} 我们也做。",
     "换之前看同一组的几个支撑件是不是还一样高。高度不一样，压环就压不匀。"])

NOTES = N
