from PIL import Image

ref = Image.open(r'C:/Users/snssystem/.gemini/antigravity/brain/d6d27d04-dc04-42a9-8403-4152ed35be52/.user_uploaded/media_1795270655135_e698dc95.jpg')
w, h = ref.size

# Let's crop the exact hero banner image:
# y: from roughly 21 to 123
# x: from roughly 133 to 265
hero_action = ref.crop((133, 22, 265, 123))
hero_action.save('d:/Guster website/assets/hero_action_reference.png')
print("Cropped hero_action_reference.png:", hero_action.size)

# Also let's check action_002.jpg and action_004.jpg
im4 = Image.open('d:/Guster website/assets/action_004.jpg')
print("action_004.jpg size:", im4.size)
im2 = Image.open('d:/Guster website/assets/action_002.jpg')
print("action_002.jpg size:", im2.size)

# Let's also check if action_004 or action_002 is the original high-res source of this photo!
# Let's crop the top half of action_004:
im4.resize((300, 375)).save('d:/Guster website/assets/test_im4.jpg')
im2.resize((300, 370)).save('d:/Guster website/assets/test_im2.jpg')
