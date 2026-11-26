import os
from PIL import Image

def crop_center_cover(im, target_w, target_h):
    im_w, im_h = im.size
    target_ratio = target_w / target_h
    im_ratio = im_w / im_h
    
    if im_ratio > target_ratio:
        # Image is wider than needed, crop width
        new_w = int(im_h * target_ratio)
        left = (im_w - new_w) // 2
        im = im.crop((left, 0, left + new_w, im_h))
    else:
        # Image is taller than needed, crop height
        new_h = int(im_w / target_ratio)
        top = (im_h - new_h) // 2
        im = im.crop((0, top, im_w, top + new_h))
        
    return im.resize((target_w, target_h), Image.Resampling.LANCZOS)

# 1. Flooring card
im_floor = Image.open('d:/Guster website/assets/rect_173.png').convert('RGB')
crop_center_cover(im_floor, 400, 220).save('d:/Guster website/assets/card_flooring.jpg', quality=95)

# 2. Decking card
im_deck = Image.open('d:/Guster website/assets/duckbill_live.jpg').convert('RGB')
crop_center_cover(im_deck, 400, 220).save('d:/Guster website/assets/card_decking.jpg', quality=95)

# 3. Drywall card
im_drywall = Image.open('d:/Guster website/assets/48_wall_ceiling_live.jpg').convert('RGB')
crop_center_cover(im_drywall, 400, 220).save('d:/Guster website/assets/card_drywall.jpg', quality=95)

# 4. Staples & Nails card
im_staples = Image.open('d:/Guster website/assets/trex_15_live.jpg').convert('RGB')
crop_center_cover(im_staples, 400, 220).save('d:/Guster website/assets/card_staples.jpg', quality=95)

# 5. Protect Floors card
im_prot_floor = Image.open('d:/Guster website/assets/breathetect_live.jpg').convert('RGB')
crop_center_cover(im_prot_floor, 400, 220).save('d:/Guster website/assets/card_protect_floors.jpg', quality=95)

# 6. Protect Concrete card
im_prot_conc = Image.open('d:/Guster website/assets/bengal_board_live.jpg').convert('RGB')
crop_center_cover(im_prot_conc, 400, 220).save('d:/Guster website/assets/card_protect_concrete.jpg', quality=95)

# Also let's prepare the Hero Banner image!
# In the hero banner, rect_173.png is the contractor in boots standing on joists prying subfloor!
# Let's save a dedicated hero_banner_action.jpg at 700x480
hero_im = Image.open('d:/Guster website/assets/rect_173.png').convert('RGB')
crop_center_cover(hero_im, 700, 480).save('d:/Guster website/assets/hero_banner_action.jpg', quality=95)

print("All 6 task cards and hero_banner_action.jpg generated successfully!")
