# CompOrg video series — episode plan

Source: the course's lecture decks Ch0–Ch6 (outlines in `outline/chX.md`). One idea per
episode, one worked example from the slides as the spine. Vertical 1080×1920, 45–75 s,
English Kokoro narration, `mytheme/frame.md` look. Build and review per `PIPELINE.md`.

Ch0 is course administration (grading, calendar, honor code); its one teaching slide
("Abstraction is the key to a computer system") is folded into EP01.

| EP  | Chapter | Title                             | Spine (worked example from the slides)                                        | Outline                      |
| --- | ------- | --------------------------------- | ----------------------------------------------------------------------------- | ---------------------------- |
| 01  | 0+1     | Layers of abstraction             | One C statement → assembly → binary (Fig 1.3 / 1.4); the ISA as the interface | ch0 "Abstraction…", ch1 §1.3 |
| 02  | 1       | CPU time = IC × CPI × cycle       | Machine A 250 ps vs B 500 ps cycle example → B/A ratio 1.2                    | ch1 §1.6                     |
| 03  | 1       | The power wall                    | Dynamic energy, 5 V → 1 V, clock flattening, then four cores                  | ch1 §1.7–1.8                 |
| 04  | 1       | From wafer to working chips       | 20-die wafer, 17 good → 85 % yield; bigger die, more loss                     | ch1 §1.5                     |
| 05  | 2       | The stored-program idea           | One memory holds data and instructions; reload = new machine                  | ch2 §2.5                     |
| 06  | 2       | Two's complement                  | Negate: invert, add 1; sign-extend +2 / −2 from 8 to 16 bits                  | ch2 §2.4                     |
| 07  | 2       | Encoding an R-type instruction    | `add x9, x20, x21` → fields → `0x015A04B3`                                    | ch2 §2.5                     |
| 08  | 2       | Procedure calls and the stack     | `leaf_example`: sp moves down, x5/x6/x20 saved and restored                   | ch2 §2.8                     |
| 09  | 2       | Compile, assemble, link, load     | One statement shrinking from C to bytes in memory (Fig 2.20)                  | ch2 §2.12                    |
| 10  | 3       | The ripple-carry adder            | 7 + 6 through chained 1-bit full adders                                       | ch3 §3.2                     |
| 11  | 3       | Shift-and-add multiply            | 0010 × 0011 = 0000110, step by step                                           | ch3 §3.3                     |
| 12  | 3       | IEEE 754 single precision         | Build −0.75 → 1 \| 01111110 \| 1000…0                                         | ch3 §3.5                     |
| 13  | 3       | Floating point is not associative | (x+y)+z = 1.0 vs x+(y+z) = 0.0, x = −1.5E38                                   | ch3 §3.9                     |
| 14  | 4       | Pipelining                        | Laundry 8 h → 3.5 h, then 5 stages: 800 ps vs 200 ps                          | ch4 §4.6                     |
| 15  | 4       | Data hazards and forwarding       | add x19 → sub, EX/MEM → ALU input                                             | ch4 §4.8                     |
| 16  | 4       | The load-use stall                | lw then a dependent instruction: one bubble                                   | ch4 §4.8                     |
| 17  | 4       | Control hazards and flushing      | beq at 40: 44/48/52 flushed, fetch 72                                         | ch4 §4.9                     |
| 18  | 5       | Locality and the memory hierarchy | A request walking down the pyramid, a block copied up                         | ch5 §5.1                     |
| 19  | 5       | Direct-mapped cache               | Address → tag / index / offset; the nine-reference trace                      | ch5 §5.3                     |
| 20  | 5       | Associativity and LRU             | Blocks 0, 8, 0, 6, 8: 5 vs 4 vs 3 misses                                      | ch5 §5.4                     |
| 21  | 5       | Write-through vs write-back       | Write buffer vs dirty bit, written on eviction                                | ch5 §5.3                     |
| 22  | 6       | Amdahl's law                      | 10 vs 40 processors on 110t: 5.5× vs 8.8×                                     | ch6 §6.2                     |
| 23  | 6       | SISD, SIMD, MIMD and vector lanes | DAXPY: 500 scalar vs 7 vector instructions                                    | ch6 §6.3                     |
| 24  | 6       | Hardware multithreading           | Issue slots: coarse vs fine vs SMT (Fig 6.5)                                  | ch6 §6.4                     |

## Notes for builders and reviewers

- Outlines mark text the PDF export garbled ("[as extracted]", "(unclear)", "garbled").
  Never put a garbled value on screen. Example: ch3 shows a double-precision bias of "1203";
  the reviewer must confirm against the textbook standard (1023) before anything ships.
- Pilot: EP07 first, to prove the build/review loop on an episode whose answer is checkable
  bit by bit.
