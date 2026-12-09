"""확장프로그램 아이콘(16/32/48/128px PNG) 생성 스크립트. 외부 의존성 없음.

사용법: python3 tools/make_icons.py [출력폴더]   (기본: 프로젝트의 icons/)
"""
import math, struct, sys, zlib, os

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "icons")
GREEN = (3, 199, 90)
WHITE = (255, 255, 255)

# 좌표계: 0~1 정규화
def seg_dist(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)

def in_rrect(x, y, r=0.22):
    cx = min(max(x, r), 1 - r); cy = min(max(y, r), 1 - r)
    return 0 <= x <= 1 and 0 <= y <= 1 and math.hypot(x - cx, y - cy) <= r

CHART = [(0.16, 0.70), (0.34, 0.50), (0.48, 0.60), (0.66, 0.36)]
LENS_C, LENS_R = (0.62, 0.40), 0.17
HANDLE = ((0.74, 0.52), (0.86, 0.66))

def color_at(x, y, simple):
    if not in_rrect(x, y):
        return None
    w = 0.075 if simple else 0.06
    for a, b in zip(CHART, CHART[1:]):
        if seg_dist(x, y, *a, *b) <= w / 2:
            return WHITE
    if simple:
        # 16px: 화살촉만
        if seg_dist(x, y, 0.66, 0.36, 0.84, 0.20) <= w / 2:
            return WHITE
        if x <= 0.86 and y >= 0.18 and (0.86 - x) + (y - 0.18) <= 0.24 and x >= 0.62 and y <= 0.42:
            return WHITE
        return GREEN
    d = math.hypot(x - LENS_C[0], y - LENS_C[1])
    if abs(d - LENS_R) <= 0.035:
        return WHITE
    if seg_dist(x, y, *HANDLE[0], *HANDLE[1]) <= 0.045:
        return WHITE
    return GREEN

def render(size):
    ss = 6
    simple = size <= 16
    rows = []
    for py in range(size):
        row = bytearray([0])
        for px in range(size):
            acc = [0, 0, 0, 0]
            for sy in range(ss):
                for sx in range(ss):
                    c = color_at((px + (sx + .5) / ss) / size, (py + (sy + .5) / ss) / size, simple)
                    if c:
                        acc[0] += c[0]; acc[1] += c[1]; acc[2] += c[2]; acc[3] += 1
            n = acc[3]
            row += bytes([acc[0] // n, acc[1] // n, acc[2] // n, 255 * n // (ss * ss)] if n else [0, 0, 0, 0])
        rows.append(bytes(row))
    raw = b"".join(rows)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)) \
        + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    with open(os.path.join(OUT, f"icon{size}.png"), "wb") as f:
        f.write(png)

os.makedirs(OUT, exist_ok=True)
for s in (16, 32, 48, 128):
    render(s)
print("ok")
