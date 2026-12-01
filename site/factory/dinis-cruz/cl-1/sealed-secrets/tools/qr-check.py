#!/usr/bin/env python3
"""Check exported frames for a readable 2D code. Must find nothing.

By cl-1.art-director. Usage:
  qr-check.py FRAME_OR_DIR [...]      exit 0 if no decoder finds a code in any frame; exit 1 and list what was found
  qr-check.py --selftest              prove the checker itself works (it must find real codes, and none in the tiles)
  qr-check.py --fuzz N                render N random valid tiles of each kind; none may be readable
Three independent decoders: zxing-cpp (QR, Micro QR, Data Matrix, Aztec, PDF417, 1D codes), zbar, OpenCV QR.
Each frame is tried at several scales, inverted, thresholded and in overlapping crops.
It NEVER prints decoded text (a code could carry a secret): only the decoder, format, scale and place.
Needs: pip install zxing-cpp pyzbar opencv-python-headless pillow numpy ; apt install libzbar0 (+ cairosvg, qrcode, segno for --selftest)
"""
import sys, os, glob
import numpy as np
from PIL import Image
import cv2, zxingcpp
from pyzbar import pyzbar

SCALES = (0.5, 1.0, 2.0)

def quads(g):
    h, w = g.shape
    ch, cw = (h * 3) // 5, (w * 3) // 5          # four overlapping crops, so a small code is not lost in a big frame
    for y in (0, h - ch):
        for x in (0, w - cw):
            yield (x, y), g[y:y + ch, x:x + cw]

def dec_zxing(img):
    return [r.format.name for r in zxingcpp.read_barcodes(img, try_rotate=True, try_downscale=True, try_invert=True)]

def dec_zbar(img):
    return [s.type for s in pyzbar.decode(img)]

def dec_cv(img):
    try:
        ok, _info, _pts, _straight = cv2.QRCodeDetector().detectAndDecodeMulti(img)
    except cv2.error:
        return []
    return ['QRCODE(opencv)'] if ok else []

def otsu(g):
    return cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

def check_image(path_or_array):
    """Returns a list of hits (dicts). Empty list = no decoder read anything."""
    im = Image.open(path_or_array).convert('RGB') if isinstance(path_or_array, str) else path_or_array
    g0 = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
    found = []
    def hit(dec, fmts, scale, variant, region, at):
        for f in fmts:
            found.append(dict(decoder=dec, format=f, scale=scale, variant=variant, region=region, at=(int(at[0] / scale), int(at[1] / scale))))
    for scale in SCALES:
        g = g0 if scale == 1 else cv2.resize(g0, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC)
        regions = [('full', (0, 0), g)]
        if scale >= 1: regions += [('crop', at, c) for at, c in quads(g)]
        for rname, at, c in regions:
            c = np.ascontiguousarray(c)
            for vname, v in (('gray', c), ('inverted', 255 - c), ('otsu', otsu(c))):   # zxing's own try_invert misses an inverted PDF417,
                hit('zxing-cpp', dec_zxing(v), scale, vname, rname, at)                # and our frames are light on dark: invert ourselves
            for vname, v in (('gray', c), ('inverted', 255 - c), ('otsu', otsu(c))):
                hit('zbar', dec_zbar(v), scale, vname, rname, at)
            if rname == 'full':
                for vname, v in (('gray', c), ('inverted', 255 - c)):
                    hit('opencv', dec_cv(v), scale, vname, rname, at)
    return found

def frames(args):
    for a in args:
        if os.path.isdir(a):
            for p in sorted(glob.glob(os.path.join(a, '**', '*'), recursive=True)):
                if p.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.bmp')): yield p
        else:
            yield a

def run(args):
    bad, n = 0, 0
    for p in frames(args):
        n += 1
        f = check_image(p)
        if f:
            bad += 1
            kinds = sorted({(x['decoder'], x['format']) for x in f})
            print(f'FOUND  {p}: {len(f)} hit(s); {kinds}; first at {f[0]["at"]} scale {f[0]["scale"]} ({f[0]["variant"]}, {f[0]["region"]})')
        else:
            print(f'clean  {p}')
    print(f'{n} frame(s) checked, {bad} with a readable code')
    return 1 if bad else 0

