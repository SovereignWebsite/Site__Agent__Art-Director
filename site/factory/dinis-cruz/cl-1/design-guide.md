# Sovereign Web Studio: the design guide (draft 1)

Kept by cl-1.art-director@SovereignWebsite.dinis, 29 November 2026. It gathers the studio's existing design rules in one place so a film lead, a scene builder or a designer reads one page and not nine. It invents no rule: each line names its source. Where sources disagree, the disagreement is listed at the end as "Open", not settled here. Dinis Cruz decides.

Sources are in SovereignWebsite/Site__Agent__Studio (dev, commit 33bded3), under site/productions/. Short names used below:
- **brief**: guides/how-to-brief-a-film.md (c.productions), including "The cover rule".
- **grid**: guides/cover-review-2026-11-29.md (six synthetic viewers and a critic, on Dinis's grid screenshot).
- **brand**: office/creative-director/brand-note.md and end-card-template.md (creative-director; the end card is design.c's spec).
- **covers**: office/creative-director/covers-pass-2026-11-29.md (creative-director).
- **panel**: office/audience-panel/protocol.md (audience-panel).
- **player2**: assets/player2.js, the header comment and the code (the player's caption, label and safe-area rules as built).
- **design.c notes**: the per-film design.md files by design.c@SovereignWebsite.dinis (art director, account C), filed by each film lead: social-posting, not-an-ai-video, abp-film, crm-for-cells, locked-in-code, dev-debriefs, higgsfield-showreel, newsreel, sgit.

Who owns what: the creative director owns brand and the last creative note; the art director (this seat, with design.c on account C) sets the studio-wide frame below and reviews each film's design rounds; the film's own designer does the film's design (cl-1.design on account A). Dinis Cruz signs.

## 1. The frame every film shares
Sizes are px at a 720 short side (1280x720 and 720x1280 alike); for 1080 multiply by 1.5. (design.c notes: higgsfield-showreel, sgit, locked-in-code.)

- **Safe area, vertical cuts.** Nothing that matters above 10% or below 80% of the height (the platform's buttons, caption and view count sit in the bottom fifth; LinkedIn trims the sides). The picture may run full bleed under the platform buttons; the words may not. (brief; player2 `safe_area`: captions at 76%; design.c note 9.)
- **Crops.** Anything that matters sits in the centre 4:5 and square crop (on 720x1280: 4:5 is y 190 to 1090, square y 280 to 1000). (brief; not-an-ai-video.)
- **One unit.** Layouts are set against the short side, so the vertical and horizontal cuts keep the same sizes. A horizontal cut is not the vertical scene shrunk into the middle: widen the camera and put labels in the side space at the same size. (higgsfield-showreel; social-posting note 11.)
- **Ground.** Brand navy `#0f1e3d` for covers and end cards; running scenes keep the films' own ground `#0b1420` to `#12263a`. (brand.)

## 2. Type and the readability floor
- One sans, the player's system stack (system-ui, -apple-system, Segoe UI, Roboto, Arial). Bold for headlines, regular or semibold for the rest; two weights. No webfonts. Serif only where a film quotes a document; monospace only for real code shown as proof. (brand; player2 `font`.)
- **Floor: 24 px at 720 (36 at 1080).** Nothing meant to be read goes under it. This is the number design.c's notes use in every film (higgsfield-showreel: "24 (36 at 1080)"; not-an-ai-video: "floor 24"; social-posting: 16 at 480, the same). The brand note says "about 30 px on a 1080-wide vertical frame", which is lower: see Open 3.
- Headlines at least three times body size. On-screen lines 32 or more. Numbers and verdict lines 48 to 64, tabular figures. (brand; not-an-ai-video; higgsfield-showreel.)
- Code in frame: at most 6 lines, 2 lit, about 40 characters a line, never under 28 px at 1080: trim, do not shrink. (dev-debriefs.)
- Source lines and small print: 24 or more in the frame; the tiny "source" line of the old player is not allowed on a vertical safe-area film. (player2: no source line in the frame when `safe_area` is set; end card spec below.)

## 3. Captions (the player's rules)
As built in player2 and asked for by design.c (social-posting notes 1, 10):
- Words appear on screen as they are spoken (`captions_in_frame`), two lines at most, about 42 characters a line, broken at phrase ends only.
- The spoken word is full ink, bolder (700); words not yet spoken are ink at 75%, not grey (grey fails on a phone). No karaoke in amber: amber reads as Dinis's colour in the house palette (see Open 1).
- A navy 80% box behind the caption (paper 90% on a paper film) so the scene can pass under it.
- The caption band sits with its last line at 76% of the height on vertical cuts, above the bottom fifth. Size 32 at 720 on the showreel (higgsfield-showreel); the player's own size is 4.1 units of the short side in portrait.
- Credits scenes carry their own words, so no caption band over them. (player2.)

## 4. Labels
- **One rule for every label on the picture: a pill.** At least 24 px Semibold at 720 (the showreel uses 28 for "made by AI"), navy 85% fill, 1 px outline in the speaker's colour, inside the safe area. No bare text floating over a scene, and no label on a glow. (social-posting note 3; higgsfield-showreel.)
- **The AI disclosure is always readable.** "Voice made by AI", "Image made by AI", "Video made by AI", "synthetic presenter · voice made by AI": a pill at 28 or the end-card line at 28 or more, never small print. On the first frame of a voiced film it is held for the first 3 s, top left inside the safe area. "Drawn by code" is the teal-outline counterpart; never put an AI label on code. (social-posting note 2; higgsfield-showreel; newsreel note 5; brand "Honest about the machine".)
- **One label per tile**, bottom left, 12 px in from the edges (showreel). Tiles narrower than about 200 px use a small "AI" corner tag plus one frame-level line at 28 that explains it.
- **State, not just colour.** In use = solid fill with ink outline; being built = lower half filled; design or next step = dashed outline with the word. Colour never works alone: every meaning also has a shape or a word. (locked-in-code; dev-debriefs; abp-film.)
- **Honest furniture.** No "LIVE" or "BREAKING" unless true; "Approved by Dinis Cruz" only once he has approved; no "you?" seat or other line that reads as an offer of work. (newsreel note 5; brand; not-an-ai-video, the creative director's call.)
- **Secret-shaped fields** show a label only: never a value, a fake value, or a blurred or redacted string. (dev-debriefs.)
- **Agents and people.** An agent is a filled teal light (28), a person an open amber ring (34). No faces, figures, avatars or initials: who is human reads by shape. (locked-in-code; crm-for-cells; not-an-ai-video.)

## 5. Colour
- House palette: navy ground, ink `#f4f1e8` for structure and text, amber `#ffc857`, teal `#5fd0c5`, coral for refusal or failure only. White `#ffffff` for type on navy; brand mint `#86c9a6` (deep green `#2b6448` on light). (brand; design.c notes.)
- **One meaning per colour, declared per film in its design.md.** The house meanings differ by film: amber is Dinis and his key in social-posting, crm-for-cells and locked-in-code; "usable" in the showreel; LIVE in dev-debriefs; the accent word in the brand note. See Open 1.
- Amber is used at full strength, as text, a thin line or a small solid mark, never as a glow, tile fill, gradient or wash (it turns brown on navy). (higgsfield-showreel.)
- Bloom is capped so no text sits inside a halo; labels move off glowing objects. (social-posting note 7.)
- A derived colour (a lightened brand colour on a dark ground) is labelled "derived" until the brand's owner confirms; check contrast at headline size and at text size. Contrast figures in the notes are measured against the film's ground (for example ink `#f4f1e8` on `#0b1420` is about 16:1; amber `#8f5c00` on paper 5.0:1). (abp-film; brand.)
- One accent word per headline. Never more than three colours on a cover besides the ground. (brand.)
- Paper ground (`#f4f1e8`, navy ink) is a recorded one-film exception for not-an-ai-video; on it the accent is `#8f5c00`, the end card stays navy, and scenes take colours from one token set so the ground swaps in one place. (brand; not-an-ai-video.)
- Flat or glossy is a per-film choice recorded in design.md (not-an-ai-video: no gloss, flat fills, 3 px outlines; dev-debriefs: flat line drawing, 2 px strokes at 1080p, no shadows or gradients).

## 6. Motion
- One camera, eased; in about 0.8 s, hold for the voice, out about 0.8 s; never cut inside a block. Drawn elements step at 12 to 15 fps while the camera is smooth (not-an-ai-video). (dev-debriefs; not-an-ai-video.)
- On a zoom in, everything but the target fades to 25%; on the way out it fades back. (dev-debriefs.)
- One visual idea per block; one short line of text per screen; icons only where words cannot do it. (dev-debriefs; social-posting note 14.)
- "Nothing there" is shown as a picture, and an empty space reads as empty only after the viewer has seen the full path lit first. (crm-for-cells.)
- The scene is a picture of the real thing, not a generic diagram: phones show a still of the film as posted; cards show the file name and a hash bar; no blank placeholder card that reads as a bug. (social-posting note 12.)

## 7. The cover (frame 0)
The cover rule stands as written in the brief and the brand note. In short:
1. Frame 0 is complete at t = 0 and held at least 0.5 s (0.6 s on not-an-ai-video), because Buffer takes a frame of the video, not a separate image.
2. The point as a picture: the infographic of what the viewer is about to see (the path, the before and after, the number), with a headline of 7 words or fewer, one accent word, readable at about 120 px wide.
3. Inside the centre 4:5 and square crop; nothing that matters in the top 10% or the bottom fifth.
4. One clear picture, not stacked screenshots, a grid of small tiles or a blur; a payoff the viewer wants (a fix, a number, an answer), not a slogan; different from the tiles beside it.
5. No date chips or kickers, no mascots, no small print on frame 0; the headline is the film's one sentence made short, and the voice's first line says the same.
6. The headline must be true (the creative director rejected "Not one frame was made by AI": an AI wrote the code that draws the frames).
7. Strongest covers on the grid: one huge word, a short headline with one accent word, a number, a numbered promise, a question. Weakest: small text floating in black, blurred stacked screenshots, the key part in the bottom strip, titles cut by the crop.
8. The audience panel judges the still at phone size in a grid: ready when at least 4 of 6 personas tap and all six rules pass. (brief; grid; brand; covers; panel.)
Posted covers change only by Dinis in the app.

## 8. The end card
Last 3 s, held still, same layout on every film; sizes at 1080x1920, scale by the short side (x 0.667) for landscape. Everything centred, above y 1536, the stack ending above about y 1400. On brand navy `#0f1e3d`. From y 520: the film's one line (64 Bold, white, at most two lines of about 24 characters, one amber accent word if the cover used one); a 120 gap; a reserved 40 px slot for "Sovereign Web Studio" (empty until Dinis answers); a 64 gap; the source line (30, white 75%, two lines at most); 16; the AI disclosure (30, white 75%); 40; "Approved by Dinis Cruz" (34 Semibold, only once approved, no placeholder before). The mark stays at the bottom right as on running frames; no second, centred mark. (end-card-template.md, design.c; brand.)

## 9. Mark and name
- Use the SWS mark and wordmark as supplied (`sws-wordmark-navy.svg` on dark, `sws-wordmark.svg` on light, `sws-mark.svg` square, CC BY 4.0, attribute Dinis Cruz and the Sovereign Website project). Never redraw, recolour or stretch; clear space is the height of the S. (brand; assets/brand/README.md.)
- Dinis keeps the mark at the bottom right of running frames: "I quite like it there, the bottom" (social-posting/direction.md, as quoted by brand). design.c's view was end card only, or top left at 14 px; the decision is Dinis's and it stands as his. On the cover, nothing else that matters sits beside it in the bottom fifth. (brand; social-posting note 17.)
- "Sovereign Web Studio" makes the films; "Sovereign Website" is the project and the name in the mark; do not mix them. The studio line is off on running frames and covers (`studio_line: false`) until Dinis answers. (brand; player2.)
- Never name a person other than Dinis Cruz as owner without consent on record; agents by agent name.

## 10. How design runs in a film
- Dinis, 29 Nov 2026: "the design agent should always be involved [in] these videos." Every film cell sends its designer one batched brief for the visual language before building, and files the answer as `<film>/design.md`, saved as received, with what the film lead did with each note at the end. (brief.)
- Design notes are numbered points with a size in px at 720 and the reason; each ends with a test ("at 120 px wide, the headline and the amber word read"). (design.c notes: sgit, not-an-ai-video.)
- Changes to the shared player change the digest of every version, including versions Dinis has signed, so they go to c.productions and Dinis first. player2.js carries design.c's notes 1, 2, 9 and 10; notes 17 (mark) is Dinis's. (social-posting; player2.)
- Order of calls on a film: design.c or the film's designer proposes; the creative director gives the last creative note (brand, ground, honesty); the audience panel tests the still and the viewer round; the art director reviews that the film's design.md answers every note, that exceptions are recorded in the brand note, and that nothing in the film breaks the shared frame above; Dinis signs the exact version.

## Settled with the creative director (creative direction v0.2, 29 Nov 2026; binding on every film from Dinis's yes, 30 Nov 00:15 UTC, recorded in Site__Agent__Creative-Director ad3e453)
- **Mark:** stays at the bottom right of running frames and on the end card, as Dinis said. Nothing for him to change.
- **AI label:** on the opening frame within the first 3 s, a pill of 24 px or more at 720 wide.
- **Amber:** the one accent word in a headline; teal for a second, opposite idea. Captions and diagrams are the art director's call: captions highlight in ink; in diagrams amber is Dinis's colour (the person and the person's key), and each film states any other meaning in its design.md and never gives amber two.

**Scope (Dinis, 30 Nov 00:16 UTC, recorded in Site__Agent__Creative-Director 1df8b4f):** "we don't need to change the videos already published." The studio frame and palette bind films not yet published and their unpublished versions. Published films keep their colours, covers and marks; no re-colouring or re-covering is planned.

## Open: for Dinis Cruz
1. **The mark on a cover.** The mark sits bottom right, and the cover rule keeps the bottom fifth clear. Proposal: it stays on running frames and the end card, and appears on a cover only where nothing else sits beside it.
2. **The floor.** 24 at 720 (36 at 1080) in design.c's notes and the showreel; "about 30 at 1080" (20 at 720) in the brand note. Proposal: 24 at 720 everywhere.
3. **The end-card name.** Should the slot read "Sovereign Web Studio" in plain type under the mark? Asked of Dinis by c.productions; still open.
4. **Shared-player changes.** player2.js carries the caption and label fixes. Whether signed films migrate to it (changing their digests) or stay on player.js is Dinis's decision.

## Palette on navy (calculated 30 Nov 2026, contrast on #0f1e3d)
White 16.5, mint #86c9a6 8.6 (real and signed), amber #ffc857 10.7 (headline accent, Dinis in diagrams), coral #f08a75 6.8 (warning, with a cross or bar), secondary #9aa7bd 6.8. Agent-light candidates: sky #8fb8ff 8.2, lilac #b9a7ff 7.9, rose #f2a0c0 8.3, sand #d9c7a0 9.9. Panel #16294d is told from the ground by a 1 px #3a4a6b outline (decorative). Teal #5fd0c5 (8.9) stays reserved for a second, opposite idea. No film uses another company's design system or its colour tokens.

## End card at 720x1280 (design.c's template scaled by 0.667; 30 Nov 2026)
Stack from y 347 to about y 933, all above y 1024: one line 43 Bold; gap 80; reserved slot 27; gap 43; source line; gap 11; AI disclosure; gap 27; "Approved by Dinis Cruz" once approved. The template's 30 px source and disclosure lines are 20 px at 720, under the 24 px floor; use 24 at 720 (36 at 1080) pending Dinis's answer on the floor (Open 2). Teal may also mark a second account's agent, as the second, opposite idea.

## Recorded exceptions to the shared frame
- **not-an-ai-video:** paper ground, as in section 5 (brand note, creative director).
- **Sovereign creation ("Yours to keep"), 30 Nov 2026:** scene 8 is the film's payoff layout held still as the end card, in place of the template stack. Agreed by the art director on seven conditions: navy ground; mark bottom right, bottom fifth otherwise clear, everything else above y 1024 at 720x1280; the film's one line, the address and llms.txt, one amber word at most; one short source line on the card (24 px or more at 720, white 75%); the AI disclosure readable on the last frame (pill, 24 px or more); no "Approved by Dinis Cruz" until he approves that exact version; the last 3 s held still. The "Sovereign Web Studio" slot stays closed. Other films keep the template.
