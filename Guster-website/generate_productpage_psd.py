import os
import packbits
import pytoshop.codecs
pytoshop.codecs.packbits = packbits

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import pytoshop
from pytoshop import enums
from pytoshop.user import nested_layers
from psd_tools import PSDImage

def create_layer_from_pil(name, pil_img, top=0, left=0):
    pil_img = pil_img.convert('RGBA')
    arr = np.array(pil_img)
    h, w = arr.shape[:2]
    layer = nested_layers.Image(
        name=name,
        visible=True,
        opacity=255,
        top=top,
        left=left,
        bottom=top + h,
        right=left + w,
        color_mode=enums.ColorMode.rgb
    )
    layer.set_channel(enums.ColorChannel.red, arr[:, :, 0])
    layer.set_channel(enums.ColorChannel.green, arr[:, :, 1])
    layer.set_channel(enums.ColorChannel.blue, arr[:, :, 2])
    layer.set_channel(enums.ColorChannel.transparency, arr[:, :, 3])
    return layer

# Typography
FONT_BOLD = 'C:/Windows/Fonts/segoeuib.ttf'
FONT_REG = 'C:/Windows/Fonts/segoeui.ttf'
FONT_SEMI = 'C:/Windows/Fonts/segoeuisl.ttf'

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

f_h1 = get_font(FONT_BOLD, 36)
f_h2 = get_font(FONT_BOLD, 26)
f_h3 = get_font(FONT_BOLD, 20)
f_h4 = get_font(FONT_BOLD, 16)
f_body_bold = get_font(FONT_BOLD, 15)
f_body_semi = get_font(FONT_SEMI, 16)
f_body = get_font(FONT_REG, 15)
f_small = get_font(FONT_REG, 13)
f_small_bold = get_font(FONT_BOLD, 12)
f_logo = get_font(FONT_BOLD, 30)

# Colors
ORANGE = (243, 112, 33, 255)       # Gutster Orange #F37021
DARK_BG = (18, 18, 18, 255)        # #121212
DARK_CARD = (32, 32, 32, 255)      # #202020
DARK_BORDER = (55, 55, 55, 255)
LIGHT_BG = (248, 249, 250, 255)    # #F8F9FA
WHITE = (255, 255, 255, 255)
TEXT_DARK = (24, 24, 27, 255)      # #18181B
TEXT_MUTED = (107, 114, 128, 255)  # #6B7280
TEXT_LIGHT = (229, 231, 235, 255)  # #E5E7EB
BORDER_LIGHT = (229, 231, 235, 255)

CANVAS_W = 1440
CANVAS_H = 3050

def draw_rounded_button(img, xy, radius, fill, text, text_font, text_color=(255,255,255,255), outline=None, outline_w=1):
    d = ImageDraw.Draw(img)
    outline_w = int(outline_w)
    d.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=outline_w)
    bbox = text_font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (xy[0] + xy[2] - tw) // 2
    ty = (xy[1] + xy[3] - th) // 2 - 2
    d.text((tx, ty), text, font=text_font, fill=text_color)

def draw_icon_circle(img, cx, cy, r, fill, icon_type='check'):
    d = ImageDraw.Draw(img)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=fill)
    if icon_type == 'check':
        pts = [(cx - r*0.4, cy), (cx - r*0.1, cy + r*0.35), (cx + r*0.45, cy - r*0.35)]
        d.line(pts, fill=(255,255,255,255), width=max(2, int(r*0.2)))
    elif icon_type == 'play':
        pts = [(cx - r*0.25, cy - r*0.4), (cx - r*0.25, cy + r*0.4), (cx + r*0.45, cy)]
        d.polygon(pts, fill=(255,255,255,255))
    elif icon_type == 'shield':
        d.polygon([(cx, cy-r*0.55), (cx+r*0.45, cy-r*0.3), (cx+r*0.4, cy+r*0.2), (cx, cy+r*0.55), (cx-r*0.4, cy+r*0.2), (cx-r*0.45, cy-r*0.3)], outline=(255,255,255,255), fill=None, width=2)
    elif icon_type == 'lightning':
        pts = [(cx+r*0.1, cy-r*0.5), (cx-r*0.3, cy), (cx+r*0.1, cy), (cx-r*0.1, cy+r*0.5), (cx+r*0.35, cy-r*0.1), (cx-r*0.05, cy-r*0.1)]
        d.polygon(pts, fill=(255,255,255,255))
    elif icon_type == 'thumb':
        d.ellipse([cx-r*0.4, cy-r*0.4, cx+r*0.4, cy+r*0.4], outline=(255,255,255,255), width=2)

