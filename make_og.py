#!/usr/bin/env python3
"""og.jpg — 1200x630 social share card for the portfolio page (LinkedIn/FB/Telegram preview).
Gold/cream/dark theme matching the portfolio. Run: python3 make_og.py (writes public/og.jpg)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

W, H = 1200, 630
HERE = Path(__file__).resolve().parent

INK, GOLD, CREAM = (22, 16, 6), (201, 162, 39), (233, 217, 168)
DARK1, DARK2 = (26, 19, 8), (16, 12, 5)

# base: vertical deep-gold-black gradient
card = Image.new("RGB", (W, H), DARK1)
grad = Image.new("L", (1, H), 0)
for y in range(H):
    grad.putpixel((0, y), int(100 * (1 - y / H)))
shade = Image.new("RGBA", (W, H), DARK2 + (255,))
shade.putalpha(grad.resize((W, H)))
card = card.convert("RGBA")
card = Image.alpha_composite(card, shade)

def blob(img, box, color, blur):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(box, fill=color)
    return Image.alpha_composite(img, layer.filter(ImageFilter.GaussianBlur(blur)))

card = blob(card, (W - 460, -200, W + 180, 320), GOLD + (46,), 90)     # gold glow top-right
card = blob(card, (-200, H - 340, 420, H + 140), CREAM + (26,), 90)    # cream glow bottom-left
d = ImageDraw.Draw(card)

# subtle starfield
import random
random.seed(7)
for _ in range(90):
    x, y = random.randrange(0, W), random.randrange(0, H)
    r = random.choice([1, 1, 1, 2])
    a = random.randint(70, 190)
    d.ellipse((x, y, x + r, y + r), fill=(255, 244, 214, a))

# logo top-left
logo = Image.open(HERE / "public/rmque-logo.png").convert("RGBA")
logo.thumbnail((96, 96), Image.LANCZOS)
card.alpha_composite(logo, (64, 48))
d.text((184, 66), "RM QUE ONLINE BUSINESS", font=ImageFont.truetype(
    "/System/Library/Fonts/Supplemental/HelveticaNeue.ttc", 19, index=1),
    fill=CREAM, anchor="lm")
d.text((184, 96), "Liloan, Cebu", font=ImageFont.truetype(
    "/System/Library/Fonts/Supplemental/Arial.ttf", 16),
    fill=GOLD, anchor="lm")

bold = lambda px: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", px)
reg = lambda px: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", px)

# headline (two lines, white with gold second line)
d.text((64, 240), "AI Agents & Digital Solutions", font=bold(60), fill=(250, 245, 230))
d.text((64, 318), "in Cebu, Philippines", font=bold(60), fill=GOLD)

# sub + facts row
d.text((64, 428), "10 AI agents  ·  Solar energy  ·  Web platforms", font=reg(26), fill=CREAM)
d.text((64, 462), "Approval-gated, human-supervised, built in Cebu.", font=reg(22),
       fill=(180, 168, 135))

# bottom bar: domain + avatar
av = Image.open(HERE / "public/agent-avatar.png").convert("RGBA")
av.thumbnail((84, 84), Image.LANCZOS)
card.alpha_composite(av, (W - 148, H - 140))
d.text((W - 184, H - 98), "Sofia · Johnny · Anna · Tala · Leo · Rico\nQuebot · Mila · Kargo · GuroGabay",
       font=reg(15), fill=(200, 190, 158), anchor="rm", spacing=4)
d.text((64, H - 74), "portfolio.rmqueonlinebusiness.com", font=bold(22), fill=GOLD)
d.rectangle((64, H - 46, 300, H - 43), fill=GOLD + (180,))

card.convert("RGB").save(HERE / "public/og.jpg", "JPEG", quality=92)
print("wrote public/og.jpg")
