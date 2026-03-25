# import numpy as np
# from PIL import Image, ImageDraw, ImageFont
# import imageio

# paths = [
#     "data/SMarket ads3.png",
#     "data/Screen Shot 2026-03-12 at 04.49.12.png",
#     "data/Screen Shot 2026-03-12 at 04.49.01.png"
# ]

# images = [Image.open(p).convert("RGB") for p in paths]

# width, height = 1080, 1920
# fps = 30

# def prepare(img):
#     img = img.copy()
#     img.thumbnail((width, height))
#     canvas = Image.new("RGB", (width, height), (10,20,40))
#     x = (width - img.width)//2
#     y = (height - img.height)//2
#     canvas.paste(img, (x,y))
#     return canvas

# images = [prepare(i) for i in images]

# try:
#     font_big = ImageFont.truetype("DejaVuSans-Bold.ttf", 200)
#     font_mid = ImageFont.truetype("DejaVuSans-Bold.ttf", 100)
# except:
#     font_big = ImageFont.load_default()
#     font_mid = ImageFont.load_default()

# scenes = [
#     ("SMarket", 3, None),
#     ("Fashion marketplace\nfor tailors & designers", 4, images[0]),
#     ("Buy • Sell • Deliver\nAll in one app", 5, images[1]),
#     ("Part of the StitchAI ecosystem", 4, images[2]),
#     ("BETA LAUNCH\nAPRIL 11", 4, None),
# ]

# frames = []

# for text, duration, img in scenes:
#     for f in range(duration*fps):
#         frame = img.copy() if img else Image.new("RGB",(width,height),(10,20,40))
#         draw = ImageDraw.Draw(frame)
#         lines = text.split("\n")
#         font = font_big if len(lines)<=2 else font_mid
#         total_h = sum(draw.textbbox((0,0),l,font=font)[3] for l in lines) + (len(lines)-1)*20
#         y = height - total_h - 200
#         for line in lines:
#             bbox = draw.textbbox((0,0),line,font=font)
#             tw = bbox[2]-bbox[0]
#             x = (width-tw)//2
#             draw.text((x,y),line,fill=(230,170,70),font=font)
#             y += (bbox[3]-bbox[1]) + 20
#         frames.append(np.array(frame))

# output="output/smarket_launch_video.mp4"
# imageio.mimsave(output, frames, fps=fps)

# print(output)

from core.video_builder import VideoBuilder
from core.scenes import scene_intro
from core.utils import blank_frame, load_font, draw_centered_text
from config import WIDTH, HEIGHT, FPS, VIDEO_DURATION
from PIL import Image, ImageDraw, ImageFont

builder = VideoBuilder(FPS)

product = {
    "name": "Premium Sneakers",
    "price": "₦30,000",
    "shop": "Abba Shoes"
}


font_title = load_font(90)
font_price = load_font(80)
font_shop = load_font(50)

total_frames = FPS * VIDEO_DURATION

for i in range(total_frames):

    img = blank_frame(WIDTH, HEIGHT, '#0A0A0A')

    draw = ImageDraw.Draw(img)

    # Product Name (top)
    draw_centered_text(
        draw,
        product['name'],
        500,
        font_title,
        'white',
        WIDTH
    )

    # Price (middle)
    draw_centered_text(
        draw,
        product['price'],
        900,
        font_price,
        '#FFD700',
        WIDTH
    )

    # Shop Name (bottom)
    draw_centered_text(
        draw,
        product["shop"],
        1200,
        font_shop,
        'gray',
        WIDTH
    )

    builder.add_frame(img)

builder.export("outputs/videos/output_day2.mp4")

