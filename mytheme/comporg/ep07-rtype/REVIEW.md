VERDICT: PASS

Reviewer: Opus, following `mytheme/comporg/PIPELINE.md` "Review (Opus)". Round 2 (re-review after
the builder applied the round-1 fix list). Everything below was re-measured by the reviewer, not
taken from the builder's report.

## 1. Correctness — PASS

- Bit arithmetic redone: funct7 0 = 0000000; rs2 21 = 16+4+1 = 10101; rs1 20 = 16+4 = 10100;
  funct3 0 = 000; rd 9 = 8+1 = 01001; opcode 51 = 32+16+2+1 = 0110011; widths 7+5+5+3+5+7 = 32.
  0000 0001 0101 1010 0000 0100 1011 0011 = 0x015A04B3, as in outline §2.5. Cells, values,
  registers and hex digits on screen match (snapshots 49.6 s, 64.5 s).
- Kokoro's own phonemizer (`kokoro_onnx.tokenizer.Tokenizer().phonemize(..., "en-us")`) run on
  `tts.txt`: line 6 "binary one zero one zero one", line 7 "one zero one zero zero", line 9 "zero one
  zero zero one", line 10 "zero one one zero zero one one", line 13 "hex zero one five A(ˈeɪ), zero four
  B three", line 14 "the opcode, funct three and funct seven say add; the other three fields name the
  registers". No value is read as a decimal number; "A" is the letter.
- New line 14 is supported by §2.5 key concept ("the opcode, funct3 and funct7 fields identify the
  operation") and "Field meanings" (rd, rs1, rs2 are registers).

## 2. Teaching — PASS

- Hook on frame 0 (instruction visible at 0 s). One spine: add x9, x20, x21 → six fields → 0x015A04B3.
- Each visual on its word: labels on field names (11.9–14.8 s), widths on numbers (17.3–18.8 s),
  values on "zero/21/20/zero/9/51", registers on "x21/x20/x9", and now each field's bits on the
  spoken pattern (rs2 from 28.31 s, rs1 34.41, rd 44.14, opcode 48.39; funct7 on "seven" 21.45,
  funct3 on "three" 37.31), staggered at 0.20–0.28 s per digit to follow the voice. Snapshots 28.6 s
  and 29.6 s show rs2's bits writing in while "binary 10101" is captioned; 44.4 / 45.2 s the same for rd.
- Word box on "form" (53.05 s), nibble brackets on "fours" (56.02 s), "0x" on "hex" (59.96 s), hex
  digits on each spoken digit (60.40–62.03 s).
- Last line now states the idea: operation fields say add, the other three name the registers; the
  yellow (operation) vs green/blue/red (register) colouring on screen carries the same split.

## 3. Look — PASS

Unchanged from round 1: pure black, Lato regular only, four concept colours in order of first
appearance (#F0C419 operation, #2E9E5B rd, #58C4DD rs1, #FC6255 rs2) kept throughout, ink/grey for
neutral text, thin white word box and nibble brackets, write-on / stroke-draw / opacity only,
`power2.inOut`. Nothing banned.

## 4. Layout — PASS

- Picture block centred (bar x 92–988 about x = 540; block about y ≈ 960); captions at top 1520,
  left 140, width 800, 46 px, centred, in `data-layout-allow-safe-zone`. Smallest text 28 px.
  `check` layout pass: 0 findings.
- `#hex-x` now at left 58 px: zoomed snapshot (64.5 s) shows "0x" about 10 px left of the first hex digit,
  no overlap; it reads as the number's prefix.
- Nibble brackets at y = 868 are clearly separate from the word box (snapshots 57.2 s, 64.5 s zoom).

## 5. Contract — PASS

- My own `check --json`: ok = true; lint 0 errors, 1 warning (`timeline_track_too_dense` on
  captions, allowed); runtime, layout, motion, contrast, craft, audio: 0 findings.
- No tweened `left`/`top` (only `gsap.set` placement and inline styles).
- Re-ran `src/build.py` on a scratch copy (src/, script.txt, tts.txt, timing.json): index.html,
  compositions/scene.html and compositions/captions.html are byte-identical to the episode's.
  The mp4 (70.8 s) was rendered after the current index.html.

## 6. Sound — PASS

- `audio ep07-rtype.mp4 --json` and ffmpeg ebur128: integrated −14.1 LUFS, true peak −1.1 dBTP,
  0 clipping. In range.
- narration.mp3: 409,341 bytes (< 500 KB), mono, 48 kbps, 68.18 s.
- timing.json: starts 0.3 then 0.40 s gaps (checked every line); last line ends 68.135 s, total
  70.8 s (2.67 s tail, ≥ 2.5 s), inside 45–75 s. Speed 1.15 kept, as ruled in round 1.
- Effects: ticks at val − 0.04 (20.488, 24.716, 31.030, 36.831, 39.911, 47.071) each on a value
  landing (0, 21, 20, 0, 9, 51); pop at 61.947 = last hex digit "3" (62.034) − 0.087. All on visible events
  with the pipeline's peak offsets.
- Captions: all chunks ≤ 5 words and match script.txt, including the new lines 13
  ("The word is hex" / "015A 04B3.") and 14 (four chunks).

## Round 2 — round-1 fixes

1. tts.txt with spaced-digit spoken forms (lines 6, 7, 9, 10, 13) — **verified** (file contents + phonemizer).
2. script.txt lines 13 and 14 reworded — **verified**.
3. Clips regenerated (durations 5.973, 5.611, 6.101, 5.013, 3.605, 5.483 s match expected), 0.40 s gaps,
   total 70.8 s, narration.mp3 48 kbps mono 409,341 bytes — **verified**.
4. build.py timing from tts.txt (`SPOKEN`), new bits anchors, `E.stag`, `hexlabel = at(12, "hex")`,
   hex digit positions from spoken text, new caption chunks — **verified** (source + rebuilt events).
5. scene.tpl.html bits tween uses `stagger: E.stag[k.key]` — **verified**.
6. Pop start t − 0.087 (61.947) — **verified**; ticks unchanged at t − 0.04.
7. `#hex-x` left 58 px — **verified** (source + zoomed snapshot).
8. NIB_Y 868 — **verified** (source + snapshot).
9. SCRIPT.md rows 6, 7, 9, 10, 13, 14 and the tts.txt note — **verified**. Non-blocking: SCRIPT.md still
   contains the old "## Narration" paragraph (speed-1.15 / 500 KB text) above the new "Spoken text" and
   "## Narration" sections, and the closing narration block was not visible in a tail check. Optional
   tidy-up: delete the first, stale "## Narration" heading and its paragraph. It does not affect the
   film.
10. Rebuild, lint, check, render, audio — **verified** (my own runs above).

No remaining blocking fixes.
