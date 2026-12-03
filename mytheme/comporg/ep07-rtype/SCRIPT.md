# EP07 — Encoding an R-type instruction: claims and sources

Source: `mytheme/comporg/outline/ch2.md`. Section references are to that file.
Every number and bit pattern on screen or in the narration is listed below.

| #   | Narration line (script.txt)                                                              | Claim                                                                                       | Source in outline/ch2.md                                                                                                                                             |
| --- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Here is one RISC-V instruction: add x9, x20, x21.                                        | The example instruction is `add x9, x20, x21` in RISC-V.                                    | §2.5 worked example; §2.1 (RISC-V is the course ISA)                                                                                                                 |
| 2   | It is an R-type instruction, so its 32 bits split into six fields.                       | R-type format; instructions are 32-bit words with fixed fields.                             | §2.5 key concept and "Field layout, R-type"                                                                                                                          |
| 3   | From left to right: funct7, rs2, rs1, funct3, rd and opcode.                             | R-type field order: funct7 (7) \| rs2 (5) \| rs1 (5) \| funct3 (3) \| rd (5) \| opcode (7). | §2.5 "Field layout, R-type"                                                                                                                                          |
| 4   | Their widths are 7, 5, 5, 3, 5 and 7 bits.                                               | Field widths 7, 5, 5, 3, 5, 7.                                                              | §2.5 "Field layout, R-type" (bit counts in brackets)                                                                                                                 |
| 5   | funct7 is zero, so all seven of its bits are zero.                                       | funct7 = 0 for add, bits 0000000.                                                           | §2.5 worked example, decimal fields "0 \| 21 \| 20 \| 0 \| 9 \| 51" and binary "0000 000 …"                                                                          |
| 6   | rs2 is 21, register x21, binary 10101. (Kokoro reads `1 0 1 0 1`, see note A)            | rs2 = 21 = 10101, the second source x21.                                                    | §2.5 decimal fields and binary; "rs2 (second source)" in field meanings                                                                                              |
| 7   | rs1 is 20, register x20, binary 10100. (Kokoro reads `1 0 1 0 0`, see note A)            | rs1 = 20 = 10100, the first source x20.                                                     | §2.5 decimal fields and binary; "rs1 (first source)"                                                                                                                 |
| 8   | funct3 is zero: three bits, all zero.                                                    | funct3 = 0, a 3-bit function code, bits 000.                                                | §2.5 decimal field 0; "funct3 (3-bit function code)"; binary "000"                                                                                                   |
| 9   | rd is 9, destination register x9, binary 01001. (Kokoro reads `0 1 0 0 1`, see note A)   | rd = 9 = 01001, destination x9.                                                             | §2.5 decimal fields and binary; "rd (destination register)"                                                                                                          |
| 10  | The opcode is 51, which is 0110011 in binary. (Kokoro reads `0 1 1 0 0 1 1`, see note A) | opcode = 51 = 0110011 (7 bits).                                                             | §2.5 decimal field 51 and binary "0110011"                                                                                                                           |
| 11  | Joined together, the fields form one 32-bit word.                                        | The fields make one 32-bit instruction word.                                                | §2.5 key concept ("instructions are 32-bit words"); "Machine language is the binary (numeric) form"                                                                  |
| 12  | Group the bits in fours; each group is one hex digit.                                    | Four bits per hex digit.                                                                    | §2.5 "Hexadecimal used for readability: four bits per hex digit"                                                                                                     |
| 13  | The word is hex 015A 04B3. (Kokoro reads `hex 0 1 5 A, 0 4 B 3`, see note A)             | Binary 0000 0001 0101 1010 0000 0100 1011 0011 = 015A 04B3 hex.                             | §2.5 worked example "Hex: 0000 0001 0101 1010 0000 0100 1011 0011two = 015A 04B3hex"                                                                                 |
| 14  | The opcode, funct3 and funct7 say add; the other three fields name the registers.        | opcode, funct3 and funct7 identify the operation; rd, rs1 and rs2 are registers.            | §2.5 key concept ("the opcode, funct3 and funct7 fields identify the operation") and "Field meanings" (rd destination register, rs1 first source, rs2 second source) |

Bit check (computed, and asserted in `src/build.py`):
`0000000 | 10101 | 10100 | 000 | 01001 | 0110011` = `00000001010110100000010010110011` = `0x015A04B3`.

Notes for the reviewer:

- The outline gives the hex as "015A 04B3hex" and the binary as the field string. Both agree with the arithmetic above.
- The outline shows the decimal fields as "0 | 21 | 20 | 0 | 9 | 51" in the order funct7, rs2, rs1, funct3, rd, opcode. The screen uses the same order.
- Colour = meaning: operation fields (funct7, funct3, opcode) are the OPERATION colour (#F0C419); rd (x9) is #2E9E5B; rs1 (x20) is #58C4DD; rs2 (x21) is #FC6255. Those match the register names in the instruction text.
- The outline does not name the operation fields as "operation" in one phrase. The grouping is the builder's reading of the opcode, funct3 and funct7 meanings in §2.5 ("the opcode, funct3 and funct7 fields identify the operation"). It is stated in narration line 14, not as a separate claim.

## Narration

Lines are in `script.txt`. Timing is in `timing.json`. The narration was generated at Kokoro speed 1.15 (voice am_michael) so the total fits the 45–75 s range within the 500 KB MP3 limit.

## Spoken text (note A)

`script.txt` is what the captions show. `tts.txt` is what Kokoro reads: binary and hex values are
spelled digit by digit with spaces, because Kokoro reads `10101` as "ten thousand one hundred one"
and `015A` as "zero fifteen A". The spoken words are the same claims as the captions. The clips
(`assets/voice/lineNN.wav`) are generated from `tts.txt`; the visuals are timed from `tts.txt`.

## Narration

Lines are in `script.txt` (captions) and `tts.txt` (spoken). Timing is in `timing.json`. The clips
were generated at Kokoro speed 1.15 (voice am_michael) and the narration is 48 kbps mono
(`assets/voice/narration.mp3`, 409,341 bytes, under the 500 KB limit).
