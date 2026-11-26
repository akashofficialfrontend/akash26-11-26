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

f_h1 = get_font(FONT_BOLD, 46)
f_h2 = get_font(FONT_BOLD, 32)
f_h3 = get_font(FONT_BOLD, 22)
f_h4 = get_font(FONT_BOLD, 17)
f_body_bold = get_font(FONT_BOLD, 15)
f_body_semi = get_font(FONT_SEMI, 16)
f_body = get_font(FONT_REG, 15)
f_small = get_font(FONT_REG, 13)
f_small_bold = get_font(FONT_BOLD, 12)
f_logo = get_font(FONT_BOLD, 30)

# Colors
ORANGE = (243, 112, 33, 255)       # Gutster Orange #F37021
ORANGE_HOVER = (217, 93, 18, 255)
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
CANVAS_H = 2850

# Helper drawing functions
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
    elif icon_type == 'clock':
        d.ellipse([cx-r*0.6, cy-r*0.6, cx+r*0.6, cy+r*0.6], outline=(255,255,255,255), width=2)
        d.line([(cx, cy), (cx, cy-r*0.35)], fill=(255,255,255,255), width=2)
        d.line([(cx, cy), (cx+r*0.3, cy)], fill=(255,255,255,255), width=2)
    elif icon_type == 'shield':
        d.polygon([(cx, cy-r*0.55), (cx+r*0.45, cy-r*0.3), (cx+r*0.4, cy+r*0.2), (cx, cy+r*0.55), (cx-r*0.4, cy+r*0.2), (cx-r*0.45, cy-r*0.3)], outline=(255,255,255,255), fill=None, width=2)
    elif icon_type == 'thumb':
        d.ellipse([cx-r*0.4, cy-r*0.4, cx+r*0.4, cy+r*0.4], outline=(255,255,255,255), width=2)

print("Starting Homepage generation...")

all_groups = []

# Base composite image to save final high-res PNG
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
# 02 HERO BANNER & VALUE PROPS (y: 90 to 760)
# ==========================================
hero_img = Image.new('RGBA', (CANVAS_W, 560), DARK_BG)
d = ImageDraw.Draw(hero_img)
# Subtle texture / dark gradient
for y_line in range(0, 560, 4):
    d.line([(0, y_line), (CANVAS_W, y_line)], fill=(24, 24, 24, 100), width=1)

# Left Column Content
d.text((120, 60), "GUTSTER TOOLS.", font=f_h3, fill=WHITE)
d.text((120, 105), "WORK HARDER.", font=f_h1, fill=ORANGE)
d.text((120, 160), "SAVE TIME.", font=f_h1, fill=ORANGE)

d.text((120, 240), "Professional-grade tools for demolition,", font=f_h4, fill=(209, 213, 219, 255))
d.text((120, 270), "removal and jobsite protection.", font=f_h4, fill=(209, 213, 219, 255))

# CTAs
draw_rounded_button(hero_img, (120, 340, 290, 396), radius=6, fill=ORANGE, text="Shop Products ›", text_font=f_body_bold)
draw_rounded_button(hero_img, (305, 340, 465, 396), radius=6, fill=(35, 35, 35, 255), text="Find a Dealer ›", text_font=f_body_bold, outline=(150, 150, 150, 255), outline_w=1)
draw_rounded_button(hero_img, (480, 340, 630, 396), radius=6, fill=(35, 35, 35, 255), text="Watch Video ▶", text_font=f_body_bold, outline=(150, 150, 150, 255), outline_w=1)

# Right Column: Hero Visual Photo
hero_action_path = 'd:/Guster website/assets/hp_hero_action.png'
if os.path.exists(hero_action_path):
    action_raw = Image.open(hero_action_path).convert('RGBA')
    # Resize to fit nicely
    action_w = 620
    action_h = int(action_w * (action_raw.height / action_raw.width))
    action_resized = action_raw.resize((action_w, action_h), Image.Resampling.LANCZOS)
    hero_img.paste(action_resized, (700, 50), action_resized)
    # Border around image
    d.rounded_rectangle([698, 48, 700 + action_w + 2, 50 + action_h + 2], radius=8, outline=(80, 80, 80, 255), width=2)

layer_hero = create_layer_from_pil("Hero_Main_Banner", hero_img, top=90, left=0)
composite_img.paste(hero_img, (0, 90), hero_img)

# Value Props Strip (y: 650 to 760)
val_img = Image.new('RGBA', (CANVAS_W, 110), WHITE)
d = ImageDraw.Draw(val_img)
d.line([(0, 109), (CANVAS_W, 109)], fill=BORDER_LIGHT, width=1)

