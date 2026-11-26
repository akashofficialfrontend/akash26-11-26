import os
from PIL import Image

# Let's save quick downscaled views of action_002, 004, 005, 003, video_thumb_hq
for name in ['action_002', 'action_004', 'action_005', 'action_003', 'video_thumb_hq']:
    im = Image.open(f'd:/Guster website/assets/{name}.jpg' if name != 'video_thumb_hq' else f'd:/Guster website/assets/{name}.jpg')
    print(name, "Aspect ratio:", im.width / im.height)