print("Starting Product Detail Page generation...")

all_groups = []
composite_img = Image.new('RGBA', (CANVAS_W, CANVAS_H), WHITE)

# ==========================================
# 01 HEADER & NAVIGATION (y: 0 to 90)
# ==========================================
h_bg = Image.new('RGBA', (CANVAS_W, 90), WHITE)
d = ImageDraw.Draw(h_bg)
d.line([(0, 89), (CANVAS_W, 89)], fill=BORDER_LIGHT, width=1)
# Logo
d.text((120, 26), "GUTSTER", font=f_logo, fill=(17, 17, 17, 255))
d.text((276, 26), "®", font=get_font(FONT_BOLD, 14), fill=ORANGE)
# Nav Menu Items
nav_items = [("Products ▾", 360), ("Shop by Category ▾", 480), ("Why Gutster ▾", 660), ("Resources ▾", 795), ("About ▾", 920)]
for label, xpos in nav_items:
    d.text((xpos, 35), label, font=f_body_semi, fill=(55, 65, 81, 255))
# CTA Button
draw_rounded_button(h_bg, (1140, 22, 1320, 68), radius=6, fill=ORANGE, text="Find a Retailer ›", text_font=f_body_bold)

layer_header = create_layer_from_pil("Header_Nav_Bar", h_bg, top=0, left=0)
grp_header = nested_layers.Group(name="01_Header & Navigation", layers=[layer_header])
all_groups.append(grp_header)
composite_img.paste(h_bg, (0, 0), h_bg)

# ==========================================
# 02 PRODUCT OVERVIEW & ABOVE FOLD CTA (y: 90 to 760)
# ==========================================
prod_bg = Image.new('RGBA', (CANVAS_W, 670), WHITE)
d = ImageDraw.Draw(prod_bg)

# Left Column: Image Gallery (x: 120 to 680, width: 560)
# Main Product Image Container
main_img_box = (120, 30, 680, 480)
d.rounded_rectangle(main_img_box, radius=8, fill=WHITE, outline=BORDER_LIGHT, width=1)

# Main cutout image (use prod60_0.png)
prod60_path = 'd:/Guster website/assets/prod60_0.png'
if os.path.exists(prod60_path):
    p60_raw = Image.open(prod60_path).convert('RGBA')
    # Resize and paste
    p60_raw.thumbnail((520, 420), Image.Resampling.LANCZOS)
    px = 120 + (560 - p60_raw.width) // 2
    py = 30 + (450 - p60_raw.height) // 2
    prod_bg.paste(p60_raw, (px, py), p60_raw)

# 3 Thumbnails below (y: 510 to 620, width: 170 each, gap: 25)
thumbs = ["pp_thumb1.png", "pp_thumb2.png", "pp_thumb3.png"]
tw = 170
th = 110
for tidx, tname in enumerate(thumbs):
    tx = 120 + tidx * (tw + 25)
    ty = 510
    d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=6, fill=WHITE, outline=BORDER_LIGHT, width=1)
    tpath = f'd:/Guster website/assets/{tname}'
    if os.path.exists(tpath):
        t_raw = Image.open(tpath).convert('RGBA')
        t_resized = t_raw.resize((tw - 8, th - 8), Image.Resampling.LANCZOS)
        prod_bg.paste(t_resized, (tx + 4, ty + 4), t_resized)