# 3 Pillars
props = [
    (180, "Faster", "Demolish up to 5x faster", "clock"),
    (600, "Safer", "Ergonomic upright posture", "shield"),
    (1020, "Easier", "Maximum leverage, less fatigue", "thumb")
]
for x_center, title, sub, ic_type in props:
    draw_icon_circle(val_img, x_center - 130, 55, 24, ORANGE, ic_type)
    d.text((x_center - 90, 32), title, font=f_h3, fill=TEXT_DARK)
    d.text((x_center - 90, 60), sub, font=f_small, fill=TEXT_MUTED)

layer_val = create_layer_from_pil("Value_Props_Bar", val_img, top=650, left=0)
composite_img.paste(val_img, (0, 650), val_img)

grp_hero = nested_layers.Group(name="02_Hero Banner & Value Props", layers=[layer_val, layer_hero])
all_groups.append(grp_hero)

# ==========================================
# 03 "WHAT ARE YOU TRYING TO DO?" (y: 760 to 1210)
# ==========================================
way_bg = Image.new('RGBA', (CANVAS_W, 450), LIGHT_BG)
d = ImageDraw.Draw(way_bg)
# Header
title_text = "What Are You Trying to Do?"
tb = f_h2.getbbox(title_text)
d.text(((CANVAS_W - (tb[2]-tb[0]))//2, 35), title_text, font=f_h2, fill=TEXT_DARK)
sub_text = "Select your project category to find the right tool engineered for the job"
sb = f_body.getbbox(sub_text)
d.text(((CANVAS_W - (sb[2]-sb[0]))//2, 80), sub_text, font=f_body, fill=TEXT_MUTED)

cards = [
    ("Remove Flooring", "hp_tile_remove_flooring.png"),
    ("Remove Decking", "hp_tile_remove_decking.png"),
    ("Protect Surfaces", "hp_tile_protect_surfaces.png"),
    ("Remove Staples & Nails", "hp_tile_remove_staples.png"),
    ("Protect Concrete", "hp_tile_protect_concrete.png")
]

card_w = 224
card_h = 270
start_x = 120
start_y = 130

for idx, (ctitle, cfile) in enumerate(cards):
    cx = start_x + idx * (card_w + 20)
    cy = start_y
    card_img = Image.new('RGBA', (card_w, card_h), WHITE)
    cd = ImageDraw.Draw(card_img)
    
    # Load photo crop
    cpath = f'd:/Guster website/assets/{cfile}'
    if os.path.exists(cpath):
        p_raw = Image.open(cpath).convert('RGBA')
        p_resized = p_raw.resize((card_w, card_h - 70), Image.Resampling.LANCZOS)
        card_img.paste(p_resized, (0, 0), p_resized)
    else:
        cd.rectangle([0, 0, card_w, card_h - 70], fill=(200, 200, 200, 255))
        
    # Dark bottom pill / container for title
    cd.rectangle([0, card_h - 70, card_w, card_h], fill=(32, 32, 32, 255))
    tb = f_body_bold.getbbox(ctitle)
    tw = tb[2] - tb[0]
    cd.text(((card_w - tw)//2, card_h - 48), ctitle, font=f_body_bold, fill=WHITE)
    # Subtle orange indicator bar at bottom
    cd.rectangle([0, card_h - 4, card_w, card_h], fill=ORANGE)
    
    cd.rounded_rectangle([0, 0, card_w - 1, card_h - 1], radius=8, outline=BORDER_LIGHT, width=1)
    way_bg.paste(card_img, (cx, cy), card_img)

layer_way = create_layer_from_pil("What_Are_You_Trying_To_Do", way_bg, top=760, left=0)
grp_way = nested_layers.Group(name="03_What Are You Trying To Do", layers=[layer_way])
all_groups.append(grp_way)
composite_img.paste(way_bg, (0, 760), way_bg)

# ==========================================
# 04 FEATURED PRODUCTS SECTION (y: 1210 to 1770)
# ==========================================
feat_bg = Image.new('RGBA', (CANVAS_W, 560), WHITE)
d = ImageDraw.Draw(feat_bg)
# Header
title_text = "Featured Products"
tb = f_h2.getbbox(title_text)
d.text(((CANVAS_W - (tb[2]-tb[0]))//2, 35), title_text, font=f_h2, fill=TEXT_DARK)
sub_text = "Patented professional demolition tools engineered for maximum jobsite leverage"
sb = f_body.getbbox(sub_text)
d.text(((CANVAS_W - (sb[2]-sb[0]))//2, 80), sub_text, font=f_body, fill=TEXT_MUTED)

f_cards = [
    {
        "title": '60" Gutster Flooring Demo Bar',
        "cat": "FLOORING DEMOLITION",
        "best": "Best for: Upright hardwood & subfloor tear-out with dual nail pullers",
        "img": "d:/Guster website/assets/prod60_0.png",
        "is_png": True
    },
    {
        "title": "Duckbill Deck Wrecker",
        "cat": "DECK DEMOLITION",
        "best": "Best for: Fast plank removal without damaging underlying joists",
        "img": "d:/Guster website/assets/duckbill_main.jpg",
        "is_png": False
    },
    {
        "title": "15\" T-Rex Ripper Extractor",
        "cat": "STAPLE & NAIL REMOVAL",
        "best": "Best for: Digging out ring-shank nails & embedded floor staples",
        "img": "d:/Guster website/assets/trex_main.jpg",
        "is_png": False
    },
    {
        "title": "BreatheTect Surface Film",
        "cat": "SURFACE PROTECTION",
        "best": "Best for: Vapor-permeable curing protection for hardwood & tile",
        "img": "d:/Guster website/assets/breathetect_main.jpg",
        "is_png": False
    }
]

card_w = 280
card_h = 400
start_x = 120
start_y = 125

for idx, p in enumerate(f_cards):
    cx = start_x + idx * (card_w + 26)
    cy = start_y
    card_img = Image.new('RGBA', (card_w, card_h), WHITE)
    cd = ImageDraw.Draw(card_img)
    
    cd.rounded_rectangle([0, 0, card_w - 1, card_h - 1], radius=8, fill=WHITE, outline=BORDER_LIGHT, width=1)
    
    # Image area (height 190)
    img_box_h = 190
    if os.path.exists(p["img"]):
        raw_p = Image.open(p["img"]).convert('RGBA')
        raw_p.thumbnail((card_w - 40, img_box_h - 20), Image.Resampling.LANCZOS)
        px = (card_w - raw_p.width) // 2
        py = (img_box_h - raw_p.height) // 2 + 10
        card_img.paste(raw_p, (px, py), raw_p)
    
    # Category Tag
    cd.rounded_rectangle([20, 205, 20 + len(p["cat"])*7 + 16, 225], radius=3, fill=(255, 243, 235, 255))
    cd.text((28, 209), p["cat"], font=f_small_bold, fill=ORANGE)
    
    # Product Title
    cd.text((20, 235), p["title"], font=f_h4, fill=TEXT_DARK)
    
    # "Best for" description
    words = p["best"].split()
    lines = []
    cur_line = ""
    for w in words:
        test = cur_line + (" " if cur_line else "") + w
        if f_small.getbbox(test)[2] < card_w - 40:
            cur_line = test
        else:
            lines.append(cur_line)
            cur_line = w
    if cur_line:
        lines.append(cur_line)
    
    y_text = 270
    for l in lines[:2]:
        cd.text((20, y_text), l, font=f_small, fill=TEXT_MUTED)
        y_text += 18
        
    draw_rounded_button(card_img, (20, 335, card_w - 20, 375), radius=5, fill=WHITE, text="Learn More ›", text_font=f_body_bold, text_color=ORANGE, outline=ORANGE, outline_w=1.5)
    
    feat_bg.paste(card_img, (cx, cy), card_img)

layer_feat = create_layer_from_pil("Featured_Products_Grid", feat_bg, top=1210, left=0)
grp_feat = nested_layers.Group(name="04_Featured Products", layers=[layer_feat])
all_groups.append(grp_feat)
composite_img.paste(feat_bg, (0, 1210), feat_bg)

# ==========================================
# 05 SPLIT: SEE IT IN ACTION & WHY CHOOSE GUTSTER (y: 1770 to 2280)
# ==========================================
split_bg = Image.new('RGBA', (CANVAS_W, 510), DARK_BG)
d = ImageDraw.Draw(split_bg)

# Left Column: "See It in Action" (x: 120 to 800)
d.text((120, 40), "See It in Action", font=f_h2, fill=WHITE)
d.line([(120, 85), (280, 85)], fill=ORANGE, width=3)
d.text((120, 100), "Watch real contractors save hours of demolition time on the jobsite.", font=f_body, fill=(180, 180, 180, 255))

vids = [
    ("Flooring Demo", "hp_vid_flooring_demo.png"),
    ("Deck Removal", "hp_vid_deck_removal.png"),
    ("Staple Removal", "hp_vid_staple_removal.png")
]
vw = 210
vh = 160
for idx, (vtitle, vfile) in enumerate(vids):
    vx = 120 + idx * (vw + 20)
    vy = 145
    v_card = Image.new('RGBA', (vw, vh), DARK_CARD)
    vd = ImageDraw.Draw(v_card)
    
    vpath = f'd:/Guster website/assets/{vfile}'
    if os.path.exists(vpath):
        v_raw = Image.open(vpath).convert('RGBA')
        v_resized = v_raw.resize((vw, vh - 40), Image.Resampling.LANCZOS)
        v_card.paste(v_resized, (0, 0), v_resized)
        
    draw_icon_circle(v_card, vw//2, (vh - 40)//2, 22, (243, 112, 33, 230), 'play')
    
    vd.rectangle([0, vh - 40, vw, vh], fill=(24, 24, 24, 255))
    tb = f_body_bold.getbbox(vtitle)
    vd.text(((vw - (tb[2]-tb[0]))//2, vh - 28), vtitle, font=f_body_bold, fill=WHITE)
    
    vd.rounded_rectangle([0, 0, vw-1, vh-1], radius=6, outline=DARK_BORDER, width=1)
    split_bg.paste(v_card, (vx, vy), v_card)

# Right Column: "Why Choose Gutster?" Card (x: 830 to 1320, width: 490px)
rc_w = 490
rc_h = 420
rc_card = Image.new('RGBA', (rc_w, rc_h), DARK_CARD)
rd = ImageDraw.Draw(rc_card)
rd.rounded_rectangle([0, 0, rc_w - 1, rc_h - 1], radius=8, fill=DARK_CARD, outline=DARK_BORDER, width=1)

rd.text((35, 35), "Why Choose Gutster?", font=f_h2, fill=WHITE)
rd.line([(35, 80), (180, 80)], fill=ORANGE, width=3)

bullets = [
    ("Patented Solutions", "Exclusive head angles & fulcrum pivot points patented in the US."),
    ("Built for the Jobsite", "Heavy-duty heat-treated forged alloy steel built to endure harsh commercial abuse."),
    ("Trusted by Professionals", "In business since 2015, stocked in 1,000+ retail locations across all 50 states.")
]

by = 105
for b_title, b_desc in bullets:
    draw_icon_circle(rc_card, 50, by + 12, 12, ORANGE, 'check')
    rd.text((75, by), b_title, font=f_h4, fill=WHITE)
    words = b_desc.split()
    line1, line2 = "", ""
    for w in words:
        if f_small.getbbox(line1 + " " + w)[2] < 380:
            line1 += (" " if line1 else "") + w
        else:
            line2 += (" " if line2 else "") + w
    rd.text((75, by + 24), line1, font=f_small, fill=(180, 180, 180, 255))
    if line2:
        rd.text((75, by + 42), line2, font=f_small, fill=(180, 180, 180, 255))
    by += 72

draw_rounded_button(rc_card, (35, 345, 220, 395), radius=6, fill=ORANGE, text="Learn More ›", text_font=f_body_bold)
split_bg.paste(rc_card, (830, 45), rc_card)

layer_split = create_layer_from_pil("See_It_In_Action_Why_Gutster", split_bg, top=1770, left=0)
grp_split = nested_layers.Group(name="05_See It in Action & Why Choose Gutster", layers=[layer_split])
all_groups.append(grp_split)
composite_img.paste(split_bg, (0, 1770), split_bg)

# ==========================================
# 06 PARTNER WITH GUTSTER (DEALER / RETAILER) (y: 2280 to 2580)
# ==========================================
deal_bg = Image.new('RGBA', (CANVAS_W, 300), (28, 28, 28, 255))
d = ImageDraw.Draw(deal_bg)

c_path = 'd:/Guster website/assets/hp_contractor.png'
if os.path.exists(c_path):
    c_raw = Image.open(c_path).convert('RGBA')
    c_resized = c_raw.resize((500, 300), Image.Resampling.LANCZOS)
    deal_bg.paste(c_resized, (0, 0), c_resized)
    for gx in range(500):
        alpha = int(255 * (gx / 500.0))
        d.line([(gx, 0), (gx, 300)], fill=(28, 28, 28, alpha), width=1)

d.text((450, 60), "Partner with Gutster", font=f_h1, fill=WHITE)
d.text((450, 125), "Become a Dealer and bring trusted, high-margin tools to your professional contractor customers.", font=f_h4, fill=(209, 213, 219, 255))

draw_rounded_button(deal_bg, (450, 185, 650, 240), radius=6, fill=ORANGE, text="Become a Dealer ›", text_font=f_body_bold)
draw_rounded_button(deal_bg, (665, 185, 865, 240), radius=6, fill=(45, 45, 45, 255), text="Download Catalog ›", text_font=f_body_bold, outline=(160, 160, 160, 255), outline_w=1)
draw_rounded_button(deal_bg, (880, 185, 1050, 240), radius=6, fill=(45, 45, 45, 255), text="Find a Dealer ›", text_font=f_body_bold, outline=(160, 160, 160, 255), outline_w=1)

layer_deal = create_layer_from_pil("Partner_With_Gutster_Dealer", deal_bg, top=2280, left=0)
grp_deal = nested_layers.Group(name="06_Partner With Gutster (Dealer Section)", layers=[layer_deal])
all_groups.append(grp_deal)
composite_img.paste(deal_bg, (0, 2280), deal_bg)

# ==========================================
# 07 FOOTER & COPYRIGHT BAR (y: 2580 to 2850)
# ==========================================
foot_bg = Image.new('RGBA', (CANVAS_W, 270), (14, 14, 14, 255))
d = ImageDraw.Draw(foot_bg)

d.text((120, 40), "GUTSTER", font=f_logo, fill=WHITE)
d.text((276, 40), "®", font=get_font(FONT_BOLD, 14), fill=ORANGE)
d.text((120, 85), "Patented professional-grade tools", font=f_small, fill=(160, 160, 160, 255))
d.text((120, 105), "designed to save time, labor & back strain.", font=f_small, fill=(160, 160, 160, 255))
d.text((120, 135), "Proudly serving the trades since 2015.", font=f_small, fill=(160, 160, 160, 255))

d.text((460, 45), "Products", font=f_body_bold, fill=WHITE)
d.line([(460, 68), (510, 68)], fill=ORANGE, width=2)
p_links = ["Flooring Demo Bars", "Deck Demolition Bars", "Staple & Nail Extractors", "Surface Protection Films", "Contractor PPE & Bags"]
ly = 80
for pl in p_links:
    d.text((460, ly), pl, font=f_small, fill=(180, 180, 180, 255))
    ly += 22

d.text((740, 45), "Trade Resources", font=f_body_bold, fill=WHITE)
d.line([(740, 68), (810, 68)], fill=ORANGE, width=2)
r_links = ["Product Sell Sheets", "Product Demonstration Videos", "Become a Dealer", "Find a Dealer Store", "FAQ & Support"]
ly = 80
for rl in r_links:
    d.text((740, ly), rl, font=f_small, fill=(180, 180, 180, 255))
    ly += 22

d.text((1020, 45), "Contact Gutster", font=f_body_bold, fill=WHITE)
d.line([(1020, 68), (1090, 68)], fill=ORANGE, width=2)
d.text((1020, 80), "Email: info@gutstertools.com", font=f_small, fill=(180, 180, 180, 255))
d.text((1020, 102), "Phone: 1-800-GUTSTER", font=f_small, fill=(180, 180, 180, 255))
d.text((1020, 124), "Hours: Mon - Fri, 8am - 5pm EST", font=f_small, fill=(180, 180, 180, 255))
d.text((1020, 155), "Follow Gutster: [YouTube] [Facebook] [LinkedIn]", font=f_small_bold, fill=ORANGE)

d.rectangle([0, 215, CANVAS_W, 270], fill=ORANGE)
copy_txt = "GUTSTER® – Built for the Jobsite   |   © 2026 Gutster Tools. All Rights Reserved.   |   Privacy Policy   |   Terms of Service"
tb = f_small_bold.getbbox(copy_txt)
d.text(((CANVAS_W - (tb[2]-tb[0]))//2, 235), copy_txt, font=f_small_bold, fill=WHITE)

layer_foot = create_layer_from_pil("Footer_and_Copyright", foot_bg, top=2580, left=0)
grp_foot = nested_layers.Group(name="07_Footer & Copyright Bar", layers=[layer_foot])
all_groups.append(grp_foot)
composite_img.paste(foot_bg, (0, 2580), foot_bg)

# Save High-Res PNG Preview
png_path = r'D:\Guster website\Gutster_Homepage_Layout.png'
composite_img.save(png_path, quality=95)
print(f"High-res PNG saved to: {png_path} ({os.path.getsize(png_path)} bytes)")

# Compile Native PSD
psd_path = r'D:\Guster website\Gutster_Homepage_Layout.psd'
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
