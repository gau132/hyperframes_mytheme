# Ch4 — The Processor

Source: CompOrg_4_The Processor_20240508.pdf (page/slide count not available: the Drive text export has no page markers; the file is titled "Pitch deck")

Extraction notes: the export is the full text of the deck (about 1300 lines). Subscripts and superscripts were lost in extraction, so some numbers appear without them (e.g. the branch offset "200010" is shown as written on the slide). Figure captions are repeated on several slides. Sections §4.5 and §4.10 onward have no slides in this file.

## Sections (in lecture order)

### Title and roadmap (unnumbered opening slides)

- key concept: performance depends on clock cycle time, CPI, and instruction count; Ch. 4 covers the datapath and control of two RISC-V implementations (single-cycle, then pipelined).
- key facts / numbers / formulas exactly as on the slides:
  - "Performance of a computer is determined by the following three factors"
  - Ch. 1: clock cycle time and clock cycles per instruction (CPI), determined by the processor implementation
  - Ch. 2: instruction count of a given program, determined by ISA and compiler
  - Subset studied: lw, sw (memory reference); add, sub, and, or (arithmetic/logical); beq (control transfer)
- worked examples on the slides: none.

### §4.1 Introduction

- key concept: every instruction starts the same way (fetch, register read, ALU), then the class-specific steps differ; RISC-V's simplicity and regularity simplify the implementation.
- key facts / numbers / formulas exactly as on the slides:
  - Steps: 1. Read from PC; 2. Read from Reg.; 3. Use ALU (arithmetic operation, memory address calculation, branch condition determination); 4. Actions for each class differ (Mem.: load/store data; Arith.: write ALU result to reg; Cond.: PC -> target addr. (may be = PC+4))
  - "otherwise, the PC should be incremented by four (PC → PC + 4)"
  - Fig. 4.1 shows the abstract datapath, but omits (a) the multiplexors and (b) the control unit.
- worked examples on the slides: none.

### §4.2 Logic Design Conventions

- key concept: combinational elements (outputs depend only on current inputs) vs. state elements (store data); all state changes happen on the clock edge.
- key facts / numbers / formulas exactly as on the slides:
  - Low voltage = 0, High voltage = 1; one wire per bit; multi-bit data on multi-wire buses
  - Multiplexer: "Y = S ? I1 : I0"; AND: "Y = A & B"; Adder: "Y = A + B"; ALU: "Y = F(A, B)"
  - Positive edge-triggered clocking is assumed; a register updates "when Clk changes (0 → 1, or 1 → 0)"
  - Register with write control: "Only updates on clock edge when Write control input is 1"
  - Clocking methodology: a signal written and read at the same time may return old value, new value, or a mix
- worked examples on the slides: none.

### §4.3 Building a Datapath

- key concept: the datapath is built incrementally from instruction fetch, then register file and ALU (R-format), then data memory and immediate generation (load/store), then branch hardware, then combined with multiplexors.
- key facts / numbers / formulas exactly as on the slides:
  - Instruction memory is read-only, treated as combinational logic; the PC is a 32-bit register written every cycle; the adder is "an ALU wired to always add its two 32-bit inputs"
  - Register file: 32 registers; register number inputs are 5 bits; data lines are 32 bits; ALU operation signal is 4 bits
  - Sign-extend the 12-bit offset to 32 bits (ImmGen)
  - I-format: offset (imme.) rs1 rd funct3 opcode, fields 12 / 5 / 3 / 5 / 7 bits
  - SB format: 7-bit opcode, 3-bit function code, two 5-bit register operands, 12-bit address immediate
  - Branch target: sign-extend displacement, shift left 1 place (halfword displacement), add to PC+4
  - Example: "bne x1, x2, 200010 //If x1 != x2, go to location (PC+4) + 200010 (= 0111 1101 0000)"
- worked examples on the slides:
  - add x1, x2, x3: R-type; reads x2 and x3, ALU adds, result written to x1
  - lw x1, offset(x2): read x2, add sign-extended 12-bit offset with ALU, read memory, write x1
  - bne x10, x11, 200010: if x10 != x11, branch to PC + 200010 (= 0111 1101 0000)
  - Single-cycle datapath (Fig. 4.11) runs load, store, branch, add, sub, and, or in one clock cycle; "Just one additional multiplexor is needed to integrate branches"

