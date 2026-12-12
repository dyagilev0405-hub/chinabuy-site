import json
import re
from pathlib import Path
from PIL import Image

ROOT = Path(r"C:\Users\Пользователь\Documents\MultiTool\HomeChats\Chat-3\chinabuy-shop")
IMG = ROOT / "assets" / "img"
PRODUCTS_DIR = IMG / "products"
PRODUCTS_DIR.mkdir(parents=True, exist_ok=True)

CATS = {
    1: {"slug": "electronics", "name": "Электроника", "top": "#f2f4f9", "bottom": "#ccd4e4", "accent": "#ff5a35", "ink": "#2a2f3d"},
    2: {"slug": "clothing", "name": "Одежда", "top": "#fbf3ea", "bottom": "#e6cdb8", "accent": "#c25b35", "ink": "#463227"},
    3: {"slug": "home", "name": "Дом", "top": "#f0f6ee", "bottom": "#cfe0cb", "accent": "#4e7a55", "ink": "#2c4230"},
    4: {"slug": "beauty", "name": "Красота", "top": "#fdf1f4", "bottom": "#efccd6", "accent": "#c14b64", "ink": "#542833"},
    5: {"slug": "accessories", "name": "Аксессуары", "top": "#faf5e8", "bottom": "#e3d3b2", "accent": "#a0762f", "ink": "#48381b"},
    6: {"slug": "sport", "name": "Спорт", "top": "#edf6f9", "bottom": "#c6dfe8", "accent": "#2f7d95", "ink": "#1e4551"},
}

STOP_WORDS = {"гб", "мб", "тб", "ма·ч", "mah", "вт", "w", "шт", "м", "см", "мм", "кг", "г", "л", "мл"}

ICONS = {
    "dumbbell": (
        '<rect x="64" y="112" width="112" height="16" rx="8" fill="{ink}"/>'
        '<rect x="28" y="82" width="30" height="76" rx="11" fill="{fill}" stroke="{ink}" stroke-width="11"/>'
        '<rect x="2" y="100" width="20" height="40" rx="8" fill="{ink}"/>'
        '<rect x="182" y="82" width="30" height="76" rx="11" fill="{fill}" stroke="{ink}" stroke-width="11"/>'
        '<rect x="218" y="100" width="20" height="40" rx="8" fill="{ink}"/>'
    ),
    "headphones": (
        '<path d="M30 140v-20a90 90 0 0 1 180 0v20" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
        '<rect x="10" y="126" width="48" height="94" rx="22" fill="{fill}" stroke="{ink}" stroke-width="12"/>'
        '<rect x="182" y="126" width="48" height="94" rx="22" fill="{fill}" stroke="{ink}" stroke-width="12"/>'
    ),
    "parcel": (
        '<path d="M34 86 120 42l86 44v104l-86 44-86-44Z" fill="{fill}" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/>'
        '<path d="M34 86l86 44 86-44M120 130v104" fill="none" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/>'
        '<path d="M76 64l86 44v34l-86-44Z" fill="{accent}" opacity=".85"/>'
    ),
}


def initials(title):
    words = [w for w in re.findall(r"[A-Za-zА-Яа-яЁё0-9]+", title) if not w.isdigit() and w.lower() not in STOP_WORDS]
    if not words:
        return "CB"
    first = words[0]
    if re.fullmatch(r"[A-Za-z]{1,4}", first):
        return first.upper()
    if len(words) > 1:
        return (first[0] + words[1][0]).upper()
    return first[:2].upper()


VARIANTS = [
    {
        "angle": ("0", "0", "1", "1"),
        "blobs": (
            "<circle cx='642' cy='148' r='208' fill='#ffffff' opacity='.38'/>"
            "<circle cx='146' cy='666' r='190' fill='{accent}' opacity='.10'/>"
            "<circle cx='690' cy='620' r='70' fill='#ffffff' opacity='.32'/>"
        ),
    },
    {
        "angle": ("1", "0", "0", "1"),
        "blobs": (
            "<circle cx='150' cy='140' r='180' fill='#ffffff' opacity='.34'/>"
            "<circle cx='650' cy='650' r='220' fill='{accent}' opacity='.09'/>"
            "<circle cx='640' cy='120' r='46' fill='{accent}' opacity='.16'/>"
        ),
    },
    {
        "angle": ("0", "1", "1", "0"),
        "blobs": (
            "<circle cx='400' cy='-60' r='260' fill='#ffffff' opacity='.30'/>"
            "<circle cx='120' cy='640' r='150' fill='{accent}' opacity='.12'/>"
            "<circle cx='700' cy='420' r='120' fill='#ffffff' opacity='.26'/>"
        ),
    },
    {
        "angle": ("0.5", "0", "0.5", "1"),
        "blobs": (
            "<circle cx='80' cy='380' r='230' fill='#ffffff' opacity='.32'/>"
            "<circle cx='720' cy='160' r='150' fill='{accent}' opacity='.12'/>"
            "<circle cx='560' cy='700' r='120' fill='#ffffff' opacity='.24'/>"
        ),
    },
]


