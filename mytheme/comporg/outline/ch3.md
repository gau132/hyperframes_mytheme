# Ch3 — Arithmetic for Computers

Source: CompOrg_3_Arithmetic for Computers.pdf (about 54 slides, from the slide-number footer; the Drive text export does not show a page count directly)

Note: the Drive text export is complete (it ends at the references block), not truncated. Some extracted text is garbled or inconsistent; those spots are flagged inline as "[as extracted]".

## Sections (in lecture order)

### Cover and objectives (unnumbered: "Pitch deck", "To understand ...", "To show how ...")

- key concept: learn how computers represent real numbers, the arithmetic algorithms, the hardware that implements them, and what this means for instruction sets.
- key facts / numbers / formulas exactly as on the slides:
  - "To understand ... the representation of real numbers, arithmetic algorithms, hardware that follows these algorithms, and the implications of all this for instruction sets"
  - "To show how this knowledge to make arithmetic-intensive programs go much faster"
- worked examples on the slides: none.

### §3.1 Introduction

- key concept: when addition/subtraction can overflow, based on operand signs.
- key facts / numbers / formulas exactly as on the slides:
  - "Overflow cannot occur when adding operands with different signs, since the sum must be no larger than one of the operands (if the operands fit in 32 bits)"
  - "Overflow occurs if the result is out of range"
  - Adding +num and –num: no overflow. Adding two +num: overflow if result sign is 1. Adding two –num: overflow if result sign is 0.
- worked examples on the slides:
  - Example of 7 + 6 (binary addition with carries, Figure 3.1). Rightmost bit 1+0 gives sum 1, carry 0; next 0+1+1 gives sum 0, carry 1; next 1+1+1 gives sum 1, carry 1; fourth bit 1+0+0 gives sum 1, no carry.

### §3.2 Addition and Subtraction

