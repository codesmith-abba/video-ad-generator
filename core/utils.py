from PIL import Image, ImageFont, ImageDraw
import numpy as np

def load_font(size=50):
    return ImageFont.truetype("assets/fonts/HappySwirly-KVB7l.ttf", size)


def blank_frame(width, height, color="black"):
    img = Image.new("RGB", (width, height), color)
    return img

def draw_centered_text(draw, text, y, font, color, width):
    
    bbox = draw.textbbox((0,0), text, font=font)
    text_width = bbox[2] - bbox[0]

    x = (width - text_width) // 2

    draw.text((x, y), text, fill=color, font=font)

def to_array(img):
    return np.array(img)