def product_cover(product):
    cat = CATS[int(product["category_id"])]
    variant = VARIANTS[(int(product["id"]) - 1) % 4]
    x1, y1, x2, y2 = variant["angle"]
    mark = initials(product["title"])
    font_size = 150 if len(mark) <= 2 else 104
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800" role="img" aria-label="{product['title']}">
<defs>
<linearGradient id="bg" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">
<stop offset="0" stop-color="{cat['top']}"/><stop offset="1" stop-color="{cat['bottom']}"/>
</linearGradient>
</defs>
<rect width="800" height="800" fill="url(#bg)"/>
{variant['blobs'].format(accent=cat['accent'])}
<circle cx="400" cy="322" r="196" fill="#ffffff" opacity=".30"/>
<circle cx="400" cy="322" r="196" fill="none" stroke="{cat['accent']}" stroke-opacity=".30" stroke-width="2" stroke-dasharray="10 12"/>
<text x="400" y="382" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="{font_size}" font-weight="700" letter-spacing="-4" fill="{cat['ink']}" opacity=".78">{mark}</text>
<text x="400" y="648" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="27" letter-spacing="9" fill="{cat['ink']}" opacity=".62">{cat['name'].upper()}</text>
<text x="400" y="694" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="13" letter-spacing="7" fill="{cat['ink']}" opacity=".38">CHINABUY</text>
</svg>
"""


def hero(kind, top, bottom, ink, label):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600" role="img" aria-label="{label}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/>
</linearGradient>
</defs>
<rect width="800" height="600" fill="url(#bg)"/>
<circle cx="640" cy="110" r="180" fill="#ffffff" opacity=".38"/>
<circle cx="120" cy="520" r="190" fill="#ffffff" opacity=".24"/>
<circle cx="690" cy="500" r="90" fill="{ink}" opacity=".08"/>
<path d="M80 90h120M80 112h72" stroke="{ink}" stroke-opacity=".22" stroke-width="3" stroke-linecap="round"/>
<circle cx="400" cy="300" r="214" fill="#ffffff" opacity=".30"/>
<circle cx="400" cy="300" r="214" fill="none" stroke="{ink}" stroke-opacity=".18" stroke-width="2" stroke-dasharray="12 14"/>
<g transform="translate(250,120) scale(1.25)">
{ICONS[kind].format(ink=ink, fill='#ffffff', accent=ink)}
</g>
<text x="72" y="540" font-family="Arial, Helvetica, sans-serif" font-size="16" letter-spacing="8" fill="{ink}" opacity=".45">CHINABUY</text>
</svg>
"""


data_js = (ROOT / "assets" / "js" / "data.js").read_text(encoding="utf-8")
data = json.loads(data_js.split("=", 1)[1].strip().rstrip(";"))

for old in PRODUCTS_DIR.glob("*.svg"):
    old.unlink()

for product in data["products"]:
    product_id = product["id"]
    (PRODUCTS_DIR / f"{product_id}.svg").write_text(product_cover(product), encoding="utf-8")
    if (PRODUCTS_DIR / f"{product_id}.webp").exists():
        product["image_url"] = f"assets/img/products/{product_id}.webp"
    else:
        product["image_url"] = f"assets/img/products/{product_id}.svg"

(ROOT / "assets" / "js" / "data.js").write_text(
    "window.CHINABUY_DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
    encoding="utf-8",
)

HEROES = {
    "hero-sport": ("dumbbell", "#ffddc7", "#ff9d72", "#8f3a19", "Товары для движения"),
    "hero-tech": ("headphones", "#e0f4ea", "#9ed9c1", "#1d5c45", "Гаджеты на каждый день"),
    "hero-delivery": ("parcel", "#ddebfa", "#a6c8ee", "#1f4a76", "Доставка из Китая"),
}
for name, args in HEROES.items():
    (IMG / f"{name}.svg").write_text(hero(*args), encoding="utf-8")

(IMG / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="16" fill="#ff5a35"/>'
    '<path d="M44 22a17 17 0 1 0 0 20" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
    "</svg>\n",
    encoding="utf-8",
)

for name, out in [("body-bg-dark", "body-bg-dark.webp"), ("body-bg-light", "body-bg-light.webp")]:
    source = IMG / f"{name}.jpg"
    if source.exists():
        im = Image.open(source).convert("RGB")
        im.resize((1600, 900), Image.LANCZOS).save(IMG / out, "WEBP", quality=72, method=6)
        source.unlink()

for p in IMG.glob("body-bg-*-1280.webp"):
    p.unlink()

print("product covers:", len(list(PRODUCTS_DIR.glob("*.svg"))))
print("heroes:", len(list(IMG.glob("hero-*.svg"))))