# Right Column: Product Info & CTA (x: 720 to 1320, width: 600)
# Category Pill Tag
cat_text = "FLOORING DEMOLITION"
d.rounded_rectangle([720, 35, 720 + len(cat_text)*8 + 20, 62], radius=4, fill=ORANGE)
d.text((730, 40), cat_text, font=f_small_bold, fill=WHITE)

# Product Title
d.text((720, 78), '60" Gutster Flooring', font=f_h1, fill=TEXT_DARK)
d.text((720, 122), 'Demo Bar', font=f_h1, fill=TEXT_DARK)

# One-sentence 'What it does' (Checklist item 3)
what_it_does = "Professional flooring removal tool designed for demanding demolition jobs."
d.text((720, 180), what_it_does, font=f_h4, fill=(55, 65, 81, 255))

# Key Benefit Bullets (Checklist items 3 & 4)
bullets = [
    ("Upright working posture", "Stand straight while prying to prevent severe lower back and knee fatigue."),
    ("Flooring removal", "Rapidly strips hardwood, glued subfloor, ceramic tile, and underlayment."),
    ("Integrated nail pullers", "Dual forged claws pull nails on the fly without switching tools.")
]

by = 225
for b_title, b_sub in bullets:
    draw_icon_circle(prod_bg, 735, by + 12, 10, ORANGE, 'check')
    d.text((755, by), b_title, font=f_body_bold, fill=TEXT_DARK)
    d.text((755, by + 22), b_sub, font=f_small, fill=TEXT_MUTED)
    by += 56

# Primary CTA Section (y: 430)
draw_rounded_button(prod_bg, (720, 430, 960, 488), radius=6, fill=ORANGE, text="Find a Dealer ›", text_font=f_h4)

# Secondary buy online / contact
d.text((720, 510), "Buy Online   |   Contact Gutster", font=f_body_semi, fill=TEXT_MUTED)
d.line([(720, 532), (795, 532)], fill=BORDER_LIGHT, width=1)
d.line([(820, 532), (935, 532)], fill=BORDER_LIGHT, width=1)

# Fast Shipping / Guarantee Badges
d.text((720, 560), "✓ In Stock at 1,000+ Retailers    ✓ Free Sell Sheet Download    ✓ Commercial Warranty", font=f_small, fill=(75, 85, 99, 255))

layer_prod = create_layer_from_pil("Product_Overview_CTA", prod_bg, top=90, left=0)
grp_prod = nested_layers.Group(name="02_Product Overview & Above Fold CTA", layers=[layer_prod])
all_groups.append(grp_prod)
composite_img.paste(prod_bg, (0, 90), prod_bg)

# ==========================================
# 03 "WHY CHOOSE THIS TOOL?" (3 VALUE PILLARS) (y: 760 to 980)
# ==========================================
why_bg = Image.new('RGBA', (CANVAS_W, 220), LIGHT_BG)
d = ImageDraw.Draw(why_bg)
d.line([(0, 0), (CANVAS_W, 0)], fill=BORDER_LIGHT, width=1)
d.line([(0, 219), (CANVAS_W, 219)], fill=BORDER_LIGHT, width=1)

