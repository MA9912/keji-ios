# -*- coding: utf-8 -*-
"""在 macOS 构建机上生成 1024x1024 的「课迹」App 图标（无透明通道）。"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "Keji", "Assets.xcassets", "AppIcon.appiconset", "icon-1024.png")
S = 1024
img = Image.new("RGB", (S, S), (75, 107, 255))
d = ImageDraw.Draw(img)

# 背景装饰圆
d.ellipse([-160, -220, 520, 460], fill=(93, 124, 255))
d.ellipse([560, 600, 1240, 1280], fill=(58, 88, 232))
d.ellipse([710, 150, 860, 300], fill=(248, 198, 107))
d.ellipse([150, 760, 260, 870], fill=(37, 184, 154))

# 白色圆角卡片
card = [192, 192, 832, 832]
d.rounded_rectangle(card, radius=132, fill=(255, 255, 255))

# 卡片左上角三色小圆点（模拟课程列表）
for i, c in enumerate([(75, 107, 255), (37, 184, 154), (255, 147, 103)]):
    d.ellipse([252 + i * 54, 250, 252 + i * 54 + 34, 284], fill=c)

# 中央「课」字
font_candidates = [
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/Supplemental/Songti.ttc",
]
font = None
for fp in font_candidates:
    if os.path.exists(fp):
        try:
            font = ImageFont.truetype(fp, 430, index=0)
            break
        except Exception:
            try:
                font = ImageFont.truetype(fp, 430)
                break
            except Exception:
                pass
if font is None:
    font = ImageFont.load_default()

text = "课"
bbox = d.textbbox((0, 0), text, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
tx = (S - tw) / 2 - bbox[0]
ty = (S - th) / 2 - bbox[1] + 44
d.text((tx, ty), text, font=font, fill=(75, 107, 255))

# 底部进度条
d.rounded_rectangle([292, 696, 600, 726], radius=15, fill=(232, 237, 255))
d.rounded_rectangle([292, 696, 522, 726], radius=15, fill=(37, 184, 154))
d.ellipse([640, 692, 678, 730], fill=(75, 107, 255))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG")
print("icon generated:", OUT, os.path.getsize(OUT))
