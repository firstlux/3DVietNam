#!/usr/bin/env python3
"""Sinh lớp địa hình VN_RELIEF cho index.html.

Dữ liệu: AWS Terrain Tiles (định dạng Terrarium, zoom 8), miễn phí, nguồn gốc SRTM / GMTED / ETOPO1.
https://registry.opendata.aws/terrain-tiles/

Cách dùng:  python3 tools/build_relief.py   (cần numpy, Pillow, curl)
Kết quả: thay khối `const VN_RELIEF = ...` trong index.html.
"""
import base64, io, json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image

Z = 8
TILES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.tiles')
LON0, LON1, LAT0, LAT1 = 102.1, 109.6, 8.35, 23.45  # khung Việt Nam (trùng khung chiếu của bản đồ)
SHADE_WIDTH = 1100      # chiều rộng ảnh tô bóng (px)
GRID_WIDTH = 360        # chiều rộng lưới độ cao (ô)
STEP = 12.5             # mét cho mỗi bậc 8-bit
CONTRAST = 280          # độ đậm của bóng núi
EXAGGERATION = 2.5      # phóng đại độ dốc khi tô bóng


def tx(lon): return (lon + 180) / 360 * 2 ** Z
def ty(lat):
    r = math.radians(lat)
    return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** Z


def main():
    os.makedirs(TILES, exist_ok=True)
    X0, X1, Y0, Y1 = int(tx(LON0)), int(tx(LON1)), int(ty(LAT1)), int(ty(LAT0))
    for x in range(X0, X1 + 1):
        for y in range(Y0, Y1 + 1):
            f = os.path.join(TILES, f'{x}_{y}.png')
            if not os.path.exists(f):
                subprocess.run(['curl', '-sf', '-o', f,
                                f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png'], check=True)
    H, W = (Y1 - Y0 + 1) * 256, (X1 - X0 + 1) * 256
    E = np.zeros((H, W), np.float32)
    for x in range(X0, X1 + 1):
        for y in range(Y0, Y1 + 1):
            a = np.asarray(Image.open(os.path.join(TILES, f'{x}_{y}.png')).convert('RGB')).astype(np.float32)
            E[(y - Y0) * 256:(y - Y0 + 1) * 256, (x - X0) * 256:(x - X0 + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768

    px = lambda lon: (tx(lon) - X0) * 256
    py = lambda lat: (ty(lat) - Y0) * 256
    c = (round(px(LON0)), round(py(LAT1)), round(px(LON1)), round(py(LAT0)))
    E = E[c[1]:c[3], c[0]:c[2]]
    lon = lambda p: (p / 256 + X0) / 2 ** Z * 360 - 180
    def lat(p):
        n = math.pi - 2 * math.pi * (p / 256 + Y0) / 2 ** Z
        return math.degrees(math.atan(math.sinh(n)))

    # Tô bóng núi nhiều hướng (chủ đạo Tây Bắc), 128 = mặt phẳng
    land = E > 0
    Ep = np.maximum(E, 0)
    h, w = E.shape
    lats = np.array([lat(c[1] + i + 0.5) for i in range(h)])
    res = 156543.03 * np.cos(np.radians(lats)) / 2 ** Z
    dy, dx = np.gradient(Ep)
    dx, dy = dx / res[:, None], dy / res[:, None]
    alt = math.radians(40)
    slope = np.arctan(EXAGGERATION * np.hypot(dx, dy))
    asp = np.arctan2(dy, -dx)
    shade = np.zeros_like(Ep)
    for az, wt in [(315, 0.5), (270, 0.2), (0, 0.2), (225, 0.1)]:
        a = math.radians(360 - az + 90)
        shade += wt * (np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(a - asp))
    g = np.clip(128 + (shade - math.sin(alt)) * CONTRAST, 0, 255)
    g[~land] = 128

    im = Image.fromarray(g.astype('uint8')).resize((SHADE_WIDTH, round(SHADE_WIDTH * h / w)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=55, optimize=True, progressive=True)
    shade_b64 = base64.b64encode(b.getvalue()).decode()

    GH = round(GRID_WIDTH * h / w)
    ef = Image.fromarray(Ep.astype(np.float32), mode='F').resize((GRID_WIDTH, GH), Image.BOX)
    e = np.clip(np.round(np.asarray(ef) / STEP), 0, 255).astype('uint8')
    b = io.BytesIO(); Image.fromarray(e).save(b, 'PNG', optimize=True)
    elev_b64 = base64.b64encode(b.getvalue()).decode()

    data = {"bounds": {"west": lon(c[0]), "north": lat(c[1]), "east": lon(c[2]), "south": lat(c[3])},
            "metersPerStep": STEP, "gridSize": [GRID_WIDTH, GH],
            "shade": "data:image/jpeg;base64," + shade_b64, "elev": "data:image/png;base64," + elev_b64}
    line = "        const VN_RELIEF = " + json.dumps(data, separators=(',', ':')) + ";"

    html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')
    html = open(html_path, encoding='utf-8').read()
    html, n = re.subn(r'^        const VN_RELIEF = .*;$', lambda m: line, html, flags=re.M)
    if n != 1:
        sys.exit('Không tìm thấy khối VN_RELIEF trong index.html')
    open(html_path, 'w', encoding='utf-8').write(html)
    print(f'Đã cập nhật VN_RELIEF: bóng núi {len(shade_b64) // 1024} KB, lưới độ cao {len(elev_b64) // 1024} KB')


if __name__ == '__main__':
    main()
