"""Build the EP07 composition files from the template, timing.json and script.txt.

Usage: python3 src/build.py .   (run from the episode folder)

Every visual start time is the moment its word is spoken: the time of the
word's first character inside its narration line, by character share of the
measured clip duration (the same rule the captions use).
"""
import json, os, re, sys

proj = sys.argv[1]
T = json.load(open(os.path.join(proj, "timing.json")))
S, D, TOTAL = T["starts"], T["durs"], T["total"]
LINES = [l.rstrip("\n") for l in open(os.path.join(proj, "script.txt")) if l.strip()]
assert len(LINES) == len(S) == len(D) == 14, "script.txt, starts and durs must match"
SPOKEN = [l.rstrip("\n") for l in open(os.path.join(proj, "tts.txt")) if l.strip()]
assert len(SPOKEN) == 14


def t_at(line, idx):
    """Film second of character idx inside narration line `line`."""
    return round(S[line] + D[line] * idx / len(SPOKEN[line]), 3)


def at(line, word, occ=0, pat=None):
    """Film second at which the occ-th match of `word` (whole word) is spoken."""
    text = SPOKEN[line]
    rx = pat or r"(?<!\w)" + re.escape(word) + r"(?!\w)"
    m = list(re.finditer(rx, text))[occ]
    return t_at(line, m.start())


# ---------- the worked example: the bit fields, left to right (ch2 §2.5) ----------
FIELDS = [
    # key, colour kind, bits, label, register, decimal value
    dict(key="funct7", kind="op", bits="0000000", reg=None, val="0"),
    dict(key="rs2", kind="rs2", bits="10101", reg="x21", val="21"),
    dict(key="rs1", kind="rs1", bits="10100", reg="x20", val="20"),
    dict(key="funct3", kind="op", bits="000", reg=None, val="0"),
    dict(key="rd", kind="rd", bits="01001", reg="x9", val="9"),
    dict(key="opcode", kind="op", bits="0110011", reg=None, val="51"),
]
WORD = "".join(f["bits"] for f in FIELDS)
assert [len(f["bits"]) for f in FIELDS] == [7, 5, 5, 3, 5, 7]
assert len(WORD) == 32 and int(WORD, 2) == 0x015A04B3
for f in FIELDS:
    assert int(f["bits"], 2) == int(f["val"]), f["key"]

BAR_X0, CELL = 92, 28
LAB_Y, WID_Y, VAL_Y, REG_Y, HEX_Y = 1002, 1040, 1080, 1172, 1250
FB_Y, NIB_Y = 988, 868

cells, labels, svg, keys = [], [], [], []
col = 0
for f in FIELDS:
    n = len(f["bits"])
    x_start = BAR_X0 + CELL * col
    x_end = x_start + CELL * n
    cx = (x_start + x_end) / 2
    f["cx"] = cx
    keys.append(dict(key=f["key"], cx=cx, reg=f["reg"] is not None))
    for j, b in enumerate(f["bits"]):
        cells.append(
            f'      <div class="cell k-{f["kind"]}" style="left:{BAR_X0 + CELL * (col + j)}px">'
            f'<span class="bd bd-{f["key"]}">{b}</span></div>'
        )
    svg.append(
        f'        <line id="fb-{f["key"]}" class="fb k-{f["kind"]}" pathLength="1" '
        f'x1="{x_start + 6}" y1="{FB_Y}" x2="{x_end - 6}" y2="{FB_Y}" />'
    )
    labels.append(f'      <div id="lab-{f["key"]}" class="abs lab write k-{f["kind"]}" style="top:{LAB_Y}px">{f["key"]}</div>')
    labels.append(f'      <div id="wid-{f["key"]}" class="abs wid" style="top:{WID_Y}px">{n} bits</div>')
    labels.append(f'      <div id="val-{f["key"]}" class="abs val k-{f["kind"]}" style="top:{VAL_Y}px">{f["val"]}</div>')
    if f["reg"]:
        labels.append(f'      <div id="reg-{f["key"]}" class="abs reg k-{f["kind"]}" style="top:{REG_Y}px">{f["reg"]}</div>')
    col += n

# nibble brackets above the bar, one per 4 bits
nib_svg = []
for k in range(8):
    x0 = BAR_X0 + 4 * CELL * k
    nib_svg.append(
        f'        <line class="nib" pathLength="1" x1="{x0 + 6}" y1="{NIB_Y}" '
        f'x2="{x0 + 4 * CELL - 6}" y2="{NIB_Y}" />'
    )

# hex digit n sits under nibble n; its centre is set in the scene script
hex_digits = "\n".join(f'      <div id="hex-{n}" class="abs hx">{d}</div>' for n, d in enumerate("015A04B3"))