- key concept: subtraction is done by negating the second operand and adding (two's complement); overflow rules differ for subtraction.
- key facts / numbers / formulas exactly as on the slides:
  - "Concept: negate the second operand, and add"
  - "E.g., c-b = c +(-b)"
  - "Overflow cannot occur when the signs of the operands are the same" (for addition, as written on the slide's bullet under the example)
  - Subtraction: two +num or two –num: no overflow. +num minus –num (e.g., 8 – (-2)): overflow if result sign is 1 (<0). –num minus +num: overflow if result sign is 0 (>=0).
  - Unsigned overflow: addition has overflowed if the sum is less than either addend; subtraction has overflowed if the difference is greater than the minuend.
  - Overflow handling in multimedia: "Saturating operations"; on overflow the result is the largest representable value; compare with 2's-complement modulo arithmetic.
- worked examples on the slides:
  - 7 + (-6) in 32-bit two's complement: +7 = 0000 0000 … 0000 0111; –6 = 1111 1111 … 1111 1010; +1 gives 0000 0000 … 0000 0001 (sum 1 after the +1 for negation).
  - Example in slide text: 8 – (-2) falls under "subtracting +num from –num" in the overflow rules (no separate numeric result shown).

#### ALU construction (unnumbered slides; first bullet: "ALU is hardware that performs addition, subtraction, and usually logical operations, such as AND and OR")

- key concept: a 32-bit ALU is built from 1-bit ALUs chained by carry, with an Operation signal selecting the function.
- key facts / numbers / formulas exactly as on the slides:
  - Inputs a, b, CarryIn; outputs Sum, CarryOut.
  - CarryOut = (b ‧ CarryIn)+(a ‧ CarryIn)+(a ‧ b)+(a ‧ b ‧ CarryIn) [quoted as written on the slide]
  - "CarryOut is the CarryIn of the next bit"
  - A 2-input adder with only a and b inputs is called a (2,2) adder or half-adder; the 3-input version is a (3,2) full adder.
  - "The Operation signal controls the action to be performed."
  - "The full 32-bit ALU is created by connecting adjacent 1-bit ALUs"; this organization is called ripple carry.
  - Slide points to Sec. A.5 for subtraction (Fig. A.5.9) and overflow handling (Fig. A.5.10), and a 32-bit ALU with the new 1-bit-ALU design (Fig. A.5.11).
- worked examples on the slides: none (figures only: A.5.1 AND/OR unit, A.5.2 1-bit adder, A.5.3 I/O specification, A.5.6 1-bit ALU, A.5.7 32-bit ripple-carry ALU).

### §3.3 Multiplication

- key concept: shift-and-add; the product is wider than its operands.
- key facts / numbers / formulas exactly as on the slides:
  - Procedure: "1. take the digits of the multiplier one at a time from right to left, 2. multiply the multiplicand by the single digit of the multiplier, and 3. shift the intermediate product one digit to the left of the earlier intermediate products"
  - "The length of product is n+m bits long, given the length of the multiplication of an n-bit multiplicand and an m-bit multiplier (if the sign bits are ignored)"
  - First hardware version (Fig. 3.3): the Multiplicand, ALU and Product registers are 64 bits wide; the Multiplier register is 32 bits.
  - Algorithm steps (Fig. 3.4): if Multiplier0 = 1, add the multiplicand to the product; shift the multiplicand left; shift the multiplier right. "These three steps are repeated 32 times."
  - Multiply instructions: mul (lower 32 bits of the 64-bit product); mulh (upper 32 bits, both signed); mulhu (upper 32 bits, both unsigned); mulhsu (upper 32 bits, one signed and one unsigned). "Use mulh result to check for 64-bit overflow."
  - Code sequence for unsigned product: `mulh rdh, rs1, rs2` then `mul rdl, rs1, rs2`.
  - Slide cites p. 198-199 of the textbook for details.
- worked examples on the slides:
  - 0010 × 0011 = 0000110 (2 × 3 = 6, shown as partial products 0010 and 0010 shifted, summed to 0000110).
  - 4-bit multiplier, 8-bit ALU/multiplicand/product trace, iterations 1 to 4 (Multiplier0 values as shown on the slides; the final product is 0000 0110 after the trace).

### §3.4 Division

- key concept: long division; n-bit operands give an n-bit quotient and remainder.
- key facts / numbers / formulas exactly as on the slides:
  - "Exam if divisor is equal to 0" (as written; "Check if divisor is 0" intended)
  - Long division: "If bit len(divisor) ≤ len(dividend): 1 bit in quotient, subtract. Otherwise: 0 bit in quotient, bring down next dividend bit."
  - "Restoring division (for HW impl.): do the subtract, and if remainder goes < 0, add divisor back"
  - Signed division: "Divide using absolute values; adjust sign of quotient and remainder as required"
  - "n-bit operands yield n-bit quotient and remainder"
  - Four instructions: div, rem (signed); divu, remu (unsigned).
- worked examples on the slides: a long-division figure with dividend 1001010 and divisor 1000 (binary), quotient 10, remainder 10 (figure).

### §3.5 Floating Point

- key concept: fixed-width representation trades fraction size against exponent size; IEEE 754 single and double precision.
- key facts / numbers / formulas exactly as on the slides:
  - Scientific notation examples: –2.34 × 10^6; +0.002 × 10^–4; +987.02 × 10^9.
  - Binary form: "±1.xxxxxxx_two × 2^yyyy"; example 1.0_two × 2^–1.
  - Floating-point form: "(-1)^S × F × 2^E"
  - Single-precision fields: S (1 bit), exponent 8 bits, fraction 23 bits. Double: exponent 11 bits, fraction 52 bits.
  - Value formula (slide): (–1)^S × (1 + Fraction) × 2^(Exponent – Bias)
  - "Bias for single precision: 127, for double precision: 1203 [as extracted; standard double bias is 1023, verify on slide]"
  - Hidden bit: "Significand = 1 + Fraction"; 24 bits in single precision, 53 bits in double precision.
  - Normalized significand: 1.0 ≤ |significand| < 2.0.
  - Reserved exponents: 00000000 and 11111111 (single).
  - Single smallest: ±1.0 × 2^–126 ≈ ±1.2 × 10^–38. Single largest: ±2.0 × 2^+127 ≈ ±3.4 × 10^+38.
  - Double smallest: ±1.0 × 2^–1022 ≈ ±2.2 × 10^–308. Double largest: ±2.0 × 2^+1023 ≈ ±1.8 × 10^+308.
  - Special values: exponent all 1s and fraction 0 gives ±∞ (e.g., F + (+∞) = +∞, F/∞ = 0). Exponent all 1s and fraction nonzero gives NaN (e.g., 0.0/0.0). Exponent all 0s and fraction nonzero gives denormalized numbers (see Elaboration, p. 233). Zero is represented in IEEE 754 format.
  - IEEE 754-2008 adds half precision (1 sign, 5 exponent with bias 15, 10 fraction) and quadruple precision (1 sign, 15 exponent with bias 262,143, 112 fraction).
  - Overflow: a positive exponent too large for the exponent field. Underflow: a negative exponent too large for the exponent field.
  - Single-precision overflow/underflow test: -126 ≦ Exponent ≦ 127.
  - Floating-point addition steps: (1) match exponents by shifting the significand of the smaller number; (2) add significands; (3) normalize and check overflow/underflow; (4) round, and repeat step 3 if the result is unnormalized.
  - Rounding as written on the slide: "Round up: truncates the digit if 0 ≦ the digit to the right ≦ 4, and Round down: add 1 to the digit if 5 ≦ the number to the right ≦ 9" [as extracted: the two descriptions are swapped relative to their names; verify on slide]
  - Hardware: FP adder is much more complex than the integer adder; usually takes several cycles and can be pipelined. Block diagram (Fig. 3.15) has four steps, with a small ALU for the exponent difference and a big ALU for the significands.
  - FP multiplication steps: (1) add exponents; (2) multiply significands; (3) normalize and check overflow/underflow; (4) round; (5) sign is positive if the operands have the same sign, otherwise negative.
  - Guard, round and sticky bits: guard = first of two extra bits kept during intermediate calculations; round = the second extra bit; sticky = set when there are nonzero bits to the right of the round bit.
  - Rounding modes (IEEE 754): round toward +∞, round toward −∞, truncate, round to nearest even. "Java only supports the fourth mode above."
  - "ulp" (units in the last place): number of bits in error in the least significant bits of the significand. "IEEE 754 guarantees ½ ulp."
  - RISC-V FP registers: 32 separate registers f0..f31; f0 is not hard-wired to 0. Single-precision value is the lower 32 bits of a double-precision register. Benefits: twice as many registers without more instruction bits, twice the register bandwidth, customizable for FP.
  - FP instructions: loads/stores flw, fsw (single), fld, fsd (double); arithmetic fadd.s, fsub.s, fmul.s, fdiv.s, fsqrt.s and the .d forms; comparisons feq.s, flt.s, fle.s (and .d); the result is 0 or 1 in an integer register, then use beq/bne to branch.
  - FP arithmetic hardware usually supports add, subtract, multiply, divide, reciprocal, square root, and FP ↔ integer conversion.
- worked examples on the slides:
  - Fig. 3.13 / slide: -0.75_ten = -0.11_two = -1.1_two × 2^–1. Single precision: S = 1; Fraction = 1000…00; Exponent = –1 + 127 = 126 = 0111 1110_two. 32-bit pattern 1011 1111 0100 0000 … 0000. (Slide says "check the bit form of -0.75 in double precision by yourself".)
  - Binary add (4-bit): 0.5_ten (1.000_2 × 2^–1) + (–0.4375_ten) (–1.110_2 × 2^–2). Step 1: shift smaller to get –0.111_2 × 2^–1. Step 2: 1.000_2 + (–0.111_2) = 0.001_2 × 2^–1. Step 3: normalize to 1.000_2 × 2^–4. Step 4: round, no change = 0.0625_ten.
  - Decimal add (4-digit): 9.999_ten × 10^1 + 1.610_ten × 10^–1. Align: 9.999 + 0.016 = 10.015 × 10^1; normalize 1.0015 × 10^2; round 1.002 × 10^2.
  - Binary multiply (4-bit): 0.5_ten × (–0.4375_ten). Exponent: –1 + –2 = –3; biased 124. Significands 1.000_2 × 1.110_2 = 1.110_2; result –1.110_2 × 2^–3 = –0.21875_ten.
  - Decimal multiply (4-digit): 1.110 × 10^10 × 9.200 × 10^–5. Exponent 10 + (–5) = 5; significand 1.110 × 9.200 = 10.212, normalize 1.0212 × 10^6, round 1.021 × 10^6; sign +.
  - Fahrenheit to Celsius: C code `float f2c (float fahr) { return ((5.0/9.0)*(fahr - 32.0)); }` and the compiled RISC-V sequence (flw, fdiv.s, fsub.s, fmul.s, jalr). Slide shows the instruction listing.
  - Guard/round example (3 significant digits): 2.3400_ten + 0.0256_ten = 2.3656 → 2.37 with guard/round; without them 0.02 + 2.34 = 2.36, which is 1 ulp off.
  - Non-associativity example: (x+y)+z = 1.0 but x+(y+z) = 0.0 (x = -1.50E+38, y = 1.50E+38, z = 1.0).

### §3.6 Parallelism and Computer Arithmetic: Subword Parallelism

- key concept: a wide adder can be partitioned to run several short operations at once (SIMD / data-level parallelism).
- key facts / numbers / formulas exactly as on the slides:
  - "By partitioning a 128-bit adder, a processor could use parallelism to perform simultaneous operations on short vectors of sixteen 8-bit operands, eight 16-bit operands, four 32-bit operands, or two 64-bit operands."
  - "The cost of such partitioned adders was small yet the speedups could be large."
  - Also called data-level parallelism, vector parallelism, or Single Instruction, Multiple Data (SIMD). Slide says SIMD is introduced in Sec. 6.6; read Sec. 3.7–3.8 for now.
  - Slide notes many graphics and audio applications apply the same operation to vectors of data.
- worked examples on the slides: none.

### Right and arithmetic shifts (unnumbered slide, between §3.6 and §3.9; first bullet "Is a right shift the same as an integer division by a power of 2?")

- key concept: right shift equals division by a power of 2 for unsigned values only; signed values need arithmetic shift.
- key facts / numbers / formulas exactly as on the slides:
  - "Just as a left shift instruction can replace an integer multiply by a power of 2"
  - "Yes, but the statements only holds for unsigned integers"
  - "Right shift: the sign bit (shifted bits) is filled with 0"; "Arithmetic right shift: replicate the sign bit"
- worked examples on the slides:
  - –5 / 4 = –1. Logical right shift of 1111 1011_two by 2 gives 0011 1110_two = +62 (wrong). Arithmetic right shift gives 1111 1110_two = –2 (slide marks this as the wrong answer for the division).

### §3.9 Fallacies and Pitfalls

- key concept: floating-point addition is not associative, so parallel sums can differ from sequential ones.
- key facts / numbers / formulas exactly as on the slides:
  - "Floating-point addition is not associative! because floating-point numbers are approximations of real numbers and because computer arithmetic has limited precision"
  - "Parallel programs may interleave operations in unexpected orders"; "Need to validate parallel programs under varying degrees of parallelism"
  - Slide: "(x+y)+z != x+(y+z)"
  - OS scheduler may use a different number of processors, so FP sums can be computed in different orders.
  - "Programmers who write parallel code with floating-point numbers need to verify whether the results are credible, even if they don't give the exact same answer as the sequential code."
- worked examples on the slides: x = -1.50E+38, y = 1.50E+38, z = 1.0; (x+y)+z = 1.0; x+(y+z) = 0.0.

### §3.10 Concluding Remarks

- key concept: computer number systems are finite; bit patterns have no inherent meaning.
- key facts / numbers / formulas exactly as on the slides:
  - "Bits have no inherent meaning. Interpretation depends on the instructions applied."
  - "Computer representations of numbers: finite range and precision; need to account for this in programs."
  - "ISAs support arithmetic: signed and unsigned integers; floating-point approximation to reals."
  - "Bounded range and precision: operations can overflow and underflow."
  - "The major difference between computer numbers and numbers in the real world is that computer numbers have limited size and hence limited precision. Programmers must remember these limits and write programs accordingly."
- worked examples on the slides: none.

## Ideas that would explain well as a 45–75 s animated video

- Two's complement subtraction (c − b = c + (−b)): a step-by-step bit flip, invert then add 1, shown on 7 + (−6) = 1 with the 32-bit pattern. Visual because it is a mechanical process on bits.
- Ripple-carry adder: 1-bit full adders chained so each CarryOut feeds the next CarryIn; animate a carry rippling from bit 0 to bit 31 through the 7 + 6 example (Fig. 3.1). Visual because the carry chain is a moving signal.
- Overflow as a range line: sums of same-sign operands crossing the max value; compare saturating result (largest representable value) with wraparound. Visual as a number line with a clamp.
- Shift-and-add multiplication: the 0010 × 0011 = 0000110 trace, with the multiplier bit read right to left, the multiplicand shifted left, and partial products added. Visual because it is a step-by-step register trace.
- Restoring division: a long-division walk-through of 1001010 ÷ 1000, with subtract / add-back steps and quotient bits appearing one at a time. Visual because each step changes a remainder register.
- IEEE 754 single-precision bit layout: the 32 bits split into sign / 8-bit exponent / 23-bit fraction, with −0.75 built up as 1 | 01111110 | 1000…0. Visual as a bit-field diagram that fills in.
- Floating-point addition alignment: 9.999 × 10^1 + 1.610 × 10^–1; shift the smaller number's decimal point to match exponents, add, normalize to 1.0015 × 10^2, round to 1.002 × 10^2. Visual because the decimal point physically moves.
- Rounding error with guard/round bits: 2.3400 + 0.0256 with and without the extra digits, showing 2.37 versus 2.36 (1 ulp off). Visual as two side-by-side digit columns.
- Non-associativity of FP addition: (x+y)+z = 1.0 versus x+(y+z) = 0.0 with x = −1.5E38, y = 1.5E38, z = 1.0. Visual as two different groupings of the same three blocks.
- Subword parallelism: one 128-bit adder split into 16 × 8-bit, 8 × 16-bit, 4 × 32-bit, or 2 × 64-bit lanes, shown as the same wide bar re-partitioned. Visual because it is a before/after layout change.
- Arithmetic vs logical right shift for −5: 1111 1011 shifted right by 2 gives 0011 1110 (+62, wrong) versus 1111 1110 (−2). Visual as a before/after bit comparison of the sign bit being filled.
