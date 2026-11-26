from PIL import Image

ref = Image.open(r'C:/Users/snssystem/.gemini/antigravity/brain/d6d27d04-dc04-42a9-8403-4152ed35be52/.user_uploaded/media_1795270655135_e698dc95.jpg')
w, h = ref.size

# Let's crop:
# 1. Header & Hero Banner (top 0 to 140)
b1 = ref.crop((0, 0, w, 140))
b1.save('d:/Guster website/assets/ref_banner.png')

# 2. What are you trying to do? section (140 to 280)
b2 = ref.crop((0, 140, w, 280))
b2.save('d:/Guster website/assets/ref_what_doing.png')

# 3. Featured Products & Middle sections (280 to 500)
b3 = ref.crop((0, 280, w, 500))
b3.save('d:/Guster website/assets/ref_middle.png')

# 4. Lower sections (500 to 1024)
b4 = ref.crop((0, 500, w, h))
b4.save('d:/Guster website/assets/ref_lower.png')

print("Cropped reference sections saved.")
