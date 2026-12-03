# Ch1 — Computer Abstractions and Technology

Source: CompOrg_1_Computer Abstractions and Technology_20240305.pdf (45 pages; Google Drive fileId 1MlZn4ZPBIPOzStOJeUakzMDk_drtTC9j)

Note on extraction: the Drive text export encodes some runs with a character shift (e.g. "3URJUHVV" = "Progress"). Those runs were decoded. Formula layouts and some numbers come out fragmented; items marked (unclear) are not fully legible in the text and should be checked against the slides.

## Sections (in lecture order)

### Title page (p.1)

- key concept: lecture is Chapter 1 of a Computer Organization course, Computer Abstractions and Technology.

### Agenda (p.2)

- key concept: outline of the chapter: Introduction; Seven great ideas; Below your program; Under the covers; Technologies for building processors and memory; Performance; The power wall; Switch from uniprocessors to multiprocessors; Real stuff (benchmarking); Going faster (matrix multiply in Python); Concluding remarks.

### 1.1 Introduction (pp.3–5)

- key concept: progress in computer technology is underpinned by domain-specific accelerators, which make novel applications feasible; computers are pervasive.
- p.3 applications named: computers in automobiles, cell phones, Human Genome Project, World Wide Web, search engines.
- p.4 computer classes:
  - Personal computers: general purpose, variety of software; subject to cost/performance tradeoff.
  - Embedded computers: hidden as components of systems; stringent power, performance and cost constraints.
  - Server computers: network based; high capacity, performance, reliability; range from small servers to building-sized.
  - Supercomputers: high-end scientific and engineering calculations; highest capability but a small fraction of the overall computer market.
- p.5 post-PC era:
  - Personal Mobile Device (PMD): battery operated, connects to the Internet, costs hundreds of dollars; smart phones, tablets, electronic glasses.
  - Cloud computing: warehouse-scale computers (WSC); Software as a Service (SaaS) runs part on a PMD and part in the cloud; major providers Amazon and Google.
  - Figure 1.2 caption: units manufactured per year of tablets and smart phones vs personal computers and traditional cell phones. Smart phones passed PCs in 2011. Peak volume years: 2011 cell phones, 2013 PCs, 2014 tablets. PCs fell from 20% of total units shipped in 2007 to 10% in 2018.
- worked examples on the slides: none (data figure only).

### 1.2 Seven Great Ideas in Computer Architecture (p.9)

- key concept: list of seven recurring design ideas.
- ideas, as listed: (1) Use abstraction to simplify design; (2) Make the common case fast; (3) Performance via parallelism; (4) Performance via pipelining; (5) Performance via prediction; (6) Hierarchy of memories; (7) Dependability via redundancy.
- diagram labels on slide: level of detail, a pattern of parallelism, speed vs size, cost, dual tires.
- worked examples: none.

### 1.3 Below Your Program (pp.10–11)

- key concept: software is layered; application software sits on system software, which sits on hardware.
- p.10 layers:
  - Application software: written in high-level language.
  - System software: compiler translates HLL code to machine code; operating system service code (handling input/output, managing memory and storage, scheduling tasks and sharing resources).
  - Hardware: processor, memory, I/O controllers.
  - Figure 1.3 caption: hardware and software as hierarchical layers shown as concentric circles, hardware in the center and applications software outermost. Example: a database system may run on the systems software hosting an application, which in turn runs on top of the database.
- p.11 translation levels:
  - High-level language: level of abstraction closer to problem domain; provides productivity and portability.
  - Assembly language: textual representation of instructions.
  - Machine language: binary digits (bits); encoded instructions and data.
  - Figure 1.4 caption: a C program is compiled into assembly language and then assembled into binary machine language. Some compilers skip the middle step and produce binary machine language directly. Examined in more detail in Chapter 2.
- worked examples: none beyond the C-to-assembly-to-binary figure.

### 1.4 Under the Covers (pp.12–18)

- key concept: five classic components of a computer, the technologies behind them, and the abstraction layers that hide detail.
- p.12 five classic components (Figure 1.5: "the five classic components"): datapath, control, memory, input, output.
  - Same components for all kinds of computer: desktop, server, embedded.
  - Input/output includes user interface devices (display, keyboard, mouse), storage devices (hard disk, CD/DVD, flash), network adapters.
  - Figure 1.5 caption: the processor gets instructions and data from memory; input writes data to memory; output reads data from memory; control sends the signals that determine the operations of the datapath, memory, input and output.