### §4.4 A Simple Implementation Scheme

- key concept: a control unit decodes the 7-bit opcode into control lines; a separate ALU control block decodes ALUOp plus funct fields into the 4-bit ALU operation.
- key facts / numbers / formulas exactly as on the slides:
  - ALU does AND, OR, add, subtract, selected by funct7 (bits 31:25) and funct3 (bits 14:12)
  - ALU used for: load/store by addition; branch by subtraction; R-type depending on opcode
  - ALUOp: 00 = add (loads and stores); 01 = subtract and test if zero (beq); 10 = determined by funct7/funct3
  - Field positions: opcode bits 6:0; rs1 bits 19:15; rs2 bits 24:20; rd bits 11:7
  - Opcode values: R-type = 51 (10); load = 3; store = 35; branch = 99
  - Control signals (Fig. 4.20): ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, ALUOp (2-bit); PCSrc is derived as the AND of Branch and the ALU Zero output
  - Control values per opcode are given in Fig. 4.22 (R-format sets RegWrite = 1 and ALUOp = 10; lw/sw set ALUSrc and ALUOp for address calculation; beq sets ALUOp for subtract)
  - "Performance issue" slide: the single-cycle clock is set by the longest path (load: instruction memory -> register file -> ALU -> data memory -> register file); "if a load inst. takes 200 ps, it costs 200 ps to execute every instruction"
- worked examples on the slides:
  - add x1, x2, x3 (R-type) in four steps: fetch and PC increment; read x2 and x3 (control computed); ALU operates; write result to x1
  - lw x1, offset(x2) in five steps: fetch; read x2 (compute control); ALU sum of x2 and sign-extended offset; sum used as data memory address; memory data written to x1
  - beq x1, x2, offset in four steps: fetch; read x1 and x2; ALU subtracts, branch target = PC + (offset << 1); Zero output selects next PC; "if (x1 == x2) goto PC+offset;"

### §4.6 An Overview of Pipelining

- key concept: pipelining overlaps instruction execution like an assembly line; throughput improves, latency does not.
- key facts / numbers / formulas exactly as on the slides:
  - Five stages: "1. IF: Instruction fetch from memory 2. ID: Instruction decode & register read 3. EX: Execute operation or calculate address 4. MEM: Access memory operand (for load/store inst.) 5. WB: Write result back to register"
  - Chapter limited to seven instructions: lw, sw, add, sub, and, or, beq
  - Timing assumptions: 200 ps memory access (instruction or data), 200 ps ALU operation, 100 ps register file read or write
  - Time between instructions: "Time between instructions_pipelined = Time between instructions_nonpipelined / Number of stages"
  - Ideal speedup = number of stages (4 in the laundry example, 5 in the RISC-V pipeline)
  - "Pipeline improves throughput via overlapping execution ... But, it does not decrease the time to complete one load"
- worked examples on the slides:
  - Laundry analogy (Ann, Brian, Cathy, Don; 30 min per step): sequential 8 hours for four loads (2 hr x 4); pipelined 3.5 hours; speedup 2.3 (8/3.5)
  - Single-cycle, every instruction takes 800 ps (set by lw); three loads take 2,400 ps (3 x 800 ps) between first and fourth
  - Pipelined, clock cycle 200 ps; time between first and fourth instruction is 600 ps (3 x 200 ps); "a fourfold speed-up on average time between instructions, from 800ps down to 200ps"

### RISC-V ISA designed for pipelining (unnumbered slide)

- key concept: fixed-length, regular instruction formats and load/store-only memory access make the pipeline simple.
- key facts / numbers / formulas exactly as on the slides:
  - All RISC-V instructions are 32 bits: "Easier to fetch and decode in one cycle"
  - Source and destination register fields are in the same place in each format, so decode and register read can happen in one step
  - Memory operands only in loads/stores: address is calculated in the 3rd stage (EX), memory accessed in the 4th (MEM)
  - Contrast: x86 has 1- to 15-byte variable-length instructions, translated to simpler micro-code before execution
- worked examples on the slides: none.

### Hazards overview (unnumbered slides: "Three different types of hazards", structural conflict example)

