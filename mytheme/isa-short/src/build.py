import json, os, sys
proj = sys.argv[1]
T = json.load(open(os.path.join(proj, "timing.json")))
S, D = T["starts"], T["durs"]

# ---------- captions ----------
chunks = [
 ["Let's build a computer", "with just four instructions."],
 ["LOAD puts a number", "into a register,", "a tiny box inside the chip."],
 ["ADD adds a number to it.", "STORE copies it", "out to memory."],
 ["And JUMP tells the computer", "which line to run next."],
 ["That's an instruction set:", "the complete list", "of what a chip understands."],
 ["Now, a program.", "One plus two plus three."],
 ["Load one."],
 ["Add two.", "That's three."],
 ["Add three.", "Six."],
 ["Store it in memory."],
 ["Then jump to the same line,", "and the computer", "simply waits."],
 ["Real chips, like x86,", "ARM and RISC-V,", "work the same way.", "Their lists are", "just much longer."],
 ["Every app you've ever used", "runs on steps like these."],
]
caps = []
n = 0
for i, parts in enumerate(chunks):
    total = sum(len(p) for p in parts)
    t = S[i]
    for j, p in enumerate(parts):
        d = D[i] * len(p) / total
        end = t + d
        if j == len(parts) - 1:
            nxt = S[i + 1] if i + 1 < len(S) else 49.0
            end = min(S[i] + D[i] + 0.35, nxt - 0.05)
        n += 1
        caps.append(f'      <div id="cap-{n:02d}" class="clip cap" data-start="{t:.2f}" data-duration="{end - t:.2f}" data-track-index="0">{p}</div>')
        t = end if j < len(parts) - 1 else t
cap_html = open(os.path.join(proj, "src/captions.tpl.html")).read().replace("%%CAPTIONS%%", "\n".join(caps))
open(os.path.join(proj, "compositions/captions.html"), "w").write(cap_html)

# ---------- mnemonic wall ----------
mn = ("MOV SUB MUL DIV CMP AND ORR XOR LSL LSR CALL RET PUSH POP BEQ BNE BLT BGE LDR STR "
      "LDP STP CBZ TBZ ADDI SLLI SRAI LUI AUIPC JAL JALR LW SW LB SB FADD FMUL FDIV SQRT "
      "NEG NOT TEST LEA INC DEC SHL SHR ROL ROR CSEL MADD MSUB UDIV SDIV BL BR SVC ECALL "
      "FENCE CMOV AMOADD VADD VMUL CRC32 AESE SHA256H XCHG CPUID RDTSC").split()
cells = []
mn = [m for m in mn if len(m) <= 5][:60]
cols, cx0, dx, y0, dy = 5, 344, 98, 500, 55
for k, m in enumerate(mn):
    r, c = divmod(k, cols)
    cells.append(f'    <div class="mn" style="left:{cx0 + c*dx - 49}px;top:{y0 + r*dy}px">{m}</div>')
scene = open(os.path.join(proj, "src/isa.tpl.html")).read()
scene = scene.replace("%%MNEMONICS%%", "\n".join(cells)).replace("%%TIMING%%", json.dumps({"S": S, "D": D}))
open(os.path.join(proj, "compositions/isa.html"), "w").write(scene)
print(len(caps), "captions,", len(mn), "mnemonics, rows", (len(mn)+cols-1)//cols)