- p.13 post-PC devices:
  - Post-PC devices supersede keyboard and mouse.
  - Resistive and capacitive touch types: most tablets and smart phones use capacitive, which allows multiple simultaneous touches.
  - LCD screen: picture elements (pixels); mirrors the content of the frame buffer memory.
  - Figure 1.6 caption: each coordinate in the frame buffer determines the shade of the corresponding coordinate on the raster-scan CRT display. Pixel (X0, Y0) holds bit pattern 0011, a lighter shade than 1101 in pixel (X1, Y1).
- p.14–15 iPhone example:
  - I/O dominates the device: LCD displays, cameras, microphone, speakers.
  - Apple A12 package: two large and four small ARM processors for computation, plus 2 GiB of DRAM for the instructions and data of a program.
  - Figure 1.7: components of the Apple iPhone XS Max.
  - Figure 1.8 caption: logic board. A12 chip has two large and four small ARM cores running at 2.5 GHz, 2 GiB main memory inside the package; a 64 GiB flash chip for nonvolatile storage; power management and audio amplifier chips also on the board.
  - Figure 1.9 caption: A12 processor die is 8.4 by 9.91 mm, originally a 7-nm process. Two identical ARM cores (lower middle), four small cores (lower right), GPU (far right, see Section 6.6), domain-specific accelerator for neural networks called the NPU (far left, see Section 6.7); L2 cache banks in the middle (Chapter 5); DDR DRAM interfaces top and bottom.
- p.16 abstraction:
  - Hide lower-level detail.
  - Instruction set architecture (ISA): the hardware/software interface; RISC-V instructions.
  - Application Binary Interface (ABI): ISA plus system software interface; binary portability across computers; user-mode instructions and Linux system calls.
  - Big-picture box: hardware and software consist of hierarchical layers using abstraction; the ISA lets many implementations of varying cost and performance run identical software.
- p.17 memory:
  - Volatile main memory: loses instructions and data when power is off.
  - Nonvolatile secondary memory: flash memory, magnetic disk, optical disk (CD-ROM, DVD).
  - Memory hierarchy: cache memory (SRAM), primary memory (DRAM), secondary memory (flash/disk). Each has a different size, speed and cost.
- p.18 communication and networks:
  - Communication: information is exchanged between computers at high speeds.
  - Resource sharing: computers on a network can share I/O devices.
  - Nonlocal access: users need not be near the computer they use.
  - Networks: local area network (LAN) such as Ethernet; wide area network (WAN) such as the Internet; wireless (WiFi, Bluetooth).
- worked examples: none.

### 1.5 Technologies for Building Processors and Memory (pp.19–22)

- key concept: electronics keeps improving in capacity and performance while cost falls; chips are made from patterned wafers and yield depends on defects.
- p.19 technology trend table, "Relative performance/cost":
  - 1951 vacuum tube: 1
  - 1965 transistor: 35
  - 1975 integrated circuit (IC): 900
  - 1995 very large scale IC (VLSI): 2,400,000
  - 2013 ultra large scale IC: 250,000,000,000
  - 2020 ultra large-scale IC: 500,000,000,000
  - Figure 1.10 caption: relative performance per unit cost over time; source Computer Museum, Boston, with 2013 extrapolated by the authors.
- p.19 Figure 1.11: growth of capacity per DRAM chip over time, y-axis in kibibits (2^10 bits). The DRAM industry quadrupled capacity almost every three years (60% per year) for 20 years. Recently slowed to roughly doubling every three years, due to slowing of Moore's Law and difficulty reliably manufacturing smaller DRAM cells given 3-D structure aspect ratios.
- p.20 semiconductor basics: add materials to transform properties (conductors, insulators, switch).
  - Yield: proportion of working dies per wafer.
  - A microscopic flaw in the wafer or in patterning steps can make an area fail (a defect); dice the patterned wafer into dies to deal with defects.
  - Figure 1.12 caption: blank wafers go through 20 to 40 steps to become patterned wafers; a wafer tester maps the good parts; wafers are diced into dies. Worked example: one wafer produced 20 dies, 17 passed, so yield = 17/20 = 85%. One bad packaged part was found in the final test.
