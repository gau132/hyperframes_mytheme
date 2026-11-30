# Ch5 — Large and Fast: Exploiting Memory Hierarchy

Source: CompOrg_5_Large and Fast-Exploiting Memory Hierarchy_20240529.pdf (71 slides, per last slide number in extracted text; full text retrieved, not truncated; some slide text is garbled by extraction and is marked below)

## Sections (in lecture order)

### Title slide (Chia-Heng Tu, Dept. of Computer Science and Information Engineering, National Cheng Kung University)

- key concept: Course pitch deck for the memory-hierarchy chapter.
- key facts / numbers / formulas exactly as on the slides: none.
- worked examples on the slides: none.

### Opening slides (no heading on the slides; deck is labelled "Pitch deck")

- key concept: Programmers want unlimited fast memory; the hierarchy creates that illusion; locality makes it work.
- key facts / numbers / formulas exactly as on the slides:
  - "The principle of locality states that programs access a relatively small portion of their address space at any instant of time"
  - Temporal locality: "Items accessed recently are likely to be accessed again soon" (e.g., instructions in a loop, the loop index variable, induction variables)
  - Spatial locality: "Items near those accessed recently are likely to be accessed soon" (e.g., sequential instruction access, nearby elements of a data array)
- worked examples on the slides: none.

### §5.1 Introduction

- key concept: Computers implement memory as a hierarchy of levels with different speeds and sizes; faster levels are smaller and more expensive per bit.
- key facts / numbers / formulas exactly as on the slides:
  - Data arrangement (top to bottom): store everything on disk; copy recently accessed (and nearby) items from disk to DRAM (main memory); copy more recently accessed items from DRAM to SRAM (cache attached to CPU).
  - Hit: "access satisfied by upper level". Hit ratio: "#hits/#accesses"
  - Miss: "block copied from lower level". Miss ratio: "#misses/#accesses = 1 – hit ratio"
  - "Hit time is far less than miss penalty"; "Improve hit rate"
  - "In most systems, the memory is a true hierarchy, meaning that data cannot be present in level i unless they are also present in level i + 1"
  - Block/line: "the minimum unit of information that can be either present or not present in the two-level hierarchy"; usually an entire block is transferred between levels.
  - Figure 5.3 caption: structure where "as the distance from the processor increases, so does the size."
- worked examples on the slides: none.

### §5.2 Memory Technologies

- key concept: Four technologies build the hierarchy: SRAM (caches), DRAM (main memory), flash (secondary memory in personal mobile devices), magnetic disk (largest, slowest level in servers).
- key facts / numbers / formulas exactly as on the slides:
  - "Ideal memory": access time of SRAM, capacity and cost/GB of disk.
  - Flash "may lead to a new level in the storage hierarchy for desktop and server computers" (figure 5.1 caption).
- worked examples on the slides: none.

### §5.3 The Basics of Caches

- key concept: Where a block may live in a cache (direct-mapped, set-associative, fully associative), how a hit is found (tag + valid bit), and how misses are handled.
- key facts / numbers / formulas exactly as on the slides:
  - Direct-mapped mapping: "Block Address modulo Number of Blocks in the Cache"; "use low-order address bits"
  - Tag: "the upper portion of the address, corresponding to the bits that are not used as an index into the cache"
  - Valid bit: "Add a valid bit to indicate whether an entry contains a valid address (1)"; if 0, "there cannot be a match for this block"
  - 1,024-block example: cache block index is 10 bits (2^10 = 1,024 blocks); cache tag is the upper 20 bits (= 32 − 10 − 2); byte offset 2 bits.
  - Cache size formula: "4,096 (cache entries) * [1 (valid bit) + 17 (tag) + 32*2 (data)]" = 335,872 bits.
  - Bit breakdown for 32-bit address, 4,096 entries, 2-word blocks: byte offset 3 bits (2 words = 8 bytes = 2^3); index 12 bits (4,096 = 2^12); tag 17 bits (32 − 3 − 12); cache entry size 82 bits (1 + 17 + 32\*2).
  - Miss handling (instruction cache): (1) send original PC to memory; (2) read and wait; (3) write cache entry with data, upper address bits into tag, set valid bit; (4) restart instruction fetch.
  - Write-through: "writes always update both the cache and the next lower level of the memory hierarchy"
  - Write-back: "Need a dirty bit for each block (next to the Valid Bit)"; dirty block is written back when replaced.
  - Write allocate vs no write allocate: "It is a common practice that write-through cache adopts no write allocate policy; write-back cache uses write allocate policy."
  - Split cache: separate I-cache and D-cache operating in parallel.
  - Read steps: send address (from PC for instruction, from ALU for data); on hit, block index field controls multiplexor to select the word; on miss, fetch from memory, write into cache, then read it to fulfill the request.