# ---------- timing: every visual lands on the word that names it ----------
E = {
    "keys": keys,
    "bar": at(1, "R-type"),
    "lab": {f["key"]: at(2, f["key"]) for f in FIELDS},
    "w": [at(3, "", k, r"\d") for k in range(6)],
    "bits": {
        "funct7": at(4, "seven"),
        "rs2": at(5, "", pat=r"1 0 1 0 1"),
        "rs1": at(6, "", pat=r"1 0 1 0 0"),
        "funct3": at(7, "three"),
        "rd": at(8, "", pat=r"0 1 0 0 1"),
        "opcode": at(9, "", pat=r"0 1 1 0 0 1 1"),
    },
    "stag": {
        "funct7": 0.06,
        "funct3": 0.06,
        "rs2": round(2 * D[5] / len(SPOKEN[5]), 3),
        "rs1": round(2 * D[6] / len(SPOKEN[6]), 3),
        "rd": round(2 * D[8] / len(SPOKEN[8]), 3),
        "opcode": round(2 * D[9] / len(SPOKEN[9]), 3),
    },
    "val": {
        "funct7": at(4, "zero"),
        "rs2": at(5, "21"),
        "rs1": at(6, "20"),
        "funct3": at(7, "zero"),
        "rd": at(8, "9"),
        "opcode": at(9, "51"),
    },
    "reg": {"rs2": at(5, "x21"), "rs1": at(6, "x20"), "rd": at(8, "x9")},
    "word": at(10, "form"),
    "nib": at(11, "fours"),
    "hexlabel": at(12, "hex"),
}
hex_at = SPOKEN[12].index("hex ") + 4
hex_idx = [i for i in range(hex_at, len(SPOKEN[12])) if SPOKEN[12][i] in "0123456789ABCDEF"]
assert len(hex_idx) == 8
E["hex"] = [t_at(12, i) for i in hex_idx]
E["hex_pop"] = E["hex"][7]

# the sound effects: one tick per value landing, one pop on the last hex digit
sfx = []
for key in ["funct7", "rs2", "rs1", "funct3", "rd", "opcode"]:
    sfx.append(("tick", E["val"][key]))
sfx.append(("pop", E["hex_pop"]))
sfx_html = []
for n, (kind, t) in enumerate(sfx, 1):
    if kind == "tick":
        start = round(t - 0.04, 3)
        sfx_html.append(
            f'      <audio id="sfx-tick-{n}" class="clip" src="assets/sfx/tick.mp3" '
            f'data-start="{start:.3f}" data-duration="0.36" data-track-index="3" data-volume="0.9"></audio>'
        )
    else:
        start = round(t - 0.087, 3)
        sfx_html.append(
            f'      <audio id="sfx-pop-{n}" class="clip" src="assets/sfx/pop.mp3" '
            f'data-start="{start:.3f}" data-duration="0.7" data-track-index="3" data-volume="0.9"></audio>'
        )

# ---------- captions: at most 5 words per chunk, timed by character share ----------
chunks = [
    ["Here is one RISC-V instruction:", "add x9, x20, x21."],
    ["It is an R-type instruction,", "so its 32 bits", "split into six fields."],
    ["From left to right:", "funct7, rs2, rs1,", "funct3, rd and opcode."],
    ["Their widths are", "7, 5, 5, 3,", "5 and 7 bits."],
    ["funct7 is zero,", "so all seven of", "its bits are zero."],
    ["rs2 is 21,", "register x21,", "binary 10101."],
    ["rs1 is 20,", "register x20,", "binary 10100."],
    ["funct3 is zero:", "three bits,", "all zero."],
    ["rd is 9,", "destination register x9,", "binary 01001."],
    ["The opcode is 51,", "which is 0110011", "in binary."],
    ["Joined together,", "the fields form", "one 32-bit word."],
    ["Group the bits in fours;", "each group is", "one hex digit."],
    ["The word is hex", "015A 04B3."],
    ["The opcode, funct3 and funct7", "say add;", "the other three fields", "name the registers."],
]
caps = []
n = 0
for i, parts in enumerate(chunks):
    total = sum(len(p) for p in parts)
    t = S[i]
    for j, p in enumerate(parts):
        assert len(p.split()) <= 5, p
        d = D[i] * len(p) / total
        end = t + d
        if j == len(parts) - 1:
            nxt = S[i + 1] if i + 1 < len(S) else TOTAL
            end = min(S[i] + D[i] + 0.35, nxt - 0.05)
        n += 1
        caps.append(
            f'      <div id="cap-{n:02d}" class="clip cap" data-start="{t:.2f}" '
            f'data-duration="{end - t:.2f}" data-track-index="0">{p}</div>'
        )
        t = end if j < len(parts) - 1 else t
cap_html = open(os.path.join(proj, "src/captions.tpl.html")).read()
cap_html = cap_html.replace("%%CAPTIONS%%", "\n".join(caps)).replace("%%TOTAL%%", f"{TOTAL}")
open(os.path.join(proj, "compositions/captions.html"), "w").write(cap_html)

# ---------- scene ----------
scene = open(os.path.join(proj, "src/scene.tpl.html")).read()
scene = (
    scene.replace("%%SVG%%", "\n".join(svg + nib_svg))
    .replace("%%CELLS%%", "\n".join(cells))
    .replace("%%LABELS%%", "\n".join(labels))
    .replace("%%HEX%%", hex_digits.rstrip("\n"))
    .replace("%%TIMING%%", json.dumps({"S": S, "D": D, "T": TOTAL, "E": E}))
)
open(os.path.join(proj, "compositions/scene.html"), "w").write(scene)

# ---------- root index ----------
index = open(os.path.join(proj, "src/index.tpl.html")).read()
index = (
    index.replace("%%TOTAL%%", f"{TOTAL}")
    .replace("%%NARR%%", f"{round(S[-1] + D[-1], 2)}")
    .replace("%%SFX%%", "\n".join(sfx_html))
)
open(os.path.join(proj, "index.html"), "w").write(index)

print(len(caps), "captions,", len(cells), "cells,", len(sfx), "sfx; total", TOTAL)
print("events:", json.dumps({k: v for k, v in E.items() if k != "keys"}))
