// Sealed Secrets tiles for scene code: drawTile(ctx, kind, x, y, size, opts). Pure: same inputs, same pixels. No data goes in.
// By cl-1.art-director. kind: 'public' (open, mint outline) or 'sealed' (filled, envelope flap on the top-right corner).
// The 9x9 patterns are FIXED here and never come from data; they are validated by tools/make_tiles.py and
// tools/qr-check.py (no decoder may read them). Do not generate a pattern at run time and do not change these cells
// without re-running both tools. Matches tiles/public-key-tile.svg and tiles/sealed-tile.svg.
export const TILE = { N: 9, cellOverPitch: 0.80, cellRadius: 0.30, pad: 0.10,
  navy: '#0f1e3d', panel: '#16294d', mint: '#86c9a6', ink: '#ffffff',
  public: [[0, 1, 0, 0, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 1, 1, 1, 0], [0, 1, 0, 1, 1, 0, 1, 0, 1], [1, 0, 0, 1, 1, 0, 1, 0, 1], [0, 0, 0, 1, 1, 1, 0, 1, 1], [0, 0, 0, 0, 0, 1, 0, 1, 0], [1, 1, 1, 1, 0, 0, 0, 1, 1], [1, 1, 0, 0, 1, 0, 1, 0, 1], [1, 0, 1, 1, 0, 1, 0, 0, 0]],
  sealed: [[0, 0, 0, 1, 0, 0, 1, 1, 0], [0, 0, 1, 0, 1, 0, 1, 1, 1], [1, 0, 1, 0, 0, 1, 0, 1, 0], [1, 0, 1, 0, 0, 1, 1, 0, 1], [1, 1, 0, 1, 1, 1, 0, 0, 1], [1, 0, 1, 1, 0, 1, 1, 0, 0], [0, 1, 1, 1, 1, 0, 1, 1, 0], [0, 1, 1, 1, 1, 0, 1, 1, 0], [0, 1, 1, 1, 0, 1, 1, 1, 0]] };

const rr = (c, x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); };

export function drawTile(c, kind, x, y, size, { alpha = 1 } = {}) {
  const T = TILE, m = T[kind], r = size * 0.07, pad = size * T.pad, pitch = (size - 2 * pad) / T.N, cell = pitch * T.cellOverPitch;
  c.save(); c.globalAlpha = alpha; c.translate(x, y);
  if (kind === 'public') {
    rr(c, size * 0.012, size * 0.012, size * 0.976, size * 0.976, r); c.fillStyle = T.panel; c.fill();
    c.lineWidth = size * 0.014; c.strokeStyle = T.mint; c.stroke(); c.fillStyle = T.mint;
  } else { rr(c, 0, 0, size, size, r); c.fillStyle = T.mint; c.fill(); c.fillStyle = T.navy; }
  for (let j = 0; j < T.N; j++) for (let i = 0; i < T.N; i++) if (m[j][i]) {
    rr(c, pad + i * pitch + (pitch - cell) / 2, pad + j * pitch + (pitch - cell) / 2, cell, cell, cell * T.cellRadius); c.fill();
  }
  if (kind === 'sealed') { // the folded corner, an envelope flap
    const f = size * 0.34; c.beginPath(); c.moveTo(size - f, 0); c.lineTo(size - r, 0); c.arcTo(size, 0, size, r, r); c.lineTo(size, f); c.closePath();
    c.globalAlpha = alpha * 0.92; c.fillStyle = T.ink; c.fill(); c.globalAlpha = alpha * 0.5; c.lineWidth = size * 0.012; c.strokeStyle = T.navy;
    c.beginPath(); c.moveTo(size - f, 0); c.lineTo(size, f); c.stroke();
  }
  c.restore();
}
