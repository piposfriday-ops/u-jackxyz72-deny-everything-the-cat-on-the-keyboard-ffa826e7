import os, struct, zlib, math

W = H = 1024
px = bytearray(W * H * 3)
CAPTION = "IT WASN'T ME!"

def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, c)

def tri(a, b, d, c):
    minx, maxx = min(a[0], b[0], d[0]), max(a[0], b[0], d[0])
    miny, maxy = min(a[1], b[1], d[1]), max(a[1], b[1], d[1])
    den = (b[1] - d[1]) * (a[0] - d[0]) + (d[0] - b[0]) * (a[1] - d[1])
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            w1 = ((b[1] - d[1]) * (x - d[0]) + (d[0] - b[0]) * (y - d[1])) / den
            w2 = ((d[1] - a[1]) * (x - d[0]) + (a[0] - d[0]) * (y - d[1])) / den
            if w1 >= 0 and w2 >= 0 and w1 + w2 <= 1:
                put(x, y, c)

def line(x0, y0, x1, y1, c, r=4):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        x = int(x0 + (x1 - x0) * i / steps)
        y = int(y0 + (y1 - y0) * i / steps)
        ellipse(x, y, r, r, c)

FONT = {
 'A':[14,17,17,31,17,17,17],'B':[30,17,17,30,17,17,30],'C':[14,17,16,16,16,17,14],
 'D':[30,17,17,17,17,17,30],'E':[31,16,16,30,16,16,31],'F':[31,16,16,30,16,16,16],
 'G':[14,17,16,23,17,17,15],'H':[17,17,17,31,17,17,17],'I':[14,4,4,4,4,4,14],
 'J':[7,2,2,2,2,18,12],'K':[17,18,20,24,20,18,17],'L':[16,16,16,16,16,16,31],
 'M':[17,27,21,21,17,17,17],'N':[17,25,21,19,17,17,17],'O':[14,17,17,17,17,17,14],
 'P':[30,17,17,30,16,16,16],'Q':[14,17,17,17,21,18,13],'R':[30,17,17,30,20,18,17],
 'S':[15,16,16,14,1,1,30],'T':[31,4,4,4,4,4,4],'U':[17,17,17,17,17,17,14],
 'V':[17,17,17,17,17,10,4],'W':[17,17,17,21,21,27,17],'X':[17,10,4,4,4,10,17],
 'Y':[17,17,10,4,4,4,4],'Z':[31,1,2,4,8,16,31],' ':[0]*7,';':[0,4,4,0,4,4,8],
 '!':[4,4,4,4,4,0,4],"'":[4,4,8,0,0,0,0],
}
def text(s, x, y, scale, c):
    for ch in s.upper():
        glyph = FONT.get(ch, [0]*7)
        for row, bits in enumerate(glyph):
            for col in range(5):
                if bits & (16 >> col):
                    rect(x + col*scale, y + row*scale, x + (col+1)*scale, y + (row+1)*scale, c)
        x += 6 * scale

def draw():
    rect(0, 0, W, H, (24, 28, 52))                 # dark room
    rect(0, 760, W, H, (92, 58, 38))               # desk
    rect(92, 58, 932, 470, (12, 14, 24))           # monitor frame
    rect(122, 88, 902, 430, (38, 92, 110))         # glowing screen
    text("ASDKFJ;ALSKDJF;;;;", 150, 130, 6, (190, 255, 220))
    text("QWERTYUIOP ASDFGH", 150, 205, 6, (150, 230, 255))
    text("ZZZZZZZZZZZZZZZZ", 150, 280, 6, (255, 240, 170))
    text("SEND HELP NO WAIT", 150, 355, 5, (255, 180, 180))
    rect(470, 470, 554, 560, (12, 14, 24))         # monitor stand
    # tail curling up on the right
    for t in range(0, 101):
        a = t / 100 * math.pi * 1.15
        ellipse(int(800 + 95*math.sin(a)), int(760 - 230*t/100), 34, 34, (232, 126, 42))
    # keyboard the cat is sitting on
    rect(110, 800, 914, 985, (35, 38, 52))
    for r in range(3):
        for col in range(12):
            x = 140 + col * 64
            y = 825 + r * 52
            rect(x, y, x + 50, y + 38, (210, 216, 230) if (r+col) % 5 else (255, 205, 90))
    # cat body + head, big and thumbnail-readable
    ellipse(512, 745, 285, 215, (245, 145, 52))
    tri((300, 430), (360, 235), (470, 385), (245, 145, 52))   # left ear
    tri((724, 430), (664, 235), (554, 385), (245, 145, 52))   # right ear
    tri((330, 405), (362, 300), (430, 380), (255, 180, 180))
    tri((694, 405), (662, 300), (594, 380), (255, 180, 180))
    ellipse(512, 500, 255, 225, (250, 160, 64))               # head
    for dx in (-120, -40, 40, 120):                            # forehead stripes
        line(512+dx, 300, 512+dx, 365, (205, 105, 32), 9)
    ellipse(512, 610, 130, 95, (255, 226, 190))               # muzzle
    # huge innocent eyes, pupils glancing sideways away from the crime
    ellipse(405, 485, 72, 82, (255, 255, 255))
    ellipse(619, 485, 72, 82, (255, 255, 255))
    ellipse(438, 495, 34, 48, (35, 90, 60))
    ellipse(652, 495, 34, 48, (35, 90, 60))
    ellipse(448, 510, 17, 27, (10, 10, 14))
    ellipse(662, 510, 17, 27, (10, 10, 14))
    ellipse(432, 475, 11, 11, (255, 255, 255))
    ellipse(646, 475, 11, 11, (255, 255, 255))
    line(330, 390, 455, 360, (120, 60, 25), 8)                # raised brows
    line(694, 390, 569, 360, (120, 60, 25), 8)
    tri((488, 575), (536, 575), (512, 600), (230, 90, 110))   # nose
    ellipse(512, 640, 26, 18, (120, 50, 45))                  # tiny shocked mouth
    for dy in (-18, 8, 34):                                   # whiskers
        line(390, 590+dy, 205, 565+dy*2, (255, 245, 230), 4)
        line(634, 590+dy, 819, 565+dy*2, (255, 245, 230), 4)
    # one paw planted squarely on the keys, mid-crime
    ellipse(360, 855, 105, 62, (250, 160, 64))
    ellipse(665, 855, 105, 62, (250, 160, 64))
    for cx in (300, 360, 420, 605, 665, 725):
        line(cx, 825, cx, 880, (205, 105, 32), 5)
    # speech bubble denial
    ellipse(775, 120, 235, 88, (255, 255, 255))
    tri((650, 175), (590, 285), (725, 195), (255, 255, 255))
    text(CAPTION, 585, 96, 5, (25, 25, 35))

def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)

def main():
    draw()
    raw = b"".join(b"\x00" + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(png)

if __name__ == "__main__":
    main()
