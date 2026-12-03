# Ch6 — Parallel Processors from Client to Cloud

Source: CompOrg_6_Parallel Processors from Client to Cloud.pdf (page count not stated in the export; slide-number markers up to 77 appear in the text; the text export was complete, not truncated)

Note: the text export places § labels and some slide footers inconsistently, so the grouping below is by the nearest label; boundaries are approximate. Numbers such as §6.6 and §6.7 are not present in this file.

## Sections (in lecture order)

### Opening slides (no § label)

- key concept: course title slide and scope of the file
- key facts: "Pitch deck"; "Parallel Processors from Client to Cloud"; Chia-Heng Tu, Dept. of Computer Science and Information Engineering, National Cheng Kung University; "× means not covered in this file"
- "Provide basic knowledge of parallel computing" / "ranging from small devices to large datacenters" / "These information is provided from architecture perspective"
- worked examples: none

### §6.1 Introduction

- key concept: multiprocessors connect multiple processors to get higher performance, power efficiency, availability and scalability
- key facts / definitions (verbatim):
  - Multiprocessor: "A computer system with at least two processors (e.g., four-way CPU server in img)"; a uniprocessor "has one, and is increasingly hard to find today"
  - Power efficiency: "Replace large inefficient processors with many smaller, efficient processors"; "Deliver better performance per Joule both in the large and in the small, if software can efficiently use them"
  - Availability: "If a single processor fails in a multiprocessor with n processors, these systems would continue to provide service with n – 1 processors"
  - Scalability: "Ideally, customers order as many processors as they can afford and receive a commensurate amount of performance"; "multiprocessor software must be designed to work with a variable number of processors"
  - Throughput: "High performance can mean greater throughput for independent tasks", called "task-level parallelism or process-level parallelism"
  - "Parallel processing program" = "a single program that runs on multiple processors simultaneously"
  - Clusters "can also serve equally demanding applications, e.g., search engines, Web servers, email servers, and databases"
  - Multicore: "A microprocessor containing multiple processors ("cores") in a single integrated circuit"; "Virtually all microprocessors today in desktops and servers are multicore"; multicores are often SMPs because they "usually share a single physical address space"
- Figure 6.1 (hardware/software categorization): Hardware serial (e.g., Pentium 4) handles one task at a time; hardware parallel (e.g., quad-core Xeon e5345) handles multiple tasks at a time. Software sequential (e.g., matrix multiplication); software concurrent (e.g., operating system). Compiler engineers see sequential programs (parsing, code generation, optimization); OS developers see concurrent programs (cooperating processes handling I/O events).
- Cross-references on slide: §2.11 Parallelism and Instructions (Synchronization); §3.6 Parallelism and Computer Arithmetic (Subword Parallelism); §4.11 Parallelism via Instructions; §5.10 Parallelism and Memory Hierarchies (Cache Coherence)
- worked examples: none

### §6.2 The Difficulty of Creating Parallel Processing Programs