- key concept: three hazard types stop the next instruction from starting in the next cycle.
- key facts / numbers / formulas exactly as on the slides:
  - Structural hazard: "The hardware cannot support the combination of instructions that are set to execute in the same clock cycle"; solution: allocate more resources
  - Data hazard: "The pipeline must be stalled because one step must wait for another to complete"
  - Control hazard: "The flow of instruction addresses is not what the pipeline expected"
  - Pipelined datapaths require separate instruction/data memories (or separate caches)
- worked examples on the slides:
  - Single memory: the fetch of the 4th instruction stalls during the 1st instruction's data access, causing a pipeline "bubble" (question on slide: "How many bubbles are needed in the right image?")

### §4.7 Pipelined Datapath and Control

- key concept: pipeline registers (IF/ID, ID/EX, EX/MEM, MEM/WB) separate the stages; control values are generated in ID and carried along the pipeline.
- key facts / numbers / formulas exactly as on the slides:
  - Pipeline register widths: IF/ID 96 bits (32-bit instruction + 64-bit PC); the other three hold 256, 193, 128 bits (before extensions)
  - No pipeline register at the end of WB: the register file is the state
  - Bug fix (Fig. 4.43): the write register number must travel ID -> EX -> MEM -> WB with the load instruction; adds five bits to the last three pipeline registers
  - Control lines: Figure 4.51 groups the seven control lines by stage (EX, MEM, WB); two used in EX, three in MEM, two in WB
  - Stage control: IF and ID need no special control; EX sets ALUOp and ALUSrc; MEM sets Branch, MemRead, MemWrite; WB sets MemtoReg and RegWrite
- worked examples on the slides:
  - Load (lw) through IF, ID, EX (address = register + sign-extended immediate, stored in EX/MEM), MEM (read data memory into MEM/WB), WB (write register file)
  - Multiple-cycle diagram of lw x10, 40(x1); sub x11, x2, x3; add x12, x3, x4; lw x13, 48(x1); add x14, x5, x6 (Figs. 4.45–4.47)

### §4.8 Data Hazards: Forwarding vs. Stalling

- key concept: forwarding (bypassing) sends an ALU result to the next instruction's ALU input early; a load followed by a dependent instruction still needs one stall.
- key facts / numbers / formulas exactly as on the slides:
  - Hazard conditions:
    - "1a. EX/MEM.RegisterRd => ID/EX.RegisterRs1"; "1b. EX/MEM.RegisterRd => ID/EX.RegisterRs2"
    - "2a. MEM/WB.RegisterRd => ID/EX.RegisterRs1"; "2b. MEM/WB.RegisterRd => ID/EX.RegisterRs2"
  - EX hazard: "if (EX/MEM.RegWrite and (EX/MEM.RegisterRd ≠ 0) and (EX/MEM.RegisterRd = ID/EX.RegisterRs1)) ForwardA = 10"; same pattern for ForwardB with RegisterRs2
  - MEM hazard (revised, avoids double forwarding): "if (MEM/WB.RegWrite and (MEM/WB.RegisterRd ≠ 0) and not(EX/MEM.RegWrite and (EX/MEM.RegisterRd ≠ 0) and (EX/MEM.RegisterRd = ID/EX.RegisterRs1)) and (MEM/WB.RegisterRd = ID/EX.RegisterRs1)) ForwardA = 01"; same pattern for ForwardB
  - Load-use stall: "If (ID/EX.MemRead and ((ID/EX.RegisterRd = IF/ID.RegisterRs1) or (ID/EX.RegisterRd = IF/ID.RegisterRs2)) stall the pipeline"
  - A stall inserts a bubble (the and becomes a nop); the PC and IF/ID register are held, and the seven control signals are set to zero for EX, MEM, WB
  - Forwarding cannot avoid the load-use stall: the load data is only ready after its MEM stage, which is too late for the next instruction's EX
  - Forwarding does not fix the "x2 = -20" case without stalls; the result of sub is available in clock cycle 5 or later (Fig. 4.54)
