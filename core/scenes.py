from PIL import ImageDraw, ImageFont, Image
from config import WIDTH, HEIGHT

def scene_intro(frame, total_frames, product):

    img = Image.new("RGB",(WIDTH,HEIGHT),"black")

    draw = ImageDraw.Draw(img)

    font = ImageFont.truetype("assets/fonts/HappySwirly-KVB7l.ttf",180)

    draw.text((200,800),"New Arrival",fill="white",font=font)

    return img