- key concept: parallel software is the bottleneck; speedup is limited by the sequential part (Amdahl's Law from Ch. 1)
- key facts / definitions (verbatim):
  - "Parallel software is the problem"; "Too few important application programs have been rewritten to complete tasks sooner on multiprocessors"
  - "Otherwise, just use a faster uniprocessor, since it's easier!"
  - Difficulties: "Partitioning (dividing a task into sub-tasks for parallel execution)"; "Coordination (orchestrating the execution of sub-tasks)"; "Communications overhead (sending data among sub-tasks)"
  - Amdahl's Law on slide (extracted text, fraction layout lost): "Speedup = (1 − Fparallelizable) 1 \+ Fparallelizable/100 = 90"; solved as "Fparallelizable = 0.999"; "Need sequential part to be 0.1% of original time"
- worked examples on the slides:
  - Input: 90x speedup target with 100 processors vs sequential version. Result: F_parallelizable = 0.999, so sequential part is 0.1% of original time.
  - Input: 10 scalar additions plus a 10x10 matrix summation (100 additions), addition takes t. Result: 110t on one processor; 10t + 100t/10 = 20t on 10 processors, speedup 110t/20t = 5.5x.
  - Input: same workload on 40 processors. Result: 10t + 100t/40 = 12.5t, speedup 110t/12.5t = 8.8x.
  - Strong vs weak scaling example: 10 processors with 10x10 matrix gives Time = 10t + (100t/10) = 20t; 100 processors with 32x32 matrix gives Time = 10t + (1024/100)t = 20.24t.
- Strong scaling: "Get speed-up on a multiprocessor while keeping the problem size fixed"; "This is harder than the weak scaling"
- Weak scaling: "Get good speed-up by increasing the size of the problem"; "This is easier than the strong scaling"
- Slide prompts: speedup with a larger matrix (10x10 growing to 100x100) "Are the speedups getting better when a larger problem size is involved?"; refer to textbook pp. 524–525

### §6.3 SISD, MIMD, SIMD, SPMD, and Vector

- key concept: Flynn's taxonomy (1960s, "still useful today") classifies hardware by number of instruction and data streams; vector/SIMD architectures exploit data-level parallelism
- key facts / definitions (verbatim):
  - SISD: "A conventional uniprocessor has a single instruction stream and single data stream" (e.g., Intel Pentium 4)
  - MIMD: "A conventional multiprocessor has multiple instruction streams and multiple data streams" (e.g., Intel Xeon e5345)
  - SIMD: "The same instruction is applied to many data streams, as in a vector processor"; "A single SIMD instruction might add 64 numbers by sending 64 data streams to 64 ALUs"; examples: SSE/AVX instructions in x86 CPUs
  - MISD: "No examples today"; a "stream processor" could fit this category
  - SPMD: "Single Program, Multiple Data streams"; a single program runs across all processors "relying on conditional statements when different processors should execute distinct sections of code"
  - Data-level parallelism: "Parallelism achieved by performing the same operation on independent data"
  - Vector architecture: "More elegant interpretation of SIMD"; associated with Seymour Cray computers from the 1970s
  - Two variants: array processor (64 ALUs perform 64 additions simultaneously) and vector processor (pipelined ALU)
  - Vector processing steps: data collected from memory into registers; stream data from/to vector registers to units; operate sequentially in registers using pipelined execution units; results stored back to memory
  - Example: "a vector architecture might have 32 vector registers, each with 64 64-bit elements"
  - RISC-V Vector (RVV) extension: "v0 to v31: 32 × 64-element registers, (64-bit elements)"; instructions vsetvli, vfadd.vv, vfmul.vf, vle.v, vse.v
- worked examples on the slides:
  - Input: DAXPY loop Y = a × X + Y, X and Y vectors of 64 double-precision numbers. Result: conventional RISC-V code vs vector RISC-V code; "500 for conventional version vs. 7 for vector version" instructions
  - Input: conventional RISC-V code has three pipeline hazards (fadd.d waits for fmul.d; fsd waits for fadd.d; fadd.d and fmul.d wait for fld). Result: vector version stalls only on the first element of each vector, then elements flow down the pipeline
  - Input: vector lanes. Fig. 6.3(a) one add pipeline = 1 addition/cycle; Fig. 6.3(b) four lanes = 4 additions/cycle. Fig. 6.4 four-lane vector unit, each lane has an FP add, an FP multiply and a load-store unit
- Advantages stated: save instruction bandwidth and hazard checking; use memory bandwidth efficiently; energy efficiency vs scalar; "No control hazards arise from the loop branches"

### §6.4 Hardware Multithreading

- key concept: hardware multithreading lets threads share one processor's functional units; each thread keeps its own register file and program counter
- key facts / definitions (verbatim):
  - "MIMD relies on multiple processes or threads to try to keep many processors busy"
  - Fine-grained: "switches between threads on each instruction"; round-robin, skipping stalled threads; hides short and long stalls; disadvantage: "it slows down the execution of the individual threads"
  - Coarse-grain: "switches threads only on expensive stalls, such as last-level cache misses"; limited for short stalls because of "pipeline startup overhead"
  - SMT: "uses the resources of a multiple-issue, dynamically scheduled pipelined processor to exploit thread-level parallelism at the same time as it exploits instruction-level parallelism"; with register renaming and dynamic scheduling, instructions from independent threads can be issued without regard to dependences; "Does not switch resources every cycle"
- worked examples on the slides: Fig. 6.5 shows four threads on issue slots of a superscalar in four modes (no multithreading, coarse, fine, SMT); white boxes = unused issue slots. Result (qualitative): coarse leaves idle cycles from start-up; fine mostly eliminates idle cycles; SMT lets threads fill issue slots in the same cycle

### §6.5 Multicore and Other Shared Memory Multiprocessors

- key concept: shared address space SMPs; cache coherence in hardware; synchronization needed for shared data
- key facts / definitions (verbatim):
  - Shared memory multiprocessor (SMP): "A multiprocessor offers the programmer a single physical address space across all processors"; "Processors communicate through shared variables in memory"
  - "Multicore chips nearly always implement the shared memory architecture"; also called shared-address multiprocessor
  - UMA: identical processors, "Equal access and access times to memory"; sometimes called CC-UMA
  - NUMA: "Often made by physically linking two or more SMPs"; "Not all processors have equal access time to all memories"; memory access across link is slower; CC-NUMA if coherent
  - Cache coherence: "if one processor updates a location in shared memory, all the other processors know about the update"; "accomplished at the hardware level"
  - Synchronization: "Coordination is necessary while multiple processors (processes) run in parallel accessing shared data"; lock: "Only one processor at a time can acquire the lock"; RISC-V locking in Sec. 2.11
  - Reduction: "divide and conquer"; "Half the processors add pairs, then quarter the processors, etc."; synchronization between reduction steps
- worked examples on the slides:
  - Input: sum of 64,000 numbers on 64 CPUs with UMA; each processor P_n has identifier 0 ≤ P_n ≤ 63; 1000 numbers per processor. Result: initial partial sum per processor, then a reduction tree (Fig. 6.8, three steps to sum eight numbers in the illustration)
  - Input: reduction code with half = 64; Result: each round, processors with P_n < half add sum[P_n + half]; odd half handled by P0
  - Note on slide: in the "half=2" step, P0 = P0 + P2 must wait for the "half=4" updates

### §6.8 Clusters, WSC, and Other Message-Passing MPs

- key concept: message-passing multiprocessors use private address spaces and explicit communication
- key facts / definitions (verbatim):
  - "Each processor has its own private physical address" space; sharing must be explicit
  - "Multiprocessors must communicate via explicit message passing (e.g., MPI)"; "traditionally is the name of such style of computers"
  - Coordination is built in: "one processor knows when a message is sent, & the receiving processor knows when a message arrives"
  - "Clusters require local area networks to connect servers together"; "Multicore chips require on-chip networks to connect cores together"
  - Network costs: "the number of switches, the number of links on a switch to connect to the network, the width (number of bits) per link, and length of the links when the network is mapped into silicon"
- figure: Fig. 6.14 classic message-passing multiprocessor with processor-memory nodes on the interconnect
- worked examples: none

### §6.9 Introduction to Multiprocessor Network Topologies

- key concept: topology choices trade cost, latency, throughput, fault tolerance and energy
- key facts / definitions (verbatim):
  - Topologies in Fig. 6.15: Bus, Ring, 2D Mesh, N-cube (N = 3), Fully connected
  - Fig. 6.15 caption: "The Boolean n-cube topology is an n-dimensional interconnect with 2^n nodes, requiring n links per switch (plus one for the processor) and thus n nearest-neighbor nodes"
  - Network performance: "the latency on an unloaded network to send and receive a message"; "the throughput in terms of the maximum number of messages that can be transmitted in a given time period"; "Network bandwidth: the peak transfer rate of a network"; contention delays; variable performance by communication pattern
  - Fault tolerance: "systems may be required to operate in the presence of broken components"
  - "in this era of energy-limited systems, the energy efficiency of different organizations may trump other concerns"
- worked examples: none

### §6.15 Concluding Remarks

- key concept: the industry has tied its future to parallel computing; the main difficulties are software and architecture
- key facts / definitions (verbatim):
  - "Information technology industry has now tied its future to parallel computing"
  - Goal: "higher performance by using multiple processors"
  - Difficulties: "Developing parallel software"; "Devising appropriate architectures"
  - Performance evaluation for mobile and WSC: "Performance per dollar and performance per Joule"
  - "SIMD and vector operations are a good match to multimedia applications"; they are "easier for the programmer than classic parallel MIMD programming and being more energy-efficient than MIMD"; "SIMD can achieve similar performance as MIMD does"
- worked examples: none

### Appended RVV slides (no § label; after §6.15 marker in export)

- key concept: how RVV vector length and element width determine how many elements one vector operation handles
- key facts / definitions (verbatim):
  - "RVV defines 32 vector registers of size VLEN bits"; "VLEN is a constant parameter chosen by the implementor and must be a power of two"; Zv\* extensions require VLEN to be at least 64 or 128
  - "ELEN is a constant parameter chosen by the implementor"; "8 ≤ SEW ≤ ELEN ≤ VLEN"; Zv\* constrain ELEN to at least 32 or 64
  - vtype: "sew: Standard Element Width"; "lmul = 2^k where -3 ≤ k ≤ 3 (i.e., lmul ∈ {1/8, 1/4, 1/2, 1, 2, 4, 8})"
  - vl: "Vector Length (not to be confused with VLEN!)"; "0 ≤ vl ≤ vlmax(sew, lmul)"
  - "vlmax(sew, lmul) = (VLEN / sew) × lmul"
  - Tail policies: tail undisturbed (tail elements left unmodified) or tail agnostic (may be left unmodified or set to all 1s)
  - Length multiplier: "lmul > 1 the operation uses a vector group of lmul vector registers"; example groups: 16 groups of lmul = 2 (v0, v2, ... v30); 8 groups of lmul = 4; 4 groups of lmul = 8
- worked examples on the slides (VLEN = 128 bits):
  - Input: sew = 64, lmul = 1. Result: vlmax = 2 (0 ≤ vl ≤ 2)
  - Input: sew = 32, lmul = 1. Result: vlmax = 4
  - Input: sew = 16, lmul = 1. Result: vlmax = 8
  - Input: sew = 16, lmul = 2. Result: vlmax = 16
  - Input: sew = 32, lmul = 2. Result: vlmax = 8
  - Input: sew = 16, lmul = 1/2. Result: vlmax = 4, same as sew = 32, lmul = 1
  - Input: vadd.vv v6, v4, v5 with vl = 3 at sew = 32, lmul = 1. Result: elements 0–2 operated, element 3 is a tail element

## Ideas that would explain well as a 45–75 s animated video

- Amdahl's Law limit: a sequential fraction shrinking the speedup; the slide's 0.999 / 0.1% result makes a clear number-driven scene. Why visual: a bar of work with a thin sequential sliver that caps the speedup as processors grow.
- 10 vs 40 processors on the 110t workload: 5.5x vs 8.8x, then 10t + 100t/N. Why visual: a before/after bar of parallel work divided across N workers.
- Strong vs weak scaling: 20t (10 processors, 10x10) vs 20.24t (100 processors, 32x32). Why visual: same time shown as problem size grows with processor count.
- Vector lanes: 1 vs 4 additions per cycle (Fig. 6.3). Why visual: a lane diagram filling in parallel.
- SISD / SIMD / MIMD / MISD grid: instruction and data streams as a 2x2 classification with the slide's examples. Why visual: a sorting of streams into four boxes.
- Vector vs scalar DAXPY loop: 500 vs 7 instructions. Why visual: an instruction counter or a fetch stream that collapses into one vector instruction.
- Issue-slot diagram for coarse, fine and SMT (Fig. 6.5): which threads fill which slots per cycle. Why visual: a grid of slots filling over time.
- Reduction tree for summing partial sums across processors (half = 64, 32, ...): each step halves the active processors. Why visual: a tree collapsing step by step.
- UMA vs NUMA access: equal vs slower cross-link access. Why visual: processors and memory blocks with link latency shown as distance.
- Network topologies (bus, ring, 2D mesh, n-cube, fully connected) from Fig. 6.15: link counts per node. Why visual: five small diagrams morphing between topologies.
- RVV vlmax = (VLEN / sew) × lmul: a 128-bit register divided into elements as sew and lmul change. Why visual: a register bar re-dividing into more or fewer cells.
