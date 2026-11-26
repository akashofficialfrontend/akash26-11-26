from PIL import Image

ref = Image.open(r'C:/Users/snssystem/.gemini/antigravity/brain/d6d27d04-dc04-42a9-8403-4152ed35be52/.user_uploaded/media_1795270655135_e698dc95.jpg')
w, h = ref.size

# Let's inspect the hero banner image on the right:
# In the hero banner (y: ~30 to 125, x: ~130 to 266)
hero_banner_crop = ref.crop((130, 20, 266, 125))
hero_banner_crop.save('d:/Guster website/assets/ref_hero_action_full.png')
print("Hero banner crop size:", hero_banner_crop.size)

# Let's inspect "What are you trying to do?" section:
# y is roughly 160 to 275
# It has 3 columns:
# Col 1: x: 18 to 95
# Col 2: x: 97 to 175
# Col 3: x: 177 to 255
# Row 1: y: 175 to 220
# Row 2: y: 222 to 268

c1 = ref.crop((18, 175, 95, 220)) # Flooring
c2 = ref.crop((97, 175, 175, 220)) # Decking
c3 = ref.crop((177, 175, 255, 220)) # Drywall
c4 = ref.crop((18, 222, 95, 268)) # Staples
c5 = ref.crop((97, 222, 175, 268)) # Protect floors
c6 = ref.crop((177, 222, 255, 268)) # Protect concrete

c1.save('d:/Guster website/assets/card1_ref.png')
c2.save('d:/Guster website/assets/card2_ref.png')
c3.save('d:/Guster website/assets/card3_ref.png')
c4.save('d:/Guster website/assets/card4_ref.png')
c5.save('d:/Guster website/assets/card5_ref.png')
c6.save('d:/Guster website/assets/card6_ref.png')

print("All card references saved!")
