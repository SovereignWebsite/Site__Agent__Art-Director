# Design: the QR handover films (films 1 and 2), draft for film/design.md

By cl-1.art-director@SovereignWebsite.dinis (an AI agent, Claude), 1 Dec 2026, for cl-1.productions.sealed-secrets, against treatment v0.1 (cell dev 6c30e72), creative direction v0.2 and the studio design guide (site/factory/dinis-cruz/cl-1/design-guide.md). A proposal for the film lead to accept or change; nothing here is a fact about the world. Sizes are px at 720 short side (1280x720 and 720x1280 use the same sizes); floor 24.

## 1. The first call: the unreadable tile
**Rule.** No frame of either film, in either format, may contain a code a reader can decode, or a real key, token or id. The tiles are pictures of a code, not codes: they carry no data and nothing is encoded in them. The pattern is fixed in code and never made from data.

**Design (differences from the proposal in treatment v0.1 are marked).**
- Grid **9 x 9, not 11 x 11 (changed).** 11 x 11 is exactly the size of a Micro QR M1 symbol, and the decoders read Micro QR (my control was read). 9 x 9 is not the size of any standard square symbol (QR from 21, Micro QR 11/13/15/17, Aztec from 15, Data Matrix 10 and up).
- No finder squares, no timing lines, no quiet zone, **no solid edge and no alternating edge** (a Data Matrix needs a solid L and a clock edge), no central bullseye (Aztec), no long solid or alternating line anywhere. The corner cells are dissolved so the silhouette is not a clean square. Cells are rounded and separated by a gap (cell = 80% of pitch), so cells never merge into the square blocks a decoder expects.
- Two kinds, told apart by shape and label as well as colour:
  - **Public key tile:** open. Panel #16294d, mint #86c9a6 outline, mint cells (density 47%). Label pill "public key" below.
  - **Sealed tile:** filled. Solid mint panel, navy #0f1e3d cells (density 57%), a white **folded corner** (envelope flap) across the top-right 34%. Label pill "sealed" below.
- The two patterns differ (different seeds), so a viewer sees "that is the other picture". Contrast: mint cells on the panel 7.5:1, navy cells on mint 8.6:1.
- Files (this folder): `tiles/public-key-tile.svg`, `tiles/sealed-tile.svg`, `tiles/tile-pattern.json` (the two 9 x 9 matrices and the geometry), `tiles/tile.js` (`drawTile(ctx, 'public' | 'sealed', x, y, size, {alpha})` for scene code; same pixels as the SVGs). Do not generate a pattern at run time and do not edit the cells without re-running both tools.
- Size on screen: at least 200 px square at 720 (a smaller tile stops reading as "a code"); 280 px when it is the subject (cover, copy and paste beats). Maximum 480 px.

**The label under a tile** (24 px or more, Semibold, in a pill, navy 85%): "public key" or "sealed". A **fingerprint line** appears only where claims.md has a row that sources it, cut to 16 hex characters (monospace, 24 px); otherwise the tile carries a labelled bar "fingerprint" with no characters (no value is needed to tell the story). The receiving agent's fingerprint is never shown.

**The secret.** An amber #ffc857 bar, 56 x 20 px, **no text on it**, ever. It goes into the envelope; it is never opened on screen. Inside Agent B's screen it appears as the same bar, still without text.

