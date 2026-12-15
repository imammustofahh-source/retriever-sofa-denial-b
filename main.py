"""Editorial cartoon: a golden retriever calmly denying the exploded cushion."""
import math
import os
import random

from PIL import Image, ImageDraw

W = H = 1024
INK = (62, 42, 32)
WALL = (246, 231, 205)
FLOOR = (196, 145, 102)
SOFA = (47, 111, 115)
SOFA_DARK = (35, 86, 92)
SOFA_LIGHT = (74, 138, 141)
GOLD = (232, 169, 66)
GOLD_DARK = (196, 124, 38)
CREAM = (255, 244, 214)
FLUFF = (255, 252, 246)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    os.makedirs("./output", exist_ok=True)
    return "./output"


def rr(d, box, radius, fill, outline=INK, width=7):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def fluff_ball(d, cx, cy, r):
    for dx, dy, rr_ in [(-0.55, 0.1, 0.62), (0.5, 0.15, 0.66), (0, -0.45, 0.7), (0, 0.35, 0.72)]:
        d.ellipse([cx + dx * r - rr_ * r, cy + dy * r - rr_ * r,
                   cx + dx * r + rr_ * r, cy + dy * r + rr_ * r],
                  fill=FLUFF, outline=(205, 190, 168), width=3)


