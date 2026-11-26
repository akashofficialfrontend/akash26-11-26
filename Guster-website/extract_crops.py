from PIL import Image

ref = Image.open(r'C:/Users/snssystem/.gemini/antigravity/brain/d6d27d04-dc04-42a9-8403-4152ed35be52/.user_uploaded/media_1795264823706_6cb73c7e.jpg')
w, h = ref.size
# Left half: Homepage (0 to 512, 0 to 682)
# Right half: Product Page (512 to 1024, 0 to 682)

# 1. Homepage Hero Image / Action shot
# In homepage, hero is roughly x: 20 to 500, y: 80 to 220
hero_crop = ref.crop((235, 90, 495, 215))
hero_crop.save('d:/Guster website/assets/hp_hero_action.png')

# 2. What Are You Trying to Do tiles
# y is roughly 270 to 330
# 5 tiles across x: 28 to 485
tiles = [
    ('remove_flooring', (28, 270, 102, 330)),
    ('remove_decking', (105, 270, 178, 330)),
    ('protect_surfaces', (182, 270, 255, 330)),
    ('remove_staples', (258, 270, 330, 330)),
    ('protect_concrete', (333, 270, 407, 330)),
]
for name, box in tiles:
    tile_crop = ref.crop(box)
    tile_crop.save(f'd:/Guster website/assets/hp_tile_{name}.png')

# 3. See It in Action video cards
# y is roughly 475 to 525
vids = [
    ('flooring_demo', (34, 477, 116, 526)),
    ('deck_removal', (123, 477, 212, 526)),
    ('staple_removal', (217, 477, 303, 526)),
]
for name, box in vids:
    vid_crop = ref.crop(box)
    vid_crop.save(f'd:/Guster website/assets/hp_vid_{name}.png')

# 4. Partner with Gutster contractor banner
# y is roughly 535 to 595, x: 20 to 495
contractor_crop = ref.crop((22, 538, 205, 595))
contractor_crop.save('d:/Guster website/assets/hp_contractor.png')

# 5. Product Page Assets (Right side: x > 512)
# Product main image:
prod_main_crop = ref.crop((530, 115, 780, 180))
prod_main_crop.save('d:/Guster website/assets/pp_main_tool.png')

# Product thumbnails (3 thumbnails)
pp_thumb1 = ref.crop((540, 190, 600, 235))
pp_thumb2 = ref.crop((605, 190, 678, 235))
pp_thumb3 = ref.crop((683, 190, 770, 235))
pp_thumb1.save('d:/Guster website/assets/pp_thumb1.png')
pp_thumb2.save('d:/Guster website/assets/pp_thumb2.png')
pp_thumb3.save('d:/Guster website/assets/pp_thumb3.png')

# Feature photo (tool head on subfloor)
pp_feat = ref.crop((540, 350, 630, 425))
pp_feat.save('d:/Guster website/assets/pp_feature_tool.png')

# Product demo video
pp_demo_vid = ref.crop((760, 350, 975, 425))
pp_demo_vid.save('d:/Guster website/assets/pp_demo_video.png')

# Where Can You Use It (Hardwood Flooring, Subfloor Removal)
pp_use_hardwood = ref.crop((760, 460, 860, 510))
pp_use_subfloor = ref.crop((870, 460, 975, 510))
pp_use_hardwood.save('d:/Guster website/assets/pp_use_hardwood.png')
pp_use_subfloor.save('d:/Guster website/assets/pp_use_subfloor.png')

print("All template crops extracted successfully!")