- worked examples on the slides:
  - Nine references (addresses) 10110, 11010, 10110, 11010, 10000, 00011, 10000, 10010, 10000 into an empty eight-block cache (index = low-order 3 bits). Results as listed on the slide, in order: 10110 miss; 11010 miss; 10110 hit; 11010 hit; 10000 miss; 00011 miss; 10000 hit; 10010 miss; 10000 hit.
  - Eighth reference: 10010 (address 18) is brought into block 010, replacing 11010 (address 26); "a reference to 11010 will cause a subsequent miss."
  - Direct-mapped 32-bit example: index 010 holds tag 10, corresponds to address 10010two.
  - Intrinsity FastMATH 16 KB cache (Fig. 5.12): 256 blocks × 16 words per block; 32-bit address; tag 18 bits, index 8 bits, block offset bits 5–2 (4 bits, 16-to-1 mux).
  - Block-size trade-off (Fig. 5.11): miss rate can go up if block size is too large relative to cache size; miss penalty grows with block size.
  - Write-through CPI example: base CPI = 1, 10% of instructions are stores, write to memory takes 100 cycles → "Effective CPI = 1 + 0.1×100 = 11".
  - Embedded MIPS processor: 12-stage pipeline; split cache, each 16 KB (256 blocks × 16-word blocks); D-cache write-through or write-back (OS decides); one-entry write buffer; SPEC2000 miss rates: I-cache 0.4%, D-cache 11.4%, weighted average 3.2%.
  - Written as "Assume" items: none beyond those above.

### §5.4 Measuring and Improving Cache Performance

- key concept: CPU time includes memory stall cycles; AMAT evaluates designs; two ways to improve performance: reduce miss rate and reduce miss penalty (multilevel caching).
- key facts / numbers / formulas exactly as on the slides:
  - "CPU time = CPU execution cycles + Memory stall cycles × Clock cycle time"
  - "Memory stall cycles = Memory accesses / Program × Miss rate × Miss penalty"
  - "= Instructions / Program × Misses / Instruction × Miss penalty"
  - "This equation merges the reads/writes into a single equation"; "It ignores the write buffer stall cycles" (see p. 413–414 of textbook)
  - "AMAT = Hit time + Miss rate × Miss penalty"
  - Two techniques: (1) reduce miss rate by reducing contention for the same cache location; (2) reduce miss penalty by adding a level to the hierarchy (multilevel caching, "first appeared in '90s").
