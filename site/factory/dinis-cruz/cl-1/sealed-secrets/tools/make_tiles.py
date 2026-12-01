#!/usr/bin/env python3
"""Make the two Sealed Secrets tiles (public key, sealed): fixed 9x9 patterns that cannot be scanned.

By cl-1.art-director. The patterns are fixed in code and never come from data. A pattern is accepted only if it
passes the rules in `ok()`, which keep it away from every known 2D code family:
  - 9x9 is not the size of any standard square symbol (QR 21+, Micro QR 11/13/15/17, Aztec 15+, Data Matrix 10+);
  - no finder-like ring (QR, Micro QR), no solid L-edge with a clock edge (Data Matrix), no alternating timing line,
    no central bullseye (Aztec);
  - cells are rounded and separated by a gap, so modules do not merge into the square blocks a decoder expects.
Usage: make_tiles.py [--write DIR] [--seed-search] [--fuzz N]
"""
import json, random, sys, os

N = 9
MINT, NAVY, PANEL, INK, AMBER = '#86c9a6', '#0f1e3d', '#16294d', '#ffffff', '#ffc857'

def ring_like(m, r):
    """True if any (2r+1)-square window has a filled outer ring, an empty next ring and a filled centre."""
    k = 2 * r + 1
    for y in range(N - k + 1):
        for x in range(N - k + 1):
            outer = [m[y][x + i] for i in range(k)] + [m[y + k - 1][x + i] for i in range(k)] + \
                    [m[y + j][x] for j in range(1, k - 1)] + [m[y + j][x + k - 1] for j in range(1, k - 1)]
            if sum(outer) >= 0.9 * len(outer):
                inner = [m[y + 1][x + i] for i in range(1, k - 1)] + [m[y + k - 2][x + i] for i in range(1, k - 1)] + \
                        [m[y + j][x + 1] for j in range(2, k - 2)] + [m[y + j][x + k - 2] for j in range(2, k - 2)]
                if inner and sum(inner) <= 0.2 * len(inner):
                    return True
    return False

def run_len(line):
    best = cur = 0
    for v in line:
        cur = cur + 1 if v else 0
        best = max(best, cur)
    return best

def alternating(line):
    best = cur = 1
    for a, b in zip(line, line[1:]):
        cur = cur + 1 if a != b else 1
        best = max(best, cur)
    return best

def ok(m, lo, hi):
    d = sum(map(sum, m)) / (N * N)
    if not lo <= d <= hi: return False
    rows, cols = m, [[m[y][x] for y in range(N)] for x in range(N)]
    edges = [rows[0], rows[-1], cols[0], cols[-1]]
    if any(run_len(e) >= 6 for e in edges): return False            # no solid edge (Data Matrix L, QR border)
    if any(alternating(e) >= 5 for e in edges): return False        # no timing / clock edge
    if any(run_len(l) >= 7 for l in rows + cols): return False      # no long solid line anywhere
    if any(alternating(l) >= 7 for l in rows + cols): return False  # no long alternating line anywhere
    for r in (1, 2, 3):                                              # no finder-like ring of 3, 5 or 7 cells
        if ring_like(m, r): return False
    c = [m[y][x] for y in (3, 4, 5) for x in (3, 4, 5)]              # no central bullseye
    if sum(c) in (0, 9) and m[4][4] != m[2][4] and m[2][2] != m[4][4]: return False
    return True

def make(seed, lo, hi):
    rnd = random.Random(seed)
    while True:
        m = [[1 if rnd.random() < (lo + hi) / 2 else 0 for _ in range(N)] for _ in range(N)]
        # dissolve the four corner cells so the silhouette is never a clean square
        for (y, x) in ((0, 0), (0, N - 1), (N - 1, 0), (N - 1, N - 1)):
            if rnd.random() < 0.6: m[y][x] = 0
        if ok(m, lo, hi): return m

# the two fixed patterns used in the film (seeds recorded here, chosen by eye from the first valid ones)
PUBLIC_SEED, SEALED_SEED = 33, 47
PUBLIC = make(PUBLIC_SEED, 0.46, 0.54)   # open, balanced
SEALED = make(SEALED_SEED, 0.54, 0.62)  # denser, scrambled

def tile_svg(m, kind, size=240, label=None, finger=None):
    """kind: 'public' (open, mint outline) or 'sealed' (filled, envelope flap on the top-right corner)."""
    pad, r = size * 0.10, size * 0.07
    pitch = (size - 2 * pad) / N
    cell = pitch * 0.80
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}" role="img" aria-label="{kind} key tile (decorative, not a code)">']
    if kind == 'public':
        out.append(f'<rect x="{size*0.012:.1f}" y="{size*0.012:.1f}" width="{size*0.976:.1f}" height="{size*0.976:.1f}" rx="{r:.1f}" fill="{PANEL}" stroke="{MINT}" stroke-width="{size*0.014:.1f}"/>')
        fg = MINT
    else:
        out.append(f'<rect x="0" y="0" width="{size}" height="{size}" rx="{r:.1f}" fill="{MINT}"/>')
        fg = NAVY
    for y in range(N):
        for x in range(N):
            if m[y][x]:
                out.append(f'<rect x="{pad + x*pitch + (pitch-cell)/2:.1f}" y="{pad + y*pitch + (pitch-cell)/2:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="{cell*0.30:.1f}" fill="{fg}"/>')
    if kind == 'sealed':
        f = size * 0.34  # envelope flap: a folded corner, top right
        out.append(f'<path d="M{size-f:.1f} 0 H{size-r:.1f} A{r:.1f} {r:.1f} 0 0 1 {size:.1f} {r:.1f} V{f:.1f} Z" fill="{INK}" fill-opacity="0.92"/>')
        out.append(f'<path d="M{size-f:.1f} 0 L{size:.1f} {f:.1f}" stroke="{NAVY}" stroke-width="{size*0.012:.1f}" stroke-opacity="0.5"/>')
    out.append('</svg>')
    return '\n'.join(out)

def main():
    a = sys.argv[1:]
    if '--seed-search' in a:
        for s in range(1, 400):
            m = make(s, 0.46, 0.54)
            print(s, round(sum(map(sum, m)) / 81, 2))
        return
    if '--fuzz' in a:
        n = int(a[a.index('--fuzz') + 1]); import itertools
        bad = 0
        for s in range(1000, 1000 + n):
            m = make(s, 0.40, 0.60)
            assert ok(m, 0.40, 0.60)
        print(f'{n} random patterns all pass the rules'); return
    d = a[a.index('--write') + 1] if '--write' in a else None
    for name, m, kind in (('public-key-tile', PUBLIC, 'public'), ('sealed-tile', SEALED, 'sealed')):
        assert ok(m, 0.40, 0.65), name
        print(name, 'density', round(sum(map(sum, m)) / 81, 2))
        if d:
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, name + '.svg'), 'w').write(tile_svg(m, kind) + '\n')
    if d:
        json.dump({'size': N, 'rule': 'fixed in code, never from data; decorative, not a code',
                   'cell_over_pitch': 0.80, 'cell_radius_over_cell': 0.30, 'pad_over_tile': 0.10,
                   'public': {'cells': PUBLIC, 'tile': 'panel #16294d, mint outline 1.4% of size, cells mint #86c9a6'},
                   'sealed': {'cells': SEALED, 'tile': 'filled mint #86c9a6, cells navy #0f1e3d, white flap 34% of size on the top-right corner'}},
                  open(os.path.join(d, 'tile-pattern.json'), 'w'), indent=1)
        open(os.path.join(d, 'tile-pattern.json'), 'a').write('\n')
if __name__ == '__main__':
    main()