- p.21 wafer example:
  - 300 mm wafer, 10 nm technology (the slide's label, shown as "nm technology").
  - Each chip is 11.4 x 10.7 mm.
  - Figure 1.13 caption: 12-inch (300 mm) wafer of 10nm 10th Gen Intel Core processors, code-named "Ice Lake" (courtesy Intel). Number of dies at 100% yield: 506. Partial chips at the wafer edge are included because masks are easier to make that way. Smallest features about 10 nm, typically smaller than the drawn feature size.
- p.22 cost and yield:
  - Wafer cost and area are fixed; defect rate is determined by the manufacturing process; die area is determined by architecture and circuit design.
  - First equation is straightforward to derive; the second is an approximation (it does not subtract the area near the border of the round wafer); the final equation is empirical, based on observed yields at integrated-circuit factories, with an exponent related to the number of critical processing steps. Equations are not legible in the text export (unclear).
  - Conclusion on slide: depending on defect rate and die size, cost is generally not linear in die area.
- worked examples: 17 good of 20 dies = 85% yield.

### 1.6 Performance (pp.23–34)

- key concept: performance is measured by execution time; CPU time decomposes into instruction count, CPI and clock cycle time.
- p.23 question: which airplane has the best performance? Four airplanes are named (A380-800, 777-200LR, Concorde, plus one fourth not legible in the extraction). Performance can be compared by capacity, cruising range, speed, and throughput.
- p.24 definitions:
  - Response time: how long it takes to do a task (also called execution time): total time including disk accesses, memory accesses, I/O activities, operating system overhead, CPU execution time.
  - Throughput (bandwidth): total work done per unit time, e.g. completed transactions per hour.
  - Questions raised: how do response time and throughput change with a faster processor or with more processors? Slides focus on response time next.
- p.25 definition: Performance = 1/Execution Time. "n times faster than" wording is present; the ratio equation is partly garbled (unclear).
  - Worked example: time to run a program on Computer A = 10 s, on Computer B = 15 s. Execution Time_B / Execution Time_A = 15 s / 10 s = 1.5, so A is 1.5 times faster than B.
- p.26 elapsed vs CPU time:
  - Total response time (elapsed time) includes all aspects: processing, I/O, OS overhead, idle time; determines system performance; measured by wall-clock time.
  - CPU execution time: time spent on the CPU processing a job; comprises user CPU time (in the program) and system CPU time (OS doing tasks for the program); discounts I/O time and other jobs' shares.
  - Different programs are affected differently by CPU and system performance.
- p.27 clock:
  - The CPU has a constant-rate clock that determines when events happen in hardware. Discrete intervals are clock cycles, ticks, clock periods, clocks.
  - Clock period example: 250 ps = 0.25 ns = 250 x 10^-12 s.
  - Clock rate = inverse of clock period, in cycles per second; example 4.0 GHz.
- p.28 CPU time formula: performance can improve by reducing clock cycles required by a program, or by increasing clock rate (reducing the clock cycle length). Hardware designers often trade off clock rate against cycle count. Formula on slide: CPU Time = CPU Clock Cycles / Clock Rate = CPU Clock Cycles x Clock Cycle Time (reconstructed from fragments).
- p.29 worked example (clock rate):
  - Computer A runs a program in 10 s CPU time at 4 GHz.
  - Goal: build Computer B that runs the program in 6 s.
  - Designer finds a substantial clock-rate increase possible, but it forces Computer B to need 1.2 times as many clock cycles as A for this program.
  - Question: how fast must Computer B's clock be? Answer not legible in the export (unclear); slide fragments show 6 s, 1.2 and a 2 GHz value.
- p.30 instruction count and CPI:
  - CPI (cycles per instruction) is determined by the processor hardware, and differs by instruction type.
  - Instruction count for a program is determined by the program, ISA and compiler.
  - Average CPI is affected by the instruction mix.
  - Formula fragments: CPU clock cycles = Instruction count x CPI.
- p.31 worked example (two computers, same ISA, program X):
  - Computer A: clock cycle time 250 ps, CPI 2.0.
  - Computer B: clock cycle time 500 ps, CPI 1.2.
  - CPU time A = IC x 2.0 x 250 ps = 500 ps x IC; CPU time B = IC x 1.2 x 500 ps = 600 ps x IC.
  - Result on slide: A is faster by 1.2 (600/500).
- p.32 mixed instruction classes: total clock cycles = sum over classes of (CPI_i x instruction count_i). Average CPI = sum of (CPI_i x relative frequency_i). Formula layout partly garbled (unclear).
- p.33 code-sequence question:
  - Classes A, B, C with CPI 1, 2, 3.
  - Sequence 1: instruction counts A=2, B=1, C=2.
  - Sequence 2: instruction counts A=4, B=1, C=1.
  - Questions: which sequence executes more instructions; which is faster; what is the average CPI of each. Answers are not on the slide.
- p.34 summary:
  - Time is the only complete and reliable measure of performance.
  - Factors: algorithm affects IC and possibly CPI; programming language affects IC and CPI; compiler affects IC and CPI; ISA affects IC, CPI and clock rate.
  - Master formula: CPU Time = Seconds/program = Instructions/program x Clock cycles/instruction x Seconds/clock cycle (reconstructed from fragments).

### 1.7 The Power Wall (pp.35–36)

- key concept: clock rate and power rose for decades, then flattened because of the practical power/cooling limit.
- p.35 text: clock rate and power increased rapidly for decades, then flattened in recent years because of the practical power limit for cooling commodity microprocessors.
  - Power question: how to reduce power consumption? Slide shows a power relation with capacitive load, voltage squared and frequency (exact form unclear in export). Example fragment: voltage reduced from 5 V to 1 V.
  - Energy: dynamic energy is consumed when transistors switch states (0 to 1 and back), the primary source in CMOS. Static energy is leakage current flowing even when a transistor is off; in servers leakage is typically about 40% of energy consumption. Increasing the number of transistors increases power dissipation even when they are always off.
- Figure 1.16 caption: clock rate and power for Intel x86 microprocessors over nine generations and 36 years. The Pentium 4 made a dramatic jump in clock rate and power but less so in performance. The Prescott thermal problems led to abandoning the Pentium 4 line. The Core 2 line reverts to a simpler pipeline with lower clock rates and multiple processors per chip; Core i5 follows.
- Slide 36 headline: hard to reduce voltage (1 V) and remove heat.

### 1.8 The Sea Change: The Switch to Multiprocessors (pp.36–38)

- key concept: the power limit forced a switch from faster single processors to multiple processors per chip, which requires parallel programming.
- Figure 1.17 caption (p.36): growth in processor performance since the mid-1980s, relative to the VAX 11/780, measured by SPECint.
  - Before the mid-1980s growth was technology-driven, about 25% per year.
  - From the mid-1980s it rose to about 52% per year from architectural and organizational ideas; by 2002 performance was about 7x what 25% growth would give.
  - Since 2002, limits of power, instruction-level parallelism and memory latency slowed uniprocessor growth to about 3.5% per year.
- p.37: the power limit forced a dramatic design change. As of 2011, all desktop and server companies ship microprocessors with multiple processors per chip (multicore). Example: a quad-core microprocessor is a chip with four processors (cores). Programmers must rewrite programs to exploit multiple processors to get significant response-time improvement.
- p.38:
  - It requires explicitly parallel programming.
  - Before the switch, parallelism was often hidden: hardware executed multiple instructions at once, hidden from the programmer.
  - After the switch: hard to do programming for performance while being aware of parallel hardware; load balancing; optimizing communication and synchronization.
- worked examples: none.

### 1.9 Real Stuff: Benchmarking the Intel Core i7 (pp.39–41)

- key concept: benchmarks are standard program sets used to measure real performance; SPEC produces them.
- p.39 definitions:
  - A benchmark set is the set of programs a user typically uses to evaluate a new computer; benchmarks are chosen to measure performance and should be typical of actual workloads.
  - SPEC (Standard Performance Evaluation Corporation): effort funded and supported by many computer vendors to create standard benchmark sets; develops benchmarks for CPU, I/O, Web, etc.
- p.40 SPECspeed 2017 Integer (Figure 1.18 caption: run on a 1.8 GHz Intel Xeon E5-2650L):
  - SPEC CPU2017 is the latest version for evaluating processor performance; SPECspeed is an integer set and a floating-point set.
  - Measures elapsed time to execute a selection of programs; I/O is negligible, so it focuses on CPU performance.
  - Normalize relative to a reference machine: SPECratio = reference time / measured execution time.
  - Summarize as the geometric mean of the performance ratios.
  - Caption: execution time is the product of instruction count (billions), CPI and clock cycle time (ns). SPECspeed 2017 Integer is the geometric mean of the SPECratios; multiple inputs for perlbench, gcc, x264 and xz are summed.
- p.41 SPECpower_ssj2008 (Figure 1.19 caption: on a dual-socket 2.2 GHz Intel Xeon Platinum 8276L with 192 GiB DRAM and an 80 GB SSD):
  - Measures power and performance characteristics of server-class computers; first release.
  - Performance is throughput in ssj_ops per second (business operations per second); power in watts (joules per second).
  - Single performance number for power: overall ssj_ops per watt = sum of ssj_ops / sum of power (formula layout partly garbled, unclear).
- worked examples: none beyond SPECratio definition.

### 1.10 Going Faster: Matrix Multiply in Python (p.42)

- key concept: a stepwise optimization of matrix multiply, from Python to C to hardware-aware code, shows large speedups.
- slide points:
  - Python matrix multiply of 960 x 960 takes about 5 minutes; 4096 x 4096 would take many hours (cost figure garbled, unclear).
  - Optimizations, each tied to a chapter: convert the code to a C version; subword parallelism via C intrinsics; loop unrolling (multiple instruction issue and out-of-order); cache blocking; parallel for loops (OpenMP) exploiting the multicore processor.
  - Combined effect: a speedup of roughly 50,000x against the original Python version (figure partly garbled, unclear).
- Figure 1.20 caption: optimizations of the matrix-multiply program in Python, covered in the next five chapters. Runs on an n1-standard-96 server in Google Cloud Engine (two Intel Skylake Xeon chips, 24 cores each, Python 3.1).

### 1.11 Fallacies and Pitfalls (p.43)

- key concept: section heading only on this page; content not present in the text export.

### 1.12 Concluding Remarks (p.44)

- key concept: cost-performance improves with underlying technology; abstraction layers and the ISA structure the field; power is the limiting factor, so parallelism improves performance.
- bullets as written:
  - Cost performance is improving due to underlying technology development.
  - Hierarchical layers of abstraction in both hardware and software.
  - Instruction set architecture: the hardware/software interface.
  - Execution time: the best performance measure.
  - Power is a limiting factor; use parallelism to improve performance.

## Ideas that would explain well as a 45–75 s animated video

- Layers of abstraction: concentric-circle stack (Fig 1.3) with the C program -> assembly -> binary translation (Fig 1.4) as a step-by-step animation; mechanism is layered translation.
- Wafer to yield: blank wafer -> 20 to 40 steps -> patterned wafer -> test map -> dice into dies; a 20-die wafer with 17 good dies (85% yield) is a concrete count-and-highlight visual (Fig 1.12).
- Defects and die size: one flaw kills one die; bigger die means more area lost, so cost is not linear in area (p.22).
- Technology scale: relative performance/cost climbing from 1 (vacuum tube) to 500,000,000,000 (2020 ULSI) as a logarithmic ladder (p.19, Fig 1.10).
- DRAM capacity curve: quadrupling every ~3 years for 20 years, then slowing to doubling every ~3 years (Fig 1.11).
- CPU time as a product: IC x CPI x clock cycle time, shown as three multiplying bars; A vs B example (500 ps x IC vs 600 ps x IC, ratio 1.2) (pp.31, 34).
- Clock cycle: a 4.0 GHz clock ticking every 0.25 ns (250 ps) (p.27).
- Power wall: dynamic energy when transistors switch, voltage 5 V -> 1 V, and clock rate flattening after decades of growth (pp.35–36, Fig 1.16).
- Uniprocessor vs multicore growth: 25%/yr -> 52%/yr -> 3.5%/yr curve, then a chip splitting into four cores (pp.36–37, Fig 1.17).
- Matrix-multiply speedup staircase: Python (~5 min for 960 x 960) -> C -> SIMD -> loop unrolling -> cache blocking -> OpenMP on multicore (p.42).
- Memory hierarchy pyramid: cache (SRAM), primary memory (DRAM), secondary memory (flash/disk) with size, speed and cost labels (p.17).
- Response time vs throughput: a task timeline with I/O, OS overhead and idle time vs tasks completed per hour (pp.24, 26).
