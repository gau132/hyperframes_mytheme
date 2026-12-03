# Ch2 — Instructions: Language of the Computer

Source: CompOrg_2_Instructions-Language of the Computer_20240313.pdf (slide count not shown in the extracted text; the Drive export is a single text stream of about 1,290 lines with no slide numbers, only textbook page references and a "3/13/2024" date stamp on some pages)

Note on extraction: the Drive text export garbles some equations and figure labels (for example, the two's-complement range formulas and the place-value expansions in §2.4 come out as fragments). Those are marked "garbled in export" below and are not quoted.

## Sections (in lecture order)

### Cover (title slide)

- key concept: course pitch deck, Chia-Heng Tu, Dept. of Computer Science and Information Engineering, National Cheng Kung University
- key facts: "× means not covered in this file"

### §2.1 Introduction

- key concept: a computer's instruction set is the vocabulary of its hardware language; RISC-V is the example ISA for the course
- key facts:
  - "To command a computer's hardware, one must speak its language"; "Instructions are the words of a computer's language"
  - RISC-V: developed at UC Berkeley as an open ISA in 2010; now managed by the RISC-V Foundation
  - 32 registers, x0 ~ x31, x0 = 0; 32-bit wide registers
  - Addressing 2^30 words; byte addressable; sequential word accesses differ by 4 (2^2); Mem[0], Mem[4], Mem[8], ... Mem[4,294,967,292]
  - Instructions fall into six groups: arithmetic, data transfer, logical, shift, conditional branch, unconditional branch
  - Similar ISAs have a large share of the embedded core market (consumer electronics, network/storage equipment, cameras, printers)
  - Design Principle 1: "Simplicity favors regularity"
- worked examples on the slides:
  - `add a, b, c // a gets b + c`
  - Adding four variables takes four instructions: `add a, b, c`; `add a, a, d`; `add a, a, e` (the slide sequence is: sum of b and c into a, then add d, then add e)

### §2.2 Operations of the Computer Hardware

- key concept: one C statement is compiled to several RISC-V instructions that operate on registers; the compiler maps variables to registers
- key facts:
  - Arithmetic operands live in registers, "the bricks of computer construction"
  - A 32-bit RISC-V computer has 32 registers; 32-bit data is a "word", 64-bit data is a "doubleword"
  - Design Principle 2: "Smaller is faster" (c.f. main memory: millions of locations, but slower)
  - Why 32 registers: balance of clock cycle, number of registers, and instruction-format bits; too many registers can lengthen clock cycle because signals travel farther
  - Register convention:
    - x0: constant 0
    - x1: return address
    - x2: stack pointer
    - x3: global pointer
    - x4: thread pointer
    - x5–x7, x28–x31: temporaries
    - x8: frame pointer
    - x9, x18–x27: saved registers
    - x10–x11: function arguments/results
    - x12–x17: function arguments
- worked examples on the slides:
  - C: `f = (g + h) - (i + j);`
  - Compiled: `add t0, g, h // temp t0 = g + h`; `add t1, i, j // temp t1 = i + j`; `sub f, t0, t1 // f = t0 - t1`
  - With registers (f, g, h, i, j in x19–x23; x5 and x6 temporaries): `add x5, x20, x21`; `add x6, x22, x23`; `sub x19, x5, x6`

### §2.3 Operands of the Computer Hardware

- key concept: arithmetic works only on registers; loads and stores move data between memory and registers; memory is byte addressed
- key facts:
  - Main memory holds composite data (arrays, dynamic data); arithmetic operates only on registers; data transfer instructions load from and store to memory
  - Memory is one large single-dimensional array; each address identifies an 8-bit byte
  - RISC-V does not require words to be aligned (unlike some ISAs; MIPS requires multiples of four for words)
  - RISC-V is Little Endian: least-significant byte at the least address of a word (c.f. Big Endian)
  - Registers vs DRAM (2020, 32-bit data): about 200 times faster (0.25 vs 50 ns) and 10,000 times more energy efficient (0.1 vs 1000 pJ)
  - Compiler uses registers as much as possible; "spilling registers" means putting less-used variables into memory
  - More than half of RISC-V arithmetic instructions in SPEC CPU2006 have a constant operand
  - Immediate add: `addi x22, x22, 4 // x22 = x22 + 4` avoids a load for constants
  - Zero: register x0 is hard-wired to zero; e.g., negate with `sub` using x0 as first operand
  - Bits are numbered 0, 1, 2, ... right to left; LSB is bit 0, MSB is bit 31 in a 32-bit register
- worked examples on the slides:
  - A is an array of 100 words; g in x20, h in x21, base address of A in x22
  - `g = h + A[8];` compiles to `lw x9, 8(x22) // Transfer A[8] to a register x9`; `add x20, x21, x9 // g = h + A[8]; 8 is called the offset`
  - With byte addressing (each element 4 bytes): `lw x9, 32(x22)`; `add x20, x21, x9`
  - Store to A[12]: `sw x20, 48(x22)`
  - Slide question: offset for the 8th element on a 32-bit machine is 32
  - Constant example: `addi x22, x22, 4` replaces `lw x9, AddrConstant4(x3)` + `add x22, x22, x9`

### §2.4 Signed and Unsigned Numbers

- key concept: unsigned binary values, then two's complement signed values, where leading 1 means negative and the sign bit is bit 31
- key facts:
  - Unsigned n-bit range: 0 to 2^n − 1 (garbled in export for the exact formula)
  - 64-bit unsigned range given as 0 to 18,446,774,073,709,551,615 (as printed on the slide)
  - Sign-and-magnitude is "soon abandoned": unclear sign-bit position, adder complexity, and both +0 and −0
  - Final choice: "Leading 0s mean positive, and leading 1s mean negative"
  - Positive half 0 to 2,147,483,647 (2^31 − 1); most negative −2,147,483,648 (−2^31) = 1000 … 0000; down to −1 = 1111 … 1111
  - Bit 31 is the sign bit: 1 for negative, 0 for non-negative
  - −(−2^(n−1)) cannot be represented
  - Specific 32-bit values: 0 = 0000 0000 … 0000; −1 = 1111 1111 … 1111; most negative = 1000 0000 … 0000; most positive = 0111 1111 … 1111
  - Signed range for n bits: −2^(n−1) to +2^(n−1) − 1 (as printed on the slide)
  - Overflow: occurs when the leftmost retained bit is not the same as the infinite number of digits to the left (sign bit incorrect); the slide frames this as an operation result larger than the register can hold
  - 64-bit signed range: −9,223,372,036,854,775,808 to 9,223,372,036,854,775,807
  - Negation shortcut: invert every bit, then add one (x + x̄ = −1, so x̄ + 1 = −x)
  - Sign extension: copy the sign bit into the new high bits; old non-sign bits are copied to the right
  - RISC-V: `lb` sign-extends a loaded byte; `lbu` zero-extends
- worked examples on the slides:
  - Unsigned example: a short binary pattern whose place values are summed as "8 + 2 + 1" (the export garbles the bit string and the result line reads "= 1110"; the decimal sum printed on the slide is 8 + 2 + 1)
  - Signed example: a 32-bit pattern ending in 1100 is expanded as −2,147,483,648 + 2,147,483,644 = −4 (the export shows the expansion; the top bits are "1111…")
  - Finding −2 from 2: 2 = 0000 0000 0000 0000 0000 0000 0000 0010; invert to 1111 1111 1111 1111 1111 1111 1111 1101; add 1 gives 1111 1111 1111 1111 1111 1111 1111 1110 (slide: "1111 1111 1111 1111 1111 1111 1111 1110two")
  - Sign extension, 8-bit to 16-bit: +2: 0000 0010 => 0000 0000 0000 0010; −2: 1111 1110 => 1111 1111 1111 1110

### §2.5 Representing Instructions in the Computer

- key concept: instructions are 32-bit words with fixed fields; the opcode, funct3 and funct7 fields identify the operation
- key facts:
  - Machine language is the binary (numeric) form of instructions; machine code is the binary encoding translated from assembly
  - Hexadecimal used for readability: four bits per hex digit; example `eca8 6420hex = 1110 1100 1010 1000 0110 0100 0010 0000two`
  - Field layout, R-type: funct7 (7 bits) | rs2 (5) | rs1 (5) | funct3 (3) | rd (5) | opcode (7)
  - Field meanings: opcode (operation and format), rd (destination register), funct3 (3-bit function code), rs1 (first source), rs2 (second source), funct7 (7-bit function code)
  - I-type: immediate (12 bits) | rs1 | funct3 | rd | opcode; immediate is two's-complement, sign-extended, range −2^11 to 2^11 − 1
  - A load word refers to within ±2^11 bytes (±2^9 words) of the base address
  - Design Principle 3: "Good design demands good compromises" (different formats complicate decoding but keep 32-bit instructions uniform)
  - S-type (store): imm[11:5] | rs2 | rs1 | funct3 | imm[4:0] | opcode; rs1 and rs2 always in the same place
  - Each format has a distinct set of opcode values so the hardware knows how to treat the rest
  - Instructions and data are both binary in memory (stored-program concept); programs can operate on programs (compilers, linkers); binary compatibility allows compiled programs to run on other computers with the same ISA
- worked examples on the slides:
  - `add x9, x20, x21` in R-format, decimal fields: 0 | 21 | 20 | 0 | 9 | 51
  - Same in binary: `0000 000 10101 10100 000 01001 0110011`
  - Hex: `0000 0001 0101 1010 0000 0100 1011 0011two = 015A 04B3hex`

### The BIG Picture (slide inserted before §2.6)

- key concept: bit-field operations pack and unpack characters and fields in words
- key facts:
  - Useful to operate on fields of bits within a word, or on individual bits (e.g., examining 8-bit characters within a word)
  - Such operations were added to programming languages and ISAs to simplify packing and unpacking

### §2.6 Logical Operations

- key concept: bit-by-bit operations (AND, OR, XOR) and shifts operate on fields within a register
- key facts:
  - Figure 2.8 maps C and Java logical operators to RISC-V instructions; NOT can be done as XOR with all ones (FFFF FFFF FFFF FFFFhex)
  - Shift left logical immediate: fills with 0; `slli` by i bits multiplies by 2^i
  - Shift right logical immediate: fills with 0; `srli` by i bits divides by 2^i (unsigned only)
  - Shift right arithmetic (`srai`): fills vacated left bits with copies of the old sign bit
  - AND: result bit is 1 only if both operand bits are 1; used to mask bits (select some bits, clear others)
  - OR: result bit is 1 if either operand bit is 1; used to include bits
  - XOR: result bit is 1 only if the operand bits differ; used to emulate NOT in three-operand form
  - Shifts also have register-amount variants: `sll`, `srl`, `sra`
  - Immediate variants exist: `andi`, `ori`, `xori`
  - Shift immediate format: funct6 | immed (6 bits) | rs1 | funct3 | rd | opcode
- worked examples on the slides:
  - `slli x11, x19, 4 // reg x11 = reg x19 << 4 bits`: 00000000 00000000 00000000 00001001 (9) becomes 00000000 00000000 00000000 10010000 (144)
  - `and x9, x10, x11` with x10 = 00000000 00000000 00001101 11000000 and x11 = 00000000 00000000 00111100 00000000 gives x9 = 00000000 00000000 00001100 00000000
  - `or x9, x10, x11` with the same operands gives x9 = 00000000 00000000 00111101 11000000
  - `xor x9, x10, x12 // NOT operation` with x10 = 00000000 00000000 00001101 11000000 and x12 = all ones gives x9 = 11111111 11111111 11111111 11111111 11111111 11111111 11110010 00111111

### §2.7 Instructions for Making Decisions

- key concept: conditional branches (beq, bne) transfer control to a labeled instruction when a test holds
- key facts:
  - beq rs1, rs2, L1: go to L1 if rs1 == rs2; bne rs1, rs2, L1: go to L1 if rs1 != rs2
  - Branch to a labeled instruction if the condition is true; otherwise continue sequentially
  - Full comparison set for loops: less than, greater than or equal, equal, not equal
  - A basic block: no embedded branches (except at end), no branch targets (except at beginning); compilers identify basic blocks for optimization
- worked examples on the slides:
  - C: `if (i==j) f = g+h; else f = g-h;` (f, g, ... in x19, x20, ...)
  - Compiled: `bne x22, x23, Else // go to Else if i != j`; `add x19, x20, x21 // f = g + h (skipped if i != j)`; `beq x0, x0, Exit // unconditional`; `Else: sub x19, x20, x21 // f = g - h`; `Exit:`
  - C: `while (save[i] == k) i += 1;` (i in x22, k in x24, address of save in x25)
  - Compiled loop: `Loop: slli x10, x22, 2`; `add x10, x10, x25`; `lw x9, 0(x10)`; `bne x9, x24, Exit`; `addi x22, x22, 1`; `beq x0, x0, Loop`; `Exit:`

### §2.8 Supporting Procedures in Computer Hardware

- key concept: a procedure call follows six steps; registers x10–x17 carry arguments and results, x1 holds the return address, and the stack preserves what the callee needs
- key facts:
  - Six steps for a procedure call: (1) place parameters in x10 to x17; (2) transfer control to the procedure; (3) acquire storage (spill registers); (4) perform the operations; (5) place result in a register for the caller and restore registers; (6) return to the place of call (return address in x1)
  - jal (jump-and-link): branches to an address and saves the address of the following instruction in rd (usually x1)
  - jalr (jump-and-link register): returns by branching to the address in x1; `jalr x0, 0(x1)`
  - The jal instruction saves PC + 4 in rd
  - PC is the program counter, the instruction address register
  - Stack: last-in-first-out; push places data on the stack, pop removes it; the stack grows downward; sp (x2) points to the most recently allocated address
  - Register groups (per slide):
    - Temporaries not preserved across a call (caller maintains): x5–x7 and x28–x31
    - Saved registers that must be preserved (callee maintains and restores if used): x8–x9 and x18–x27
  - Leaf procedures call no others; non-leaf procedures call others and are both caller and callee
  - A nested call requires the caller to save its return address, any arguments and temporaries needed after the call on the stack
  - Frame (activation record): stack segment holding saved registers and local variables not fitting in registers (e.g., local arrays, structures, automatic variables)
  - Frame pointer fp (x8) gives a stable base for local-variable access, because sp may change during execution
- worked examples on the slides:
  - C: `int leaf_example(int g, int h, int i, int j) { int f; f = (g + h) - (i + j); return f; }`; arguments g..j in x10..x13; f in x20; temporaries x5, x6; save x5, x6, x20 on the stack
  - RISC-V code: `addi sp,sp,-12`; `sw x5,8(sp)`; `sw x6,4(sp)`; `sw x20,0(sp)`; `add x5,x10,x11`; `add x6,x12,x13`; `sub x20,x5,x6`; `addi x10,x20,0`; `lw x20,0(sp)`; `lw x6,4(sp)`; `lw x5,8(sp)`; `addi sp,sp,12`; `jalr x0,0(x1)`
  - C: `int fact(int n) { if (n < 1) return f; else return n * fact(n - 1); }` (argument n in x10, result in x10; the slide's "return f" line is printed as-is)
  - RISC-V code for fact: `addi sp,sp,-8`; `sw x1, 4(sp)`; `sw x10, 0(sp)`; `addi x5, x10,-1`; `bge x5, x0,L1`; `addi x10,x0,1`; `addi sp, sp,8`; `jalr x0, 0(x1)`; `L1: addi x10,x10,-1`; `jal x1, fact`; `addi x6, x10,0`; `lw x10,0(sp)`; `lw x1, 4(sp)`; `addi sp, sp,8`; `mul x10,x10,x6`; `jalr x0, 0(x1)`

### §2.9 Communicating with People

- key concept: byte and halfword operations for character data; C strings are null-terminated
- key facts:
  - Load byte/halfword/word (signed, sign-extended): `lb`, `lh`, `lw`
  - Load byte/halfword/word unsigned (zero-extended): `lbu`, `lhu`, `lwu`
  - Store byte/halfword/word (rightmost 8/16/32 bits): `sb`, `sh`, `sw`
  - Character sets: ASCII has 128 characters (95 graphic, 33 control); Latin-1 has 256 (ASCII plus 96 more graphic characters); Unicode is a 32-bit character set (used in Java and C++ wide characters); UTF-8 and UTF-16 are variable-length encodings
  - ASCII upper- and lowercase letters differ by exactly 32; 0 is null, the end-of-string value for C
- worked examples on the slides:
  - `lbu x12, 0(x10) // Read byte from source, placing it in the rightmost 8 bits in x12`
  - `sb x12, 0(x11) // Takes a byte from the rightmost 8 bits of x12 and writes the byte to x11[0]`
  - C: `void strcpy(char x[], char y[]) { size_t i; i = 0; while ((x[i]=y[i]) != '\0') i += 1; }` (base addresses in x10 and x11)
  - RISC-V strcpy: `addi sp,sp,-4`; `sw x19,0(sp)`; `add x19,x0,x0 // i=0+0`; `L1: add x5,x19,x10`; `lbu x6,0(x5)`; `add x7,x19,x10`; `sb x6,0(x7)`; `beq x6,x0,L2`; `addi x19,x19, 1`; `jal x0,L1`; `L2: lw x19,0(sp)`; `addi sp,sp,4`; `jalr x0,0(x1)`
  - Note on slide: since strcpy is a leaf, the compiler could allocate i to a temporary register and avoid saving x19

### §2.10 RISC-V Addressing for Wide Immediates and Addresses

- key concept: lui builds 32-bit constants; branches and jumps are PC-relative; four addressing modes
- key facts:
  - lui rd, constant: copies a 20-bit constant to bits [31:12] of rd and clears bits [11:0]; for 64-bit, bit 31 is extended to bits [63:32]
  - Most branch targets are near: PC-relative, target address = PC + offset
  - Branch offsets are counted in halfwords, so the 20-bit jal field reaches ±2^19 halfwords, or ±1 MiB from the PC
  - SB format: 7-bit opcode, 3-bit function code, two 5-bit registers, 12-bit address immediate (simplified format; actual format in Section 4.4)
  - jal rd, immed: UJ format, 7-bit opcode, 5-bit rd, 20-bit address immediate
  - Long jumps to any 32-bit address: lui (address[31:12] to temp register) then jalr (adds the lower bits and jumps)
  - Four addressing modes: (1) immediate; (2) register; (3) base or displacement, PC = Reg + offset (in memory); (4) PC-relative
  - To find an instruction's exact operation, check opcode, funct3, and optional funct7
- worked examples on the slides:
  - `lui x19, 976` (0x003D0) then `addi x19,x19,1280` (0x500) loads 0x003D0500 into x19; the slide shows bits 31–12 loaded with 0x003D0 and the lower 12 bits set by adding 0x500
  - `bne x10, x11, 2000_10` (if x10 != x11 go to location 2000_10 = 0111 1101 0000)
  - `jal x0, 2000_10` (go to location 2000_10 = 0111 1101 0000)

### §2.11 Parallelism and Instructions: Synchronization

- key concept: a data race occurs without synchronization; hardware provides atomic primitives, in RISC-V a load-reserved / store-conditional pair
- key facts:
  - Synchronization tells when a task is done writing so another can safely read
  - A data race: program results change depending on how events occur (result depends on order of accesses)
  - Synchronization is built with user-level lock and unlock routines relying on hardware instructions; lock/unlock create mutual-exclusion regions
  - Two implementations of atomic primitives: a single atomic instruction (e.g., atomic swap register/memory), or an atomic pair where the second instruction reports whether the pair appeared atomic
  - RISC-V pair: `lr.w` (load-reserved word) and `sc.w` (store-conditional word)
  - sc.w rd,(rs1),rs2: stores rs2 to address in rs1 if the reservation still holds; writes 0 to rd on success, non-zero on failure
  - Store-conditional fails if the location is changed between the lr.w and the sc.w
- worked examples on the slides:
  - Atomic swap: `again: lr.w x10,(x20)`; `sc.w x11,(x20),x23 // x11 = status (1 means failure)`; `bne x11,x0,again`; `addi x23,x10,0 // x23 = loaded value`
  - Lock acquire: `addi x12,x0,1 // copy locked value`; `again: lr.w x10,(x20)`; `bne x10,x0,again`; `sc.w x11,(x20),x12`; `bne x11,x0,again`; unlock: `sw x0,0(x20) // free lock`

### §2.12 Translating and Starting a Program

- key concept: compiler, assembler, linker and loader turn a high-level program into a running program (see Figure 2.20 translation hierarchy)
- key facts:
  - Compiler: high-level language to assembly; assembler: assembly to object file (machine code)
  - Pseudoinstruction example: `li x9, 123` is converted by the assembler to `addi x9, x0, 123`
  - Object file has six parts: header; text segment (translated instructions); static data segment; relocation info; symbol table (global definitions and external references); debug info
  - Symbol table tracks labels used in branches and data transfer instructions
  - Linker: merges segments, resolves labels, patches location-dependent and external references; may leave some to a relocating loader
  - Static link: library routines included at link time (bad for upgrades and code size); dynamic link: library routines linked at run time when called (requires relocatable code; smaller executables; picks up new library versions automatically)
  - Loader (system software, called by the OS): reads the executable header for text and data sizes; creates the address space; copies instructions and data into memory; copies parameters to the stack; initializes registers (sp, fp, gp); branches to a start-up routine that copies arguments to x10… and calls main; the start-up routine ends the program with an exit syscall
  - Text segment starts at 0000 0000 0040 0000hex; static data segment at 0000 0000 1000 0000hex
- worked examples on the slides:
  - Two procedures A and B: A's header says text is 100hex bytes and data is 20hex bytes, so B's text starts at 40 0100hex and B's data starts at 1000 0020hex
  - Java: compiled to bytecodes, run on the JVM interpreter; JIT compiler compiles hot methods to native code (Figure 2.22)

### §2.13 A C Sort Example to Put It All Together

- key concept: performance depends on compiler optimization, language, execution model and algorithm together
- key facts:
  - Test setup: sorted 100,000 32-bit words, random values; Pentium 4 at 3.06 GHz, 533 MHz system bus, 2 GB PC2100 DDR SDRAM, Linux 2.4.20; compiled with GCC
  - Metrics: compile time (relative performance), clock cycles (elapsed time), instruction count, CPI
  - Slide claim: non-optimized code has the best CPI but the worst elapsed time
  - Slide claim: "Instruction count and CPI are not good performance indicators in isolation"
  - Compiler optimizations are sensitive to the algorithm; "Nothing can fix a dumb algorithm!"
  - Java/JIT compiled code is significantly faster than JVM interpreted code; comparable to optimized C in some cases
  - Quicksort beats Bubble Sort
- worked examples on the slides (figures with approximate relative-performance values as printed in the export):
  - Relative performance values printed for the C sort: 0.5, 1.51, 2.52 (axis labels; exact per-bar mapping is not recoverable from the export)
  - Using JIT makes Java 2.1 times faster than unoptimized C, and within a factor of 1.13 (2.41/2.13) of the highest optimized C code
  - Unoptimized C is 8.3 times faster than interpreted Java for Bubble Sort (ref. Figure 2.27)

### §2.14 Arrays versus Pointers

- key concept: array indexing needs a multiply and an add per element, while pointers step directly through memory; compilers can convert one to the other
- key facts:
  - Array indexing involves multiplying the index by element size and adding to the base address
  - Pointers correspond directly to memory addresses, which avoids indexing complexity
  - Multiply is "strength reduced" to a shift
  - Two compiler optimizations achieve the pointer-style result: induction variable elimination (removing array address calculation inside loops); the slide says the pointer version is simpler to increment and "better to make program clearer and safer"
- worked examples on the slides:
  - clear1 (array version): `for (i = 0; i < size; i += 1) array[i] = 0;` compiled: `li x5,0 // i = 0`; `loop1: slli x6,x5,2 // x6 = i * 4`; `add x7,x10,x6 // x7 = address of array[i]`; `sd x0,0(x7) // array[i] = 0`; `addi x5,x5,1 // i = i + 1`; `blt x5,x11,loop1 // if (i<size) go to loop1`
  - clear2 (pointer version): `for (p = &array[0]; p < &array[size]; p = p + 1) *p = 0;` compiled: `addi x5,x10,0 // p = address of array[0]`; `slli x6,x11,2 // x6 = size * 4`; `add x7,x10,x6 // x7 = address of array[size]`; `loop2: sd x0,0(x5) // Memory[p] = 0`; `addi x5,x5,4 // p = p + 4`; `bltu x5,x7,loop2 // if (p<&array[size]) go to loop2`

## Ideas that would explain well as a 45–75 s animated video

- Stored-program concept: the same memory holds data and instructions, so loading a new program switches the machine's role (Figure 2.7 caption: an accounting computer becomes a book-writing computer) — visual: one memory grid being refilled with two different program blocks.
- Register vs memory cost: registers are roughly 200 times faster and 10,000 times more energy efficient than DRAM (2020 figures on the slide) — visual: a bar comparison, or a small size-to-speed scale.
- Two's complement negation: invert every bit, then add one, with x + x̄ = −1 — visual: a bit row flipping, then a carry arrow into the last bit.
- Sign extension: an 8-bit +2 and −2 widened to 16 bits, sign bit copied left — visual: bits filling in from the sign bit, colored.
- Byte addressing: array element offsets 0, 4, 8, ... and the 8th element at offset 32 — visual: a row of memory cells labeled by byte address stepping by 4.
- Overflow: leftmost retained bit no longer matches the sign bit — visual: a number line with the valid range shaded and an out-of-range jump.
- Field layout of the 32-bit R-type instruction (funct7 | rs2 | rs1 | funct3 | rd | opcode) with the add x9, x20, x21 example encoding to 015A 04B3hex — visual: a segmented word that fills in field by field.
- AND/OR/XOR masking on two 16-bit patterns — visual: bit columns combining with a per-operation rule.
- Procedure call and stack: six steps, sp moving downward, saves of x5/x6/x20 pushed and popped in leaf_example — visual: a stack column growing and shrinking around a call arrow.
- Compile-link-load pipeline (Figure 2.20): C to assembly to object file to executable to memory — visual: a left-to-right pipeline where a single statement's code shrinks into instructions and then into bytes.
- lr.w / sc.w atomic swap and lock acquire: two processors racing for a lock, with the store-conditional succeeding for one and failing for the other — visual: two lanes, a reservation marker, a pass/fail flag.
- Sorting performance: relative performance of C -O0 to -O3 and Java interpreted vs JIT on bubble vs quicksort — visual: a bar chart that animates in, highlighting the 2.1x JIT gain.