- worked examples on the slides:
  - Ideal vs actual CPI: ideal CPI 2; I-cache miss rate 2%; D-cache miss rate 4%; miss penalty 100 cycles; loads and stores are 36% of instructions. Input: total instruction count I. Result: I-cache miss cycles I × 0.02 × 100 = 2I; D-cache I × 0.36 × 0.04 × 100 = 1.44I; total stall 3.44I; Actual CPI = 2 + 2 + 1.44 = 5.44; "Actual processor is 2.72 times slower than ideal processor" (5.44/2 = 2.72).
  - AMAT: CPU with 1 ns clock cycle time, hit time = 1 cycle, miss penalty = 20 cycles, I-cache miss rate = 5%. Result: "AMAT = 1 + 0.05 × 20 = 2ns (2 clock cycles)".
  - Two-level cache: base CPI = 1, clock 4 GHz (0.25 ns per cycle), main memory access 100 ns (includes all miss handling), miss rate per instruction 2%. Miss penalty = 100 ns / 0.25 ns = 400 cycles; effective CPI = 1 + 0.02 × 400 = 9.
  - Adding L2: L2 access time 5 ns for hit/miss; L2 reduces miss rate to memory to 0.5%. L1-miss/L2-hit penalty = 5 ns / 0.25 ns = 20 cycles; L1 and L2 miss penalty = 400 cycles. Effective CPI = 1 + 0.02 × 20 + 0.005 × 400 = 3.4. Performance ratio = 2.6 (= 9 / 3.4).
  - Design goals (slide text): Level-1 cache focuses on minimal hit time; Level-2 cache focuses on low miss rate; L1 usually smaller than a single cache; L1 block size smaller than L2 block size.
  - Out-of-order CPUs can execute independent instructions during cache misses; "No general way to calculate overlapped miss latency" (requires simulation).
- Note: slide text for the "Miss" sub-bullet on the instruction-cache-miss slide is garbled in extraction ("A that are request not cannot present for be data filled..."); the intent is the standard cache-miss definition, but the slide wording itself is not recoverable from this text.

### §5.4 Measuring and Improving Cache Performance (continued: placement slides, no separate heading on the slides)

- key concept: Placement is a spectrum from direct mapped (1-way) to fully associative; set-associative balances hardware cost and miss rate.
- key facts / numbers / formulas exactly as on the slides:
  - Fully associative: "a block in memory may be associated with any entry in the cache"; "Thus, it requires all entries to be searched at once"; comparators "significantly increase the hardware cost," practical "only for caches with small numbers of blocks."
  - N-way set associative: "Calculate which set for a block: #Block number modulo #Sets in cache"; search all entries (tags) in a set in parallel with N comparators.
  - Set-associative variants: "One-way set associative cache (direct-mapped cache)"; "A fully associative cache with m entries (is a m-way set associative cache)".
  - Fig. 5.14 caption (block 12, 8-block cache): direct-mapped index is 12 modulo 8 = 4; two-way set index is 12 mod 4 = 0; fully associative: any of the eight blocks.
  - Fig. 5.15 caption: "The total size of the cache in blocks is equal to the number of sets times the associativity."
  - Fig. 5.18: four-way set-associative cache requires four comparators and a 4-to-1 multiplexor.
