"""Draw the cat-on-keyboard entry picture with the standard library only.

Writes a 1024x768 PNG to /output/entry.png (falling back to ./entry.png)
and prints entry.txt. No third-party packages: the PNG encoder and the
shape rasterizer below are plain zlib/struct/math.
"""
import math
import struct
import zlib
from pathlib import Path

W, H = 1024, 768
pixels = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        pixels[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(y0, 0), min(y1, H)):
        row = y * W * 3
        for x in range(max(x0, 0), min(x1, W)):
            i = row + x * 3
            pixels[i:i + 3] = bytes(rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb)


def triangle(p1, p2, p3, rgb):
    xs = [p1[0], p2[0], p3[0]]
    ys = [p1[1], p2[1], p3[1]]
    area = (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p3[0] - p1[0]) * (p2[1] - p1[1])
    if area == 0:
        return
    for y in range(min(ys), max(ys) + 1):
        for x in range(min(xs), max(xs) + 1):
            a = ((x - p1[0]) * (p3[1] - p1[1]) - (p3[0] - p1[0]) * (y - p1[1])) / area
            b = ((p2[0] - p1[0]) * (y - p1[1]) - (x - p1[0]) * (p2[1] - p1[1])) / area
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, rgb)


# Tiny 5x7 bitmap font for the speech bubble and terminal text.
FONT = {
    'A': [0x7E, 0x11, 0x11, 0x11, 0x7E], 'B': [0x7F, 0x49, 0x49, 0x49, 0x36],
    'C': [0x3E, 0x41, 0x41, 0x41, 0x22], 'D': [0x7F, 0x41, 0x41, 0x22, 0x1C],
    'E': [0x7F, 0x49, 0x49, 0x49, 0x41], 'F': [0x7F, 0x48, 0x48, 0x48, 0x40],
    'G': [0x3E, 0x41, 0x49, 0x49, 0x7A], 'H': [0x7F, 0x08, 0x08, 0x08, 0x7F],
    'I': [0x00, 0x41, 0x7F, 0x41, 0x00], 'K': [0x7F, 0x08, 0x14, 0x22, 0x41],
    'L': [0x7F, 0x01, 0x01, 0x01, 0x01], 'M': [0x7F, 0x20, 0x10, 0x20, 0x7F],
    'N': [0x7F, 0x10, 0x08, 0x04, 0x7F], 'O': [0x3E, 0x41, 0x41, 0x41, 0x3E],
    'P': [0x7F, 0x48, 0x48, 0x48, 0x30], 'Q': [0x3E, 0x41, 0x51, 0x21, 0x5E],
    'R': [0x7F, 0x48, 0x4C, 0x4A, 0x31], 'S': [0x26, 0x49, 0x49, 0x49, 0x32],
    'T': [0x40, 0x40, 0x7F, 0x40, 0x40], 'U': [0x7E, 0x01, 0x01, 0x01, 0x7E],
    'V': [0x7C, 0x02, 0x01, 0x02, 0x7C], 'W': [0x7F, 0x02, 0x04, 0x02, 0x7F],
    'Y': [0x70, 0x08, 0x07, 0x08, 0x70], 'Z': [0x61, 0x51, 0x49, 0x45, 0x43],
    '1': [0x00, 0x42, 0x7F, 0x40, 0x00], '?': [0x20, 0x40, 0x4D, 0x48, 0x30],
    '.': [0x00, 0x00, 0x01, 0x00, 0x00], ';': [0x00, 0x00, 0x15, 0x00, 0x00],
    '>': [0x41, 0x22, 0x14, 0x08, 0x00], ' ': [0, 0, 0, 0, 0],
}


def text(x, y, s, scale, rgb):
    for ch in s.upper():
        glyph = FONT.get(ch, FONT[' '])
        for col, bits in enumerate(glyph):
            for row in range(7):
                if bits & (1 << (6 - row)):
                    rect(x + col * scale, y + row * scale,
                         x + (col + 1) * scale, y + (row + 1) * scale, rgb)
        x += 6 * scale


def draw():
    rect(0, 0, W, H, (250, 240, 220))                      # warm wall
    rect(640, 40, 985, 235, (30, 35, 45))                  # terminal
    text(665, 60, '> DELETE PROD?', 4, (120, 255, 170))
    text(665, 110, 'ASDF;;;; QWERTY', 4, (255, 210, 90))
    text(665, 160, 'ZZZZZ 11111111', 4, (200, 210, 220))
    rect(90, 445, 934, 705, (25, 25, 30))                  # keyboard
    for r in range(3):
        for c in range(12):
            x, y = 120 + c * 64, 472 + r * 54
            rect(x, y, x + 50, y + 38, (55, 58, 68))
    rect(280, 638, 744, 682, (90, 95, 110))                # spacebar
    ellipse(512, 430, 265, 140, (242, 145, 55))            # sprawled body
    for x in range(330, 720, 70):                          # stripes
        for t in range(90):
            put(x - t // 4, 330 + t, (200, 100, 30))
            put(x - t // 4 + 1, 330 + t, (200, 100, 30))
    triangle((385, 190), (420, 70), (490, 155), (248, 160, 70))   # ears
    triangle((639, 190), (604, 70), (534, 155), (248, 160, 70))
    triangle((408, 170), (426, 105), (465, 150), (255, 190, 190))
    triangle((616, 170), (598, 105), (559, 150), (255, 190, 190))
    ellipse(512, 270, 150, 140, (248, 160, 70))            # head
    for cx in (452, 572):                                  # huge innocent eyes
        ellipse(cx, 255, 48, 50, (255, 255, 255))
        ellipse(cx, 268, 20, 28, (20, 20, 20))
        ellipse(cx - 6, 255, 7, 8, (255, 255, 255))
    triangle((498, 322), (526, 322), (512, 340), (220, 90, 110))  # nose
    for s in (-1, 1):                                      # whiskers
        for i in range(3):
            for t in range(120):
                put(512 + s * (80 + t), 315 + i * 18 - t // 8, (90, 70, 50))
    ellipse(512, 645, 72, 48, (248, 160, 70))              # paw on spacebar
    for x in (478, 512, 546):
        rect(x, 622, x + 4, 662, (60, 35, 20))
    ellipse(765, 335, 62, 78, (248, 160, 70))              # raised 'stop' paw
    for x in (735, 765, 795):
        rect(x, 285, x + 4, 340, (60, 35, 20))
    ellipse(765, 382, 24, 20, (255, 190, 190))             # paw pad
    rect(30, 30, 490, 150, (255, 255, 255))                # speech bubble
    triangle((360, 150), (425, 150), (400, 205), (255, 255, 255))
    text(52, 52, 'I HAVE NEVER SEEN', 5, (20, 20, 20))
    text(52, 98, 'THIS KEYBOARD BEFORE.', 5, (20, 20, 20))


def png_bytes():
    raw = b''.join(b'\x00' + bytes(pixels[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body))

    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
            + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))


if __name__ == '__main__':
    draw()
    out = Path('/output/entry.png')
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(png_bytes())
    except OSError:
        Path('entry.png').write_bytes(png_bytes())
    print(Path('entry.txt').read_text())
