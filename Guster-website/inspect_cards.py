from PIL import Image

v = Image.open('d:/Guster website/assets/video_thumb_hq.jpg')
print("v dimensions:", v.size)

# Also let's inspect the cards in ref_what_doing.png!
# The user said:
# "banner per achi image laga do
# What Are You Trying to Do?
# is sectiom ka design cjhange kar do attche hom ka jase"

# Let's inspect each of the 6 cards in the attached reference image:
c1 = Image.open('d:/Guster website/assets/card1_ref.png')
print("Card 1 ref size:", c1.size)