- worked examples on the slides:
  - Given a 2-way cache with 8 entries, cache set for block address 12: total entries = 8; blocks per set = 2; cache sets = 4; 12 % 4 = 0; block 12 goes to Set 0.
  - Cache of 1K blocks, 4-byte (one-word) blocks, 4-way: 1,024 blocks / 4 ways = 256 sets; index bits 8 (256 = 2^8); byte offset 2; tag bits 22 (32 − 8 − 2).
  - Address-sequence trace, four-block caches, block addresses 0, 8, 0, 6, 8:
    - Direct-mapped (4 blocks; index = block address % 4): 5 misses. Trace: 0 miss (Mem[0]); 8 miss (Mem[8]); 0 miss (Mem[0]); 6 miss (index 2, Mem[0] and Mem[6]); 8 miss (Mem[8], Mem[6]).
    - Two-way set associative with LRU (two sets; set = block % 2): 4 misses and 1 hit. Trace per slide: 0 miss; 8 miss; 0 hit; 6 miss; 8 hit. (Slide's final hit is on 8 and Set 0 is full at the third access.)
    - Fully associative (single set of four blocks, LRU): 3 misses and 2 hits. "Mem[8] is replaced with the incoming block Mem[6]" (LRU block was Mem[8]).
  - Unanswered on slide: "What are the misses when the access sequence is 21, 22, 23, 24, 25?" (no result given on the slide).
- Note: the two-way trace line on the slide is partly garbled in extraction; the per-access results above follow the table text that is legible.

### §5.4 Measuring and Improving Cache Performance (continued: replacement slides, no separate heading on the slides)

- key concept: When a miss occurs, the replacement choice depends on placement; LRU is common; write policy is write-through or write-back.
- key facts / numbers / formulas exactly as on the slides:
  - "in a direct-mapped cache, the requested block can go in exactly one position"; "in an associative cache, we have a choice of where to place"; "in a fully associative cache, all blocks are candidates for replacement"
  - LRU: "The block replaced is the one that has been unused for the longest time"; "Complex and costly hardware for high associativity (> 4 sets)"; approximated via, e.g., 1 reference bit.
  - Random: "Performance close to LRU"; "for a two-way set-associative cache, random replacement has a miss rate about 1.1 times higher than LRU replacement."
  - For virtual memory: LRU approximation with hardware support; "Only write-back is feasible because of the long latency of a write to the lower level of the hierarchy."
- worked examples on the slides: none beyond the LRU trace above.

### §5.4 Measuring and Improving Cache Performance (closing slides on miss penalty; no separate heading)

- key concept: As CPU performance rises, miss penalty matters more; cache behavior cannot be ignored in evaluation.
- key facts / numbers / formulas exactly as on the slides:
  - "When CPU performance increased, miss penalty becomes more significant"; "Cannot neglect cache behavior when evaluating system performance."
- worked examples on the slides: none.

### §5.8 A Common Framework for Memory Hierarchies

- key concept: All hierarchy schemes are variations on set-associative placement; four key design questions.
- key facts / numbers / formulas exactly as on the slides:
  - "Different schemes can be thought of as variations on a set-associative scheme where the number of sets and the number of blocks per set varies."
  - Q1 Where can a block be placed? Direct mapped (one place), set-associative (a few places), fully associative (any place).
  - Q2 How is a block found? Four methods: indexing (direct-mapped), limited search (set-associative), full search (fully associative), separate lookup table (page table).
  - Q3 What block is replaced on a miss? Typically LRU or random.
  - Q4 How are writes handled? Write-through or write-back at each level.
  - "Higher associativity reduces miss rate. But, increases complexity, cost, and access time."
  - Fig. 5.33: typical values as of 2020 for key quantitative parameters (values not reproduced in extracted text).
  - Set-associative placement "is often used for caches and TLBs"; "Full associativity is beneficial" for virtual memory because misses are very expensive.
  - "Only write-back is feasible" for virtual memory.
- Miss categories (Fig. 5.35 region):
  - Compulsory misses: "cold-start misses" — "misses that are caused by the first access to a block that has never been in the cache"; compulsory miss component is 0.006% in the Fig. 5.35 data.
  - Capacity misses: "caused when the cache cannot contain all the blocks needed during execution of a program. Capacity misses occur when blocks are replaced and then later retrieved."
  - Conflict misses: "misses in a direct-mapped or set-associative cache ... eliminated in a fully associative cache of the same size"; also called collision misses.
  - Coherence misses: "Happens in a multicore processor."
- Figure 5.36 design trade-offs (as shown in slide table):
  - Increase cache size: decreases capacity misses; may increase access time.
  - Increase associativity: decreases conflict misses; may increase access time.
  - Increase block size: decreases compulsory misses; increases miss penalty; for very large block size may increase miss rate due to pollution.
- worked examples on the slides: none beyond the above.

### Blocked algorithms (no slide heading; follows the two-level cache slides, before §5.8)

- key concept: Reorder array accesses (blocking) so accesses stay within cache-resident submatrices, improving temporal and spatial locality.
- key facts / numbers / formulas exactly as on the slides:
  - DGEMM inner loop shown as C code: `cij += A[i+k*n] * B[k+j*n]` with `for k`, `for j`; "C[i][j] = cij".
  - Capacity misses: "the total number of memory words accessed is 2N^3 / BLOCKSIZE + N^2"; "Originally, 2N^3 + N^2 memory words are accessed for N^3 operations."
  - "This total is an improvement by about a factor of BLOCKSIZE"; "blocking can improve performance by 2x (to 10x)" depending on computer and matrix size.
  - "If it can hold all three N-by-N matrices, then all is well, provided there are no cache conflicts."
  - "Blocked code enjoys both spatial and temporal locality."
- worked examples on the slides: Figure 5.22 shows access ages for BLOCKSIZE = 3 (fewer elements accessed than Figure 5.20, N = 6, i = 1).

### §5.9 Using a Finite-State Machine to Control a Simple Cache

- key concept: Listed as a section on the slides; contents NOT covered in this lecture.
- key facts / numbers / formulas exactly as on the slides: none (slide states "Because of time limitation, the contents are not covered...").
- worked examples on the slides: none.

### §5.10 Parallelism and Memory Hierarchy: Cache Coherence

- key concept: Caching shared data in a common physical address space for a multiprocessor on a single chip; snooping protocols.
- key facts / numbers / formulas exactly as on the slides: "Sec. 5.10 is important as the multicore processors are prevalent nowadays"; described as an advanced topic often covered in a graduate course.
- worked examples on the slides: none. Listed as not covered in lecture ("if you are interested in this topic" — reading).

### §5.16 Fallacies and Pitfalls

- key concept: Listed for optional reading.
- key facts / numbers / formulas exactly as on the slides: "It will be useful if you have some time to read this section."
- worked examples on the slides: none.

### §5.17 Concluding Remarks

- key concept: Fast memories are small, large memories are slow; caching gives the illusion of fast, large memory; design is critical for multiprocessors.
- key facts / numbers / formulas exactly as on the slides:
  - "Fast memories are small, large memories are slow"
  - "Principle of locality: Programs use a small part of their memory space frequently"
  - Memory hierarchy: "L1 cache ↔ L2 cache ↔ … ↔ DRAM memory ↔ disk"
  - "Memory system design is critical for multiprocessors"
- worked examples on the slides: none.

## Ideas that would explain well as a 45–75 s animated video

- Locality and the hierarchy (Fig. 5.3 / 5.1): a pyramid where levels get smaller and faster toward the CPU; a request walks down the levels and a block is copied upward. Visual because it is a movement of blocks between levels.
- Direct-mapped address split and hit/miss check (Fig. 5.10 / 5.9): a 32-bit address splits into tag / index / offset; index picks the cache row, tag compare plus valid bit gives hit or miss. Visual because the bit-field split and comparison are a step-by-step process.
- The nine-reference trace (Fig. 5.9 sequence): an 8-row cache filling in, with miss/hit labels per reference and the 10010 replacing 11010 conflict. Visual because the cache state changes per access.
- Placement spectrum (Fig. 5.14 / 5.15): the same 8 blocks shown as direct-mapped, 2-way, 4-way and fully associative; block 12 lands in row 4, set 0, or anywhere. Visual as a before/after of the same block in four layouts.
- LRU replacement trace (block sequence 0, 8, 0, 6, 8): 3 policies side by side; direct-mapped 5 misses, 2-way 4 misses, fully associative 3 misses. Visual as a counted comparison.
- Write-through vs write-back (write buffer, dirty bit): a write going to cache and memory vs only cache with a dirty bit set and written on eviction. Visual as a data-flow process.
- Stall arithmetic (CPI 2 → 5.44, 2.72x slower): a bar showing ideal CPI vs memory stall contribution. Visual as a number comparison.
- Two-level cache (CPI 9 → 3.4, 2.6x): a stacked bar or timeline showing L1 hit, L1 miss / L2 hit (20 cycles), and L1+L2 miss (400 cycles). Visual as a before/after with a clear ratio.
- Blocked matrix multiply (2N^3 + N^2 vs 2N^3/BLOCKSIZE + N^2): tile of the C, A, B matrices being walked in small squares; visual as an access-pattern animation.