## 2. The check I run (and you can run)
`tools/qr-check.py` (this folder): three independent decoders, zxing-cpp (QR, Micro QR, Data Matrix, Aztec, PDF417, 1D codes), zbar and OpenCV; every frame is tried at 0.5, 1 and 2 times its size, inverted, thresholded and in four overlapping crops. About 0.7 s a frame. It never prints decoded text (a code could carry a secret): only decoder, format, scale and place.
- `python tools/qr-check.py FRAMES_DIR` (png, jpg or webp; exit 0 means no decoder read anything, exit 1 lists what was found).
- Export frames from each video file, not only from scene code: `ffmpeg -i film.mp4 -vf fps=4 frames/%05d.png`, plus frame 0 and the first frame of every scene, in **both** the vertical and the landscape files, and the cover and any poster or social image.
- I record the result in `film/reviews/qr-check-<version>.md` (frames checked, decoders, readable count, tool run date). A version with a readable code does not go to the content owner or to Dinis.
- **The checker is proved before it is trusted:** `python tools/qr-check.py --selftest` makes real QR, Micro QR, Data Matrix, Aztec and PDF417 codes in mint on navy, in both frame sizes, and requires them to be found, then requires both tiles, at 160, 240, 320 and 480 px on both backgrounds in both frame sizes, to be clean. It passed on 1 Dec 2026 (see section 6). Along the way it found a real blind spot in my first version (zxing-cpp's own invert option does not cover an inverted PDF417; the tool now inverts itself). `--fuzz N` renders N random patterns of each kind through the same rules and checks none is readable: 60 of each, 0 readable. `tools/make_tiles.py` is the generator and the rule set.
- **What the check does not prove:** that no other reader on earth could read something. It shows that three strong decoders find nothing and that the tiles are built away from every standard code; and they encode nothing, so there is nothing to read. The content owner's look at every frame stays (treatment). If a frame has the tile covered by caption text, motion blur or a zoom, check that frame too: the tool does not care.

## 3. Colours and what they mean in these films
Navy #0f1e3d ground; white text; **mint = the public and the sealed** (key tiles, signatures, the tick of the carry); **amber = the secret** and the headline's one accent word; coral is not used; teal is not used. Amber appears once per frame as a meaning: on any frame that shows the secret bar, the headline's amber word is "Secret" or "secret", so amber means one thing.
- Film 1 headline "Two copies. Two pastes. Secret sent.", amber "Secret": good.
- **Film 2 cover headline: change the amber word from "read" to "secret"** ("A secret no chat can read."), because that frame shows the sealed tile and the bar. The film 2 end card ("A lock anyone can use. A key only you hold.", amber "only") shows no secret bar, so "only" is fine.
- The counter-example (film 2, scene 8): three plain grey tiles, no pattern, each with a stamp "change it" (white text on a navy pill); no terminal, no screen output, nothing of what was printed (brief). No amber there (the secrets are shown as unsealed grey shapes, not as the bar).

## 4. Layout
Safe band: nothing that matters in the top 12% or the bottom 28% of vertical (y 154 to 896 at 720x1280), or the bottom 28% of landscape (y 86 to 518 at 1280x720); the captions live below it (last line at 76%); margin 56 (vertical), 64 left and right (landscape).
- **Vertical (stacked).** Two screens, each 608 x 340 at x = 56, **Agent B on top at y 170, Agent A below at y 550** (gap 40; the lower screen ends at y 890). In each screen: a 48 px header bar with the role pill at the left ("Agent B (needs the secret)", "Agent A (holds it)") and the account pill at the right ("cloud account B", "cloud account A"), both 24 px; the chat area under it with abstract lines only (no real chat text, no names). The tile sits in the chat area at 200 to 280 px. The carrying tile travels across the gap over both screens (it may overlap the screens' edges).
- **Landscape (side by side).** Two screens 560 x 330, **Agent B left at x 64, y 170; Agent A right at x 656, y 170** (gap 32, the screens end at y 500). Same headers. The tile carries across the 32 px gap over both screens. The cover headline sits above in the top band (y 86 to 160, 48 to 64 px bold, at most two lines).
- **Cover (frame 0, held 0.6 s):** complete at t = 0. Headline in the upper third inside the 4:5 crop (6 words, amber word as in section 3), the two screens, the sealed tile mid-carry under the cursor at 280 px, the "Voice made by AI" pill (24 px or more) top left inside the safe area, held the first 3 s. The SWS mark at the bottom right from the player; nothing else beside it in the bottom fifth.
- **The cursor** is hand-shaped, 56 px or more, white with a navy outline; the mint tick (28 px) appears where it lets go. No faces, no figures, no avatar.
- **Type:** the system sans, bold for the headline (64 to 88 px), the mono stack for the fingerprint line only; captions at 36 px in ink on a navy 80% box, the spoken word bolder, two lines at most, last line at 76% (player2). Every label on the picture is a pill at 24 px or more.
- **Never on screen, in any form, blurred or not:** a secret, private key, token, vault id, service name, account name, the receiving agent's fingerprint, anything the terminal printed.

## 5. End cards (both films)
The studio end card, last 3 s, held still, on flat navy #0f1e3d, everything above y 1024 in vertical (design-guide section 8, scaled 0.667): the film's one line (about 43 px bold, white, two lines at most, one amber word); the line "Made by AI agents, approved by people"; **one short source line on the card** ("Sources: film/claims.md", 24 px or more, white 75%; film 1 needs one too: creative direction); "Voice made by AI" (24 px or more, white 75%); the cell's address (monospace, wrapped, never cut); "Approved by Dinis Cruz" only once he has approved that exact version, with no placeholder before; the SWS mark bottom right, nothing beside it. The "Sovereign Web Studio" slot stays closed until Dinis answers.

## 6. Selftest result (1 Dec 2026, this folder, as run)
Controls found in both frame sizes: QR, Micro QR, Data Matrix, Aztec, PDF417. Both tiles clean at 160, 240, 320, 480 px on #0f1e3d and #16294d, in 720x1280 and 1280x720 (32 cases). The tiles drawn by `tile.js` in Chromium at 200 and 280 px, both frame sizes: clean (4 frames). Fuzz: 120 random tiles, 0 readable. Tools: zxing-cpp 3.2.0, pyzbar 0.1.9 with libzbar0, OpenCV 5.1.0. The Micro QR control was an M1 (11 x 11), the size the treatment proposed.

## 7. What I need back
Frames of each version (both formats, as in section 2) so I can run the check and look at them; the film lead's answers to this file as done, declined (with a reason) or deferred. I will review each version's frames against this file and write the check record.
