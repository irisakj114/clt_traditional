# -*- coding: utf-8 -*-
"""
生成 CLT（123456 数字标注版）指导语界面图片 instruct_image_CLT.png。

与 index.html / clt_traditional.html 中的指导语界面保持一致：
  · 白底 + 4 面板试次序列示意图 + 中文指导语文本
  · 第 4 面板的数字 1–6 绘制在对应色块【中央】（不是色块上方）
  · 数字按底色亮度自动取黑/白字并加反色描边，保证在纯黑/纯白色块上也可读

运行：python gen_instruct_CLT.py
输出：脚本同目录下的 instruct_image_CLT.png
字体：优先微软雅黑（msyh.ttc / msyhbd.ttc），缺失时回退黑体（simhei.ttf）
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "instruct_image_CLT.png")
FONTS = r"C:\Windows\Fonts"

W, H = 1240, 780
BG = "#ffffff"
PANEL_BG = "#999999"
TEXT = "#111111"


def font(fname, size):
    path = os.path.join(FONTS, fname)
    if not os.path.exists(path):
        path = os.path.join(FONTS, "simhei.ttf")
    return ImageFont.truetype(path, size)


f_title = font("msyhbd.ttc", 30)
f_body = font("msyh.ttc", 23)
f_bold = font("msyhbd.ttc", 23)
f_panel = font("msyh.ttc", 21)
f_digit = font("arialbd.ttf", 26)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------- 标题 ----------
d.text((W / 2, 34), "欢迎参加本次实验！", font=f_title, fill=TEXT, anchor="mm")

# ---------- 4 面板示意图 ----------
PANEL_Y = 78
PANEL_W = PANEL_H = 270
SCALE = 1.8                      # 原 SVG 面板 150px → 270px
PANEL_X = [40, 340, 640, 940]

# 记忆阵列 6 色块（无数字）；探测阵列第 1 块变为橙色
MEM = [(28, 18, "#000000"), (98, 18, "#ff0000"), (50, 62, "#00ff00"),
       (82, 65, "#ffffff"), (22, 100, "#0000ff"), (95, 95, "#ffff00")]
PROBE = [(28, 18, "#ff8000", "1"), (98, 18, "#ff0000", "2"),
         (50, 62, "#00ff00", "3"), (82, 65, "#ffffff", "4"),
         (22, 100, "#0000ff", "5"), (95, 95, "#ffff00", "6")]
SQ = 20 * SCALE                 # 色块边长 36px


def draw_square(panel_x, x, y, color, digit=None):
    x0 = panel_x + x * SCALE
    y0 = PANEL_Y + y * SCALE
    x1, y1 = x0 + SQ, y0 + SQ
    d.rectangle([x0, y0, x1, y1], fill=color, outline="#444444", width=1)
    if digit is not None:
        r, g, b = Image.new("RGB", (1, 1), color).getpixel((0, 0))
        lum = 0.299 * r + 0.587 * g + 0.114 * b
        dark = lum < 140
        fg = "#ffffff" if dark else "#000000"
        stroke = "#000000" if dark else "#ffffff"
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), digit, font=f_digit, fill=fg,
               anchor="mm", stroke_width=2, stroke_fill=stroke)


def panel(idx, label):
    px = PANEL_X[idx]
    d.rectangle([px, PANEL_Y, px + PANEL_W, PANEL_Y + PANEL_H], fill=PANEL_BG)
    d.text((px + PANEL_W / 2, PANEL_Y + PANEL_H + 24), label,
           font=f_panel, fill=TEXT, anchor="mm")


# Panel 1: 注视点 500ms
panel(0, "500ms")
d.ellipse([PANEL_X[0] + 135 - 5, PANEL_Y + 135 - 5,
           PANEL_X[0] + 135 + 5, PANEL_Y + 135 + 5], fill="#000000")

# Panel 2: 学习阵列 250ms
panel(1, "250ms")
d.ellipse([PANEL_X[1] + 135 - 5, PANEL_Y + 135 - 5,
           PANEL_X[1] + 135 + 5, PANEL_Y + 135 + 5], fill="#000000")
for x, y, c in MEM:
    draw_square(PANEL_X[1], x, y, c)

# Panel 3: 保留间隔 1000ms
panel(2, "1000ms")
d.ellipse([PANEL_X[2] + 135 - 5, PANEL_Y + 135 - 5,
           PANEL_X[2] + 135 + 5, PANEL_Y + 135 + 5], fill="#000000")

# Panel 4: 测试阵列（数字 1–6 在色块中央）
panel(3, "4 秒内按数字键")
d.ellipse([PANEL_X[3] + 135 - 5, PANEL_Y + 135 - 5,
           PANEL_X[3] + 135 + 5, PANEL_Y + 135 + 5], fill="#000000")
for x, y, c, ch in PROBE:
    draw_square(PANEL_X[3], x, y, c, ch)

# ---------- 中文指导语文本 ----------
LINES = [
    ("记忆阶段您将会看到【4/6个色块】出现在以注视点为中心、半径与原始版本一致的圆周位置", False),
    ("请集中注意力记住所有色块的颜色和位置", False),
    ("", False),
    ("请判断探测阶段出现的色块哪一个【颜色】或【位置】发生了变化", False),
    ("注意观察该色块【中央的数字】并按下对应的【数字键盘】", False),
    ("数字123456将【完全随机】出现，请将左手放在123，右手放在456", False),
    ("请在 4 秒内做出反应，超时将视为未作答", False),
    ("", False),
    ("请仔细阅读指导语，理解后按【SPACE】键【开始练习】", True),
]
y = 430
for text, bold in LINES:
    if text:
        d.text((40, y), text, font=f_bold if bold else f_body, fill=TEXT, anchor="lm")
    y += 38

img.save(OUT, "PNG")
print("saved:", OUT, img.size)