- worked examples on the slides:
  - add x19, x0, x1 followed by sub x2, x19, x3: sub stalls until x19 is available (two bubbles without forwarding, per slide)
  - sub x2, x1, x3 with and x12, x2, x5 / or x13, x6, x2 / add x14, x2, x2 / sd x15, 100(x2): x2 = 10 before sub and -20 after; forwarding gives the correct value
  - Load-use: lw followed by a dependent add needs one stall cycle (Fig. 4.60–4.61)
  - Code reordering for lw/add/sd sequence (ld x1, ld x2, add x3, sd x3, ld x4, add x5, sd x5): slide says 13 cycles originally, 11 cycles after moving the third ld up

### §4.9 Control Hazards

- key concept: a branch's outcome is not known when the next instruction is fetched; prediction (not taken) avoids stalls on correct guesses; moving the branch decision to ID reduces the penalty to one instruction.
- key facts / numbers / formulas exactly as on the slides:
  - Stalling on every branch wastes three cycles in the worst case (branch decided in MEM stage)
  - Predict not-taken: correct prediction has no penalty; wrong prediction flushes IF, ID, and EX instructions
  - Move the branch adder and equality test to the ID stage; the equality test uses "XORing individual bit positions of two registers and ORing the XORed result"
  - "This optimization reduces the penalty of a branch to only one instruction if the branch is taken ... it wastes of one cycle instead of three cycles in Sol 1"
  - IF.Flush control line zeros the instruction field of IF/ID, turning the fetched instruction into a NOP
  - Static branch prediction: predict backward branches taken, forward not taken; "Leads to an 80% hit ratio"
  - Dynamic branch prediction: hardware keeps a history of recent branches; when wrong, stall, re-fetch, and update history
  - Delayed branch: the compiler fills the delay slot with an instruction unaffected by the branch; "it is rare to see a processor with a delayed branch of more than one cycle"
- worked examples on the slides:
  - Predict not-taken, correct: beq x1, x3, 16 at address 40; and at 44, or at 48, add at 52 execute normally
  - Predict not-taken, wrong: beq at 40 is taken to 72 (lw x4, 50(x7)); instructions at 44–52 are flushed
  - Delay slot choice for beq x1, x2, 40 with add $4, $5, $6 and lw $3, 300($0): options "From before, From target, From fall-through"
  - Nested loop example: for (i=0; i<10; i++) for (j=0; j<10; j++) with static prediction mispredicting the first and last inner iterations

### Sections announced but not in this file

- Slide roadmap lists §4.10 (exceptions) and §4.14 (examples with single-clock diagrams); no slides on these in the extracted text.

## Ideas that would explain well as a 45–75 s animated video

- Single-cycle vs. pipelined timing (800 ps vs. 200 ps per instruction): a Gantt-style diagram where five colored boxes (IF, ID, EX, MEM, WB) slide across a clock grid; the 4-instruction total drops from 2400 ps to 600 ps for the first-to-fourth gap. Visual because it is a timeline with numbers.
- Laundry analogy (8 hours vs. 3.5 hours, speedup 2.3): washer/dryer/folder/storer lanes with four loads; a before/after bar comparison. Good as a 10-second hook before the pipeline diagram.
- Five-stage pipeline overlap for lw, sw, add, sub, and, or, beq: a step-by-step fill animation showing the instruction memory, register file, ALU, data memory icons lighting up per stage.
- Forwarding path: the add x19 -> sub x2 case, with an arrow from the EX/MEM output straight into the ALU input (ForwardA = 10 / ForwardB = 01) and a counter showing the stall avoided. Visual because it is a single wire that goes "backward in time" being rerouted.
- Load-use hazard: lw followed by a dependent instruction; animate the bubble inserted between them and show why forwarding cannot help (data only ready after MEM). Visual as a cause-and-effect stall.
- Control hazard and flush: beq at address 40 with the wrong fall-through instructions (44, 48, 52) turning into NOPs as they are flushed, then fetching target 72 (lw x4, 50(x7)). Visual as a flush animation.
- Branch decided earlier in ID: a before/after comparison showing the branch adder and equality test moving from EX to ID, cutting the penalty from three cycles to one.
- Single-cycle clock set by the load path: instruction memory -> register file -> ALU -> data memory -> register file, highlighted as the critical path that sets every instruction's time.
- ALU control decode (ALUOp 00/01/10 with funct7 and funct3 mapping to AND, OR, add, subtract): a small decision-tree animation; visual because it is a mapping from bits to operations.