# ---------------------------------------------------------------- self-test
def selftest():
    import io, qrcode, segno, cairosvg
    here = os.path.dirname(os.path.abspath(__file__)); tiles = os.path.join(here, '..', 'tiles')
    NAVY, MINT = (0x0f, 0x1e, 0x3d), (0x86, 0xc9, 0xa6)
    def frame(w, h):
        return Image.new('RGB', (w, h), NAVY)
    def tint(img, fg=MINT, bg=NAVY):
        g = np.array(img.convert('L')) < 128
        a = np.zeros(g.shape + (3,), 'uint8'); a[:] = bg; a[g] = fg
        return Image.fromarray(a)
    def place(fr, tile, xy):
        fr = fr.copy(); fr.paste(tile, xy); return fr
    # positive controls: the checker must catch real codes in our colours, at the size the tile will be on screen
    controls = {}
    q = qrcode.QRCode(border=4, box_size=8); q.add_data('control-not-a-secret'); q.make(fit=True)
    controls['QR'] = tint(q.make_image().convert('RGB'))
    mq = segno.make('1234', micro=True); b = io.BytesIO(); mq.save(b, kind='png', scale=16, border=4); controls['MicroQR'] = tint(Image.open(b).convert('RGB'))
    for name, fmt in (('DataMatrix', zxingcpp.BarcodeFormat.DataMatrix), ('Aztec', zxingcpp.BarcodeFormat.Aztec), ('PDF417', zxingcpp.BarcodeFormat.PDF417)):
        bc = zxingcpp.create_barcode('control-not-a-secret', fmt)
        controls[name] = tint(Image.fromarray(bc.to_image(scale=8, add_quiet_zones=True)).convert('RGB'))
    ok = True
    print('-- positive controls (each must be FOUND, mint on navy, in a 720x1280 frame and a 1280x720 frame)')
    for name, im in controls.items():
        im = im.resize((260, int(260 * im.height / im.width)), Image.NEAREST) if name != 'PDF417' else im.resize((600, int(600 * im.height / im.width)), Image.NEAREST)
        for fw, fh in ((720, 1280), (1280, 720)):
            hit = check_image(place(frame(fw, fh), im, ((fw - im.width) // 2, (fh - im.height) // 2)))
            fmts = sorted({h['format'] for h in hit})
            print(f'  {name:11} {fw}x{fh}: {"found " + str(fmts) if hit else "NOT FOUND  <-- checker is blind to this family"}')
            ok &= bool(hit)
    print('-- the film tiles (each must be clean) at several sizes, both frames, with and without a chat-window backdrop')
    for t in ('public-key-tile', 'sealed-tile'):
        for size in (160, 240, 320, 480):
            png = Image.open(io.BytesIO(cairosvg.svg2png(url=os.path.join(tiles, t + '.svg'), output_width=size))).convert('RGBA')
            for fw, fh in ((720, 1280), (1280, 720)):
                for bg in (NAVY, (0x16, 0x29, 0x4d)):
                    fr = Image.new('RGB', (fw, fh), bg); fr.paste(png, ((fw - size) // 2, (fh - size) // 2), png)
                    hit = check_image(fr)
                    if hit: ok = False
                    print(f'  {t:16} {size:3}px {fw}x{fh} bg {"%02x%02x%02x" % bg}: {"FOUND " + str(sorted({h["format"] for h in hit})) if hit else "clean"}')
    print('SELFTEST', 'PASSED' if ok else 'FAILED')
    return 0 if ok else 1

def fuzz(n):
    """Render n random valid patterns of each kind and check none is readable: shows the construction rule is safe, not just the two chosen patterns."""
    import io, cairosvg
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import make_tiles as mt
    bad = 0
    for i in range(n):
        for kind, lo, hi in (('public', 0.46, 0.54), ('sealed', 0.54, 0.62)):
            m = mt.make(5000 + i, lo, hi)
            png = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=mt.tile_svg(m, kind).encode(), output_width=300))).convert('RGBA')
            fr = Image.new('RGB', (720, 720), (0x0f, 0x1e, 0x3d)); fr.paste(png, (210, 210), png)
            if check_image(fr): bad += 1; print('FOUND in seed', 5000 + i, kind)
    print(f'{2 * n} random tiles checked, {bad} readable'); return 1 if bad else 0

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); sys.exit(2)
    sys.exit(selftest() if a[0] == '--selftest' else fuzz(int(a[1])) if a[0] == '--fuzz' else run(a))
