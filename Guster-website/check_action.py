from PIL import Image

# Let's check what action_002, 004, 005, 003 show
# Let's resize and print small info
im2 = Image.open('d:/Guster website/assets/action_002.jpg')
im4 = Image.open('d:/Guster website/assets/action_004.jpg')
im5 = Image.open('d:/Guster website/assets/action_005.jpg')
im3 = Image.open('d:/Guster website/assets/action_003.jpg')
im_v = Image.open('d:/Guster website/assets/video_thumb_hq.jpg')

print("im2 size:", im2.size)
print("im4 size:", im4.size)
print("im5 size:", im5.size)
print("im3 size:", im3.size)
print("im_v size:", im_v.size)