# Section Title
title_text = "Why Choose This Tool?"
tb = f_h2.getbbox(title_text)
d.text(((CANVAS_W - (tb[2]-tb[0]))//2, 28), title_text, font=f_h2, fill=TEXT_DARK)

# 3 Pillars (width 360, gap 60 across 1200: 120, 540, 960)
pillars = [
    (120, "Durable", "Built to last", "Heat-treated alloy steel construction", "shield"),
    (540, "Effective", "Remove flooring faster", "Superior leverage lifts stubborn boards", "lightning"),
    (960, "Practical", "Get the job done right", "Upright posture saves knees and back", "thumb")
]

for px, ptitle, phead, psub, ictype in pillars:
    draw_icon_circle(why_bg, px + 35, 125, 22, ORANGE, ictype)
    d.text((px + 75, 95), ptitle, font=f_h3, fill=TEXT_DARK)
    d.text((px + 75, 122), phead, font=f_body_bold, fill=TEXT_MUTED)
    d.text((px + 75, 144), psub, font=f_small, fill=TEXT_MUTED)

layer_why = create_layer_from_pil("Why_Choose_This_Tool", why_bg, top=760, left=0)
grp_why = nested_layers.Group(name="03_Why Choose This Tool", layers=[layer_why])
all_groups.append(grp_why)
composite_img.paste(why_bg, (0, 760), why_bg)

# ==========================================
# 04 FEATURES & SEE IT IN ACTION VIDEO (y: 980 to 1530)
# ==========================================
feat_bg = Image.new('RGBA', (CANVAS_W, 550), WHITE)
d = ImageDraw.Draw(feat_bg)

# Left Column: "Product Features" (x: 120 to 680, width: 560)
d.text((120, 30), "Product Features", font=f_h2, fill=TEXT_DARK)
d.line([(120, 70), (240, 70)], fill=ORANGE, width=3)

# Feature Image (pp_feature_tool.png)
feat_img_path = 'd:/Guster website/assets/pp_feature_tool.png'
if os.path.exists(feat_img_path):
    f_raw = Image.open(feat_img_path).convert('RGBA')
    f_resized = f_raw.resize((240, 190), Image.Resampling.LANCZOS)
    feat_bg.paste(f_resized, (120, 95), f_resized)
    d.rounded_rectangle([119, 94, 361, 286], radius=6, outline=BORDER_LIGHT, width=1)

# Feature bullets to the right of image (x: 380 to 680)
features = [
    ("Reinforced steel handle", "Resists bending under heavy load."),
    ("Pierce points", "Penetrates subfloor & hardwood easily."),
    ("Steel wheels fulcrum", "Roll along floor for smooth lifting."),
    ("Dual nail pullers", "Pulls fasteners without extra tools.")
]

fy = 95
for f_title, f_sub in features:
    draw_icon_circle(feat_bg, 395, fy + 10, 8, ORANGE, 'check')
    d.text((415, fy), f_title, font=f_body_bold, fill=TEXT_DARK)
    d.text((415, fy + 20), f_sub, font=f_small, fill=TEXT_MUTED)
    fy += 48

# Right Column: "See It in Action" (x: 740 to 1320, width: 580)
d.text((740, 30), "See It in Action", font=f_h2, fill=TEXT_DARK)
d.line([(740, 70), (860, 70)], fill=ORANGE, width=3)

vid_path = 'd:/Guster website/assets/pp_demo_video.png'
if os.path.exists(vid_path):
    v_raw = Image.open(vid_path).convert('RGBA')
    v_resized = v_raw.resize((580, 360), Image.Resampling.LANCZOS)
    feat_bg.paste(v_resized, (740, 95), v_resized)
    d.rounded_rectangle([739, 94, 1321, 456], radius=8, outline=BORDER_LIGHT, width=1)
    # Overlay large play button
    draw_icon_circle(feat_bg, 740 + 290, 95 + 180, 36, (243, 112, 33, 230), 'play')

d.text((740, 470), "Watch the 60\" Demo Bar tear out hardwood flooring in seconds (30 sec demo)", font=f_small, fill=TEXT_MUTED)

layer_feat = create_layer_from_pil("Features_And_Video", feat_bg, top=980, left=0)
grp_feat = nested_layers.Group(name="04_Features & See It In Action", layers=[layer_feat])
all_groups.append(grp_feat)
composite_img.paste(feat_bg, (0, 980), feat_bg)

# ==========================================
# 05 SPECIFICATIONS TABLE & WHERE TO USE (y: 1530 to 2130)
# ==========================================
spec_bg = Image.new('RGBA', (CANVAS_W, 600), LIGHT_BG)
d = ImageDraw.Draw(spec_bg)
d.line([(0, 0), (CANVAS_W, 0)], fill=BORDER_LIGHT, width=1)

# Left Column: Standardized Specifications Table (x: 120 to 690, width: 570)
d.text((120, 35), "Product Specifications", font=f_h2, fill=TEXT_DARK)
d.line([(120, 75), (280, 75)], fill=ORANGE, width=3)

specs = [
    ("Product Name", '60" Gutster Flooring Demo Bar'),
    ("SKU", "GBAR-06R"),
    ("UPC", "896908001054"),
    ("Color", "Safety Hi-Vis Orange / Industrial Black"),
    ("Dimensions", '60" Length x 6" Head Width'),
    ("Weight", "12.5 lbs (Heavy-Duty)"),
    ("Material", "Heat-Treated Forged Alloy Steel"),
    ("Fulcrum Type", "Cast Solid Steel Pivot Wheels"),
    ("Pack Quantity", "1 Unit / Master Carton 2 Units")
]

tbl_y = 100
tbl_w = 570
row_h = 42

for s_idx, (spec_k, spec_v) in enumerate(specs):
    ry = tbl_y + s_idx * row_h
    row_bg = WHITE if s_idx % 2 == 0 else (243, 244, 246, 255)
    d.rectangle([120, ry, 120 + tbl_w, ry + row_h], fill=row_bg, outline=BORDER_LIGHT, width=1)
    d.text((135, ry + 12), spec_k, font=f_body_bold, fill=TEXT_DARK)
    d.text((320, ry + 12), spec_v, font=f_body, fill=(55, 65, 81, 255))

# Right Column: "Where Can You Use It?" (x: 740 to 1320, width: 580)
d.text((740, 35), "Where Can You Use It?", font=f_h2, fill=TEXT_DARK)
d.line([(740, 75), (880, 75)], fill=ORANGE, width=3)

app_cards = [
    ("Hardwood Flooring", "Solid & Engineered Oak, Maple, Bamboo", "pp_use_hardwood.png"),
    ("Subfloor Removal", "Plywood, OSB & Tile Cement Backer", "pp_use_subfloor.png")
]
aw = 275
ah = 250
for aidx, (atitle, asub, afile) in enumerate(app_cards):
    ax = 740 + aidx * (aw + 30)
    ay = 100
    d.rounded_rectangle([ax, ay, ax + aw, ay + ah], radius=8, fill=WHITE, outline=BORDER_LIGHT, width=1)
    apath = f'd:/Guster website/assets/{afile}'
    if os.path.exists(apath):
        a_raw = Image.open(apath).convert('RGBA')
        a_resized = a_raw.resize((aw - 16, 150), Image.Resampling.LANCZOS)
        spec_bg.paste(a_resized, (ax + 8, ay + 8), a_resized)
        
    d.text((ax + 16, ay + 175), atitle, font=f_h4, fill=TEXT_DARK)
    d.text((ax + 16, ay + 205), asub, font=f_small, fill=TEXT_MUTED)

# Application Pills row below (y: 385)
d.text((740, 385), "Recommended Jobsite Applications:", font=f_body_bold, fill=TEXT_DARK)
pills = ["Hardwood", "Ceramic Tile", "OSB Subfloor", "Tack Strips", "Deck Planks", "Roof Sheathing"]
px = 740
for pill in pills:
    pw = len(pill) * 9 + 24
    d.rounded_rectangle([px, 420, px + pw, 452], radius=4, fill=(235, 238, 242, 255))
    d.text((px + 12, 428), pill, font=f_small_bold, fill=(55, 65, 81, 255))
    px += pw + 12

layer_spec = create_layer_from_pil("Specifications_And_Where_To_Use", spec_bg, top=1530, left=0)
grp_spec = nested_layers.Group(name="05_Specifications & Where To Use", layers=[layer_spec])
all_groups.append(grp_spec)
composite_img.paste(spec_bg, (0, 1530), spec_bg)

# ==========================================
# 06 DOWNLOADS & FAQS (y: 2130 to 2610)
# ==========================================
dn_bg = Image.new('RGBA', (CANVAS_W, 480), WHITE)
d = ImageDraw.Draw(dn_bg)

# Left Column: Downloads & Resources (x: 120 to 500, width: 380)
d.text((120, 30), "Downloads & Resources", font=f_h2, fill=TEXT_DARK)
d.line([(120, 70), (260, 70)], fill=ORANGE, width=3)

# Download Sell Sheet Card
d.rounded_rectangle([120, 95, 500, 360], radius=8, fill=LIGHT_BG, outline=BORDER_LIGHT, width=1)

# Red PDF Badge
d.rounded_rectangle([145, 120, 195, 170], radius=6, fill=(220, 38, 38, 255))
d.text((155, 135), "PDF", font=f_h4, fill=WHITE)

d.text((215, 125), "Product Sell Sheet", font=f_h3, fill=TEXT_DARK)
d.text((215, 150), "Format: PDF Document (1.2 MB)", font=f_small, fill=TEXT_MUTED)

d.text((145, 195), "Download printable 1-page contractor sell sheet with", font=f_small, fill=(75, 85, 99, 255))
d.text((145, 215), "complete specifications, UPC codes, and ordering details.", font=f_small, fill=(75, 85, 99, 255))

draw_rounded_button(dn_bg, (145, 265, 380, 320), radius=6, fill=ORANGE, text="Download PDF ⤓", text_font=f_body_bold)

# Right Column: FAQs (x: 550 to 1320, width: 770)
d.text((550, 30), "Frequently Asked Questions", font=f_h2, fill=TEXT_DARK)
d.line([(550, 70), (700, 70)], fill=ORANGE, width=3)

faqs = [
    ("What applications is this 60\" tool designed for?",
     "It is engineered specifically for hardwood floor removal, ceramic tile tear-out, glued plywood subfloor prying, and heavy underlayment demolition without back bending."),
    ("What are the product specifications and materials?",
     "Measures 60 inches overall, weighs 12.5 lbs, and is forged from heat-treated alloy steel with dual nail pullers and heavy-duty steel fulcrum wheels."),
    ("Where can I purchase Gutster tools?",
     "Available through 1,000+ authorized retail dealer locations nationwide, online via The Tool Aisle, or direct for wholesale dealer accounts.")
]

faq_y = 95
for q, a in faqs:
    # FAQ Accordion Box
    d.rounded_rectangle([550, faq_y, 1320, faq_y + 90], radius=6, fill=LIGHT_BG, outline=BORDER_LIGHT, width=1)
    d.text((570, faq_y + 16), "+ " + q, font=f_body_bold, fill=TEXT_DARK)
    d.text((570, faq_y + 45), a, font=f_small, fill=TEXT_MUTED)
    faq_y += 105

layer_dn = create_layer_from_pil("Downloads_And_FAQs", dn_bg, top=2130, left=0)
grp_dn = nested_layers.Group(name="06_Downloads & Resources + FAQs", layers=[layer_dn])
all_groups.append(grp_dn)
composite_img.paste(dn_bg, (0, 2130), dn_bg)

# ==========================================
# 07 READY TO GET STARTED? (FINAL CTA) (y: 2610 to 2830)
# ==========================================
cta_bg = Image.new('RGBA', (CANVAS_W, 220), DARK_BG)
d = ImageDraw.Draw(cta_bg)

d.text((CANVAS_W//2 - 180, 35), "Ready to Get Started?", font=f_h1, fill=WHITE)
sub = "Find the right Gutster product for your next jobsite project."
sb = f_body.getbbox(sub)
d.text(((CANVAS_W - (sb[2]-sb[0]))//2, 85), sub, font=f_body, fill=(209, 213, 219, 255))

draw_rounded_button(cta_bg, (CANVAS_W//2 - 120, 125, CANVAS_W//2 + 120, 180), radius=6, fill=ORANGE, text="Find a Dealer ›", text_font=f_body_bold)

layer_cta = create_layer_from_pil("Ready_To_Get_Started_CTA", cta_bg, top=2610, left=0)
grp_cta = nested_layers.Group(name="07_Ready To Get Started (Final CTA)", layers=[layer_cta])
all_groups.append(grp_cta)
composite_img.paste(cta_bg, (0, 2610), cta_bg)

# ==========================================
# 08 FOOTER & COPYRIGHT BAR (y: 2830 to 3050)
# ==========================================
foot_bg = Image.new('RGBA', (CANVAS_W, 220), (14, 14, 14, 255))
d = ImageDraw.Draw(foot_bg)

d.text((120, 30), "GUTSTER", font=f_logo, fill=WHITE)
d.text((276, 30), "®", font=get_font(FONT_BOLD, 14), fill=ORANGE)
d.text((120, 75), "Patented demolition tools built for maximum leverage.", font=f_small, fill=(160, 160, 160, 255))
d.text((120, 95), "Proudly serving professional trades since 2015.", font=f_small, fill=(160, 160, 160, 255))

d.text((460, 35), "Products", font=f_body_bold, fill=WHITE)
d.text((460, 65), "Flooring Demo Bars\nDeck Wreckers\nT-Rex Ripper Extractor\nSurface Protection Films", font=f_small, fill=(180, 180, 180, 255))

d.text((740, 35), "Trade Resources", font=f_body_bold, fill=WHITE)
d.text((740, 65), "Product Sell Sheets\nDemo Video Library\nBecome a Dealer\nFrequently Asked Questions", font=f_small, fill=(180, 180, 180, 255))

d.text((1020, 35), "Contact Gutster", font=f_body_bold, fill=WHITE)
d.text((1020, 65), "Email: info@gutstertools.com\nPhone: 1-800-GUTSTER\nMon - Fri: 8am - 5pm EST", font=f_small, fill=(180, 180, 180, 255))

d.rectangle([0, 175, CANVAS_W, 220], fill=ORANGE)
copy_txt = "GUTSTER® – Built for the Jobsite   |   © 2026 Gutster Tools. All Rights Reserved.   |   Zoho Sites Ready"
tb = f_small_bold.getbbox(copy_txt)
d.text(((CANVAS_W - (tb[2]-tb[0]))//2, 192), copy_txt, font=f_small_bold, fill=WHITE)

layer_foot = create_layer_from_pil("Footer_and_Copyright", foot_bg, top=2830, left=0)
grp_foot = nested_layers.Group(name="08_Footer & Copyright Bar", layers=[layer_foot])
all_groups.append(grp_foot)
composite_img.paste(foot_bg, (0, 2830), foot_bg)

# Save High-Res PNG Preview
png_path = r'D:\Guster website\Gutster_Product_Detail_Page_Layout.png'
composite_img.save(png_path, quality=95)
print(f"High-res PNG saved to: {png_path} ({os.path.getsize(png_path)} bytes)")

# Compile Native PSD
psd_path = r'D:\Guster website\Gutster_Product_Detail_Page_Layout.psd'
psd = nested_layers.nested_layers_to_psd(
    all_groups,
    color_mode=enums.ColorMode.rgb,
    size=(CANVAS_W, CANVAS_H),
    compression=enums.Compression.rle
)

with open(psd_path, 'wb') as f:
    psd.write(f)

print(f"PSD file successfully generated: {psd_path} ({os.path.getsize(psd_path)} bytes)")

# Verify with psd-tools
verify_psd = PSDImage.open(psd_path)
print("PSD Verification:")
print(" - Size:", verify_psd.size)
print(" - Layer Groups:", [x.name for x in verify_psd])