def main():
    rng = random.Random(307)
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)

    # Wall, picture frame, floor
    d.rectangle([0, 760, W, H], fill=FLOOR)
    for x in range(-100, W, 170):
        d.line([x, 1024, x + 220, 760], fill=(172, 122, 82), width=5)
    rr(d, [72, 70, 292, 268], 12, (255, 250, 238), width=8)
    d.ellipse([150, 105, 215, 170], fill=(244, 190, 74), outline=INK, width=5)
    d.polygon([(92, 248), (165, 175), (225, 248)], fill=(122, 166, 130), outline=INK)
    d.polygon([(180, 248), (245, 185), (278, 248)], fill=(94, 143, 112), outline=INK)
    rr(d, [748, 82, 944, 238], 12, (255, 250, 238), width=8)
    d.text((782, 128), "GOOD\nBOY", fill=INK)
    # enlarge the framed words with bold strokes
    for ox in range(3):
        d.text((782 + ox, 128), "GOOD\nBOY", fill=INK)

    # Sofa back and arms
    rr(d, [92, 330, 932, 700], 70, SOFA, width=9)
    rr(d, [118, 356, 430, 610], 48, SOFA_LIGHT, width=6)
    rr(d, [594, 356, 906, 610], 48, SOFA_LIGHT, width=6)
    rr(d, [62, 520, 230, 820], 62, SOFA_DARK, width=9)
    rr(d, [794, 520, 962, 820], 62, SOFA_DARK, width=9)
    # Seat cushions: left/right intact, centre destroyed
    rr(d, [205, 610, 445, 790], 42, SOFA_LIGHT, width=7)
    rr(d, [579, 610, 819, 790], 42, SOFA_LIGHT, width=7)
    # Torn centre cushion: jagged dark crater
    crater = [(420, 640), (470, 600), (512, 650), (558, 598), (606, 645),
              (640, 720), (600, 792), (512, 812), (428, 790), (390, 715)]
    d.polygon(crater, fill=(92, 62, 48), outline=INK)
    d.line(crater + [crater[0]], fill=INK, width=8, joint="curve")
    # Burst seams radiating from crater
    for ang in range(0, 360, 30):
        x1 = 512 + 105 * math.cos(math.radians(ang))
        y1 = 700 + 72 * math.sin(math.radians(ang))
        x2 = 512 + 205 * math.cos(math.radians(ang))
        y2 = 700 + 135 * math.sin(math.radians(ang))
        d.line([x1, y1, x2, y2], fill=FLUFF, width=10)
    # Sofa legs
    d.rectangle([150, 815, 190, 900], fill=INK)
    d.rectangle([834, 815, 874, 900], fill=INK)

    # Fluff explosion behind dog: airborne + on sofa/floor
    for _ in range(95):
        cx = rng.gauss(512, 285)
        cy = rng.gauss(590, 235)
        cx = max(35, min(989, cx)); cy = max(45, min(965, cy))
        fluff_ball(d, cx, cy, rng.randint(16, 46))
    for _ in range(45):
        fluff_ball(d, rng.randint(40, 984), rng.randint(800, 985), rng.randint(18, 52))

    # Redraw right frame over stray fluff: a paw print, the accused's portrait
    rr(d, [748, 82, 944, 238], 12, (255, 250, 238), width=8)
    d.ellipse([812, 158, 880, 212], fill=GOLD_DARK, outline=INK, width=5)
    for px, py in [(788, 128), (828, 108), (868, 108), (900, 132)]:
        d.ellipse([px - 17, py - 22, px + 17, py + 22], fill=GOLD_DARK, outline=INK, width=5)

    # Tail wagging innocently, behind body: tapered feather shape
    tail = [(630, 715), (720, 620), (812, 560), (852, 598), (800, 675), (700, 768), (648, 762)]
    d.polygon(tail, fill=GOLD, outline=INK)
    d.line(tail + [tail[0]], fill=INK, width=7, joint="curve")
    d.line([(690, 700), (800, 605)], fill=GOLD_DARK, width=8)

    # Dog body planted proudly in the crater
    d.ellipse([355, 545, 670, 850], fill=GOLD, outline=INK, width=9)
    d.ellipse([425, 630, 600, 845], fill=CREAM, outline=INK, width=6)
    # Front legs and paws, one paw pinning a fluff ball
    rr(d, [408, 720, 482, 880], 34, GOLD, width=8)
    rr(d, [543, 720, 617, 880], 34, GOLD, width=8)
    d.ellipse([392, 845, 505, 910], fill=CREAM, outline=INK, width=8)
    d.ellipse([525, 845, 638, 910], fill=CREAM, outline=INK, width=8)
    for x in (430, 462, 563, 595):
        d.line([x, 862, x, 892], fill=INK, width=5)

    # Ears
    d.polygon([(405, 300), (300, 360), (330, 575), (435, 520)], fill=GOLD_DARK, outline=INK)
    d.line([(405, 300), (300, 360), (330, 575), (435, 520), (405, 300)], fill=INK, width=8, joint="curve")
    d.polygon([(620, 300), (725, 360), (695, 575), (590, 520)], fill=GOLD_DARK, outline=INK)
    d.line([(620, 300), (725, 360), (695, 575), (590, 520), (620, 300)], fill=INK, width=8, joint="curve")

    # Head: big, centred, calm denial
    d.ellipse([365, 245, 660, 600], fill=GOLD, outline=INK, width=9)
    d.ellipse([435, 430, 592, 585], fill=CREAM, outline=INK, width=6)
    # Innocent side-glance eyes
    for cx in (455, 572):
        d.ellipse([cx - 34, 365, cx + 34, 438], fill=(255, 255, 255), outline=INK, width=6)
        d.ellipse([cx + 2, 388, cx + 30, 424], fill=INK)  # pupils glancing right
        d.ellipse([cx + 17, 392, cx + 26, 403], fill=(255, 255, 255))
    # Raised innocent brows
    d.arc([415, 318, 498, 378], 200, 335, fill=INK, width=9)
    d.arc([530, 318, 613, 378], 205, 340, fill=INK, width=9)
    # Nose and flat, unbothered mouth
    d.rounded_rectangle([472, 452, 555, 508], radius=26, fill=(52, 36, 34), outline=INK, width=6)
    d.ellipse([492, 462, 522, 480], fill=(130, 105, 100))
    d.line([513, 508, 513, 532], fill=INK, width=7)
    d.line([472, 540, 554, 540], fill=INK, width=8)
    # Cheek blush of innocence
    d.ellipse([392, 452, 448, 492], fill=(242, 150, 110))
    d.ellipse([578, 452, 634, 492], fill=(242, 150, 110))

    # Halo, slightly crooked
    d.ellipse([420, 168, 605, 228], outline=(245, 190, 45), width=16)
    d.ellipse([420, 168, 605, 228], outline=(255, 225, 120), width=6)

    # Fluff evidence on head, ear and paw
    fluff_ball(d, 430, 262, 34)
    fluff_ball(d, 640, 420, 30)
    fluff_ball(d, 575, 875, 36)
    fluff_ball(d, 350, 805, 44)
    fluff_ball(d, 700, 800, 48)
    # A cushion scrap hanging from one ear
    d.polygon([(330, 520), (392, 545), (360, 625), (312, 580)], fill=SOFA_LIGHT, outline=INK)
    d.line([(330, 520), (392, 545), (360, 625), (312, 580), (330, 520)], fill=INK, width=6, joint="curve")

    path = os.path.join(output_dir(), "entry.png")
    img.save(path, format="PNG")
    print(path)
    print(img.size)


if __name__ == "__main__":
    main()
