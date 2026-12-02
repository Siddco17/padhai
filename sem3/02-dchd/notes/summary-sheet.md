---
tags: [course/dchd, summary]
aliases: [DCHD summary, DCHD cold sheet]
---

# Digital Circuits & Hardware Design — cold summary

Mon 30 Nov, 2–5 pm. This course is 5 credits. Read this once if the gates are still names. Practice is [[sem3/02-dchd/notes/crash-course|the crash course]], [[sem3/02-dchd/notes/midsem-formulas|the formula sheet]], and tutorials 2–5.

## The whole subject

A digital circuit treats voltage as two values, 0 and 1. The course has three moves.

1. **Describe** a desired behaviour as a Boolean function, then shorten it.
2. **Build** that function from gates, or from a multiplexer, decoder, or adder.
3. **Remember.** A combinational circuit’s output depends only on the inputs right now. A sequential circuit also depends on what happened before, stored in flip-flops. Counters, shift registers, and sequence detectors are sequential.

Verilog (and the lab’s VHDL) is a way to write step 2 and step 3 as text that a tool turns into gates.

## 1. Numbers

A string of bits is a place-value number. From the radix point, powers go up to the left and down to the right. Octal groups binary in **3s**. Hex groups binary in **4s**. Hex to octal goes through binary, because 3 and 4 do not divide each other. Decimal to binary: repeated division by 2, remainders written from last to first. Fractions: repeated multiplication by 2, integer parts written from first to last.

**Two’s complement** is how signed subtraction stays an addition. To negate an $n$-bit number: copy bits from the right through the first 1, and invert everything to the left of that (equivalently, invert every bit and add 1). Adding that pattern and dropping the final carry is subtraction. The leftmost bit is the sign. A leading 1 means negative, and the positive magnitude is the two’s complement of the whole word.

Example. $13$ is `01101`. Its two’s complement is `10011`, which is $-13$ in 5 bits. `01101 + 10011 = 00000` after the end carry is dropped.

## 2. Boolean algebra

AND is multiplication, OR is addition, NOT is a prime. The deletions you actually use:

$$
A+AB=A,\qquad A+A'B=A+B,\qquad AB+A'C+BC=AB+A'C.
$$

The third one is consensus: $BC$ is already covered by the other two terms. De Morgan turns a NAND into a bubbled-OR, and a NOR into a bubbled-AND. NAND and NOR are each universal: either one can build NOT, AND, and OR.

A **minterm** is one row of the truth table, written as a product in which every variable appears once (primed if that row has a 0). Sum of products (SOP) ORs the minterms where the function is 1. Product of sums (POS) ANDs the maxterms where the function is 0. Two-level SOP becomes NAND–NAND. Two-level POS becomes NOR–NOR.

## 3. Making it short: K-maps and Quine–McCluskey

A Karnaugh map is the truth table drawn so that neighbours differ by one bit. The axis order is Gray: `00, 01, 11, 10`. Edges wrap around.

Circle the 1s for SOP. A group of $2^k$ cells drops $k$ variables: a pair drops one, a quad drops two, an octet drops three. Groups must be rectangles of those sizes, and the largest groups give the shortest expression. POS circles the 0s and writes the complementary form.

**Don’t-cares** ($X$ or $d$) are input combinations that will not occur, or whose output you may choose. Use one only when it enlarges a group. Leaving it out is legal.

Five variables need two 4-variable maps, one for $E=0$ and one for $E=1$. A cell is also adjacent to the same cell on the other map.

**Quine–McCluskey** is the same merging, done as a list, and it still works at 5 and 6 variables.

1. List the required 1s and the don’t-cares, grouped by how many 1-bits they contain.
2. Combine two terms that differ in exactly one bit. Replace that bit with a dash.
3. Repeat. A term that never combined further is a **prime implicant**.
4. Build a chart whose columns are the required 1s only. Don’t-cares are absent: they helped you merge, and you do not have to cover them.
5. A prime that is the only cover of some 1 is **essential**. Take every essential, then the smallest set of remaining primes that covers the rest.

Two different minimum covers means the shortest SOP is not unique.

## 4. Building blocks

**Half adder:** sum $A\oplus B$, carry $AB$.

**Full adder:** sum $A\oplus B\oplus C_{\mathrm{in}}$, carry $AB+BC_{\mathrm{in}}+AC_{\mathrm{in}}$. The carry is 1 when at least two of the three inputs are 1. The sum is 1 when an odd number of them are 1.

An adder–subtractor uses the same adder. A mode bit $M=0$ adds. $M=1$ inverts every $B$ bit and injects $C_0=1$, which is two’s-complement subtraction.

**Decoder** $n\to 2^n$: one output per minterm. OR the outputs whose minterms are 1, and you have built an SOP.

**Encoder** does the reverse: a one-hot input becomes the binary index of the active line. A **priority encoder** still gives an index when several inputs are 1: the highest-priority 1 wins.

**Multiplexer** $2^m:1$: $m$ select lines choose which data input reaches the output. To realise an $n$-variable function on a $2^{n-1}:1$ MUX, put $n-1$ variables on the select pins. Each data pin is then $0$, $1$, $D$, or $D'$, where $D$ is the variable you left off the selects. A don’t-care lets you pick whichever of those four is cheapest.

**Demultiplexer** is the decoder used as a switch: one input is routed to the selected output.

## 5. Memory

A **latch** watches its input the whole time it is enabled. A **flip-flop** copies the input only on a clock edge (or, for a master–slave, on one edge of a two-stage pair). Level-sensitive means “while the clock is high.” Edge-triggered means “at the instant the clock rises” (or falls).

| Device | Next state $Q^+$ | Forbidden |
|---|---|---|
| SR | $S+R'Q$, and $SR$ must be 0 | $S=R=1$ |
| D | $D$ | none |
| T | $T\oplus Q$ | none |
| JK | $JQ'+K'Q$ | none; $J=K=1$ toggles |

The **excitation table** runs the other way. You know $Q$ now and $Q^+$ next, and you need the input that causes it.

| $Q\to Q^+$ | SR | JK | T | D |
|---|---|---|---|---|
| $0\to 0$ | $0\,X$ | $0\,X$ | 0 | 0 |
| $0\to 1$ | $1\,0$ | $1\,X$ | 1 | 1 |
| $1\to 0$ | $0\,1$ | $X\,1$ | 1 | 0 |
| $1\to 1$ | $X\,0$ | $X\,0$ | 0 | 1 |

$X$ means that input can be 0 or 1. JK’s $X$ entries are why JK counters are shorter than SR counters.

A **master–slave** JK is two latches in series. The master follows $J$ and $K$ while the clock is in one phase; the slave copies the master on the other phase. The output changes once per clock, which is what makes a toggle safe inside a counter.

## 6. Registers and counters

A **register** is a row of flip-flops sharing a clock.

| Name | In | Out |
|---|---|---|
| SISO | serial, one bit per clock | serial, after $n$ clocks |
| SIPO | serial | all $n$ bits at once |
| PISO | all $n$ bits loaded at once | serial |
| PIPO | parallel | parallel, one clock later |

A **shift register** moves the word one position per clock. Left or right is just which way the wires run.

A **counter** is a register whose next state is “current state plus one,” or some other designed sequence.

- **Ripple (asynchronous):** each flip-flop’s clock is the previous flip-flop’s output. Simple, and the bits do not change at the same instant.
- **Synchronous:** every flip-flop shares the clock. You design the next-state logic from the excitation table.

Design a synchronous counter like this. Write the present state and the next state you want. Fill $J$ and $K$ (or $D$, or $T$) from the table above. Treat unused states as **don’t-cares** unless the question says to force them home. Read a K-map for each excitation input. After the equations exist, plug one unused state back in and see where it goes. If it never returns to the counting cycle, the counter can **lock out**. Say so. A lock-free design has a path from every unused state back into the cycle.

## 7. Sequence detectors: Moore and Mealy

A state is “how much of the pattern I have seen so far.” Arrows are labelled with the input that causes the jump.

- **Moore:** the output is a function of the state only. It updates after the clock, when you enter the state that means “pattern complete.”
- **Mealy:** the output is a function of the state and the current input. It can fire on the same cycle the last bit arrives.

Overlapping and non-overlapping are different arrows after a hit. **Non-overlapping** `1101` returns to the empty state once the pattern is found. **Overlapping** reuses any suffix that is also a prefix (the final `1` of `1101` might start the next attempt). Draw the diagram first. The gate circuit is the excitation-table work of section 6, done on those states.

A **race** is two state bits changing on one transition. If the two bits change at slightly different times, the machine can pass through a third state you did not intend. Assign adjacent states (Gray code: one bit different) on every arc you use.

## 8. Hazards

Gates have delay. A **static-1 hazard** is a single input change that should leave the output at 1, but the output dips to 0 for a moment because one product turns off before the covering product turns on. On the K-map it is two adjacent 1-groups that touch and are not inside one common group. The fix is the extra product that covers that adjacency (the consensus term). A **static-0 hazard** is the momentary 1 while the output should stay 0. A **dynamic hazard** is a single desired change that glitches more than once. Covering every adjacent pair of 1s removes the static-1 hazard in a two-level SOP.

## 9. Verilog, the minimum

Combinational logic is a continuous assignment. Sequential logic is an `always` block on a clock edge. Non-blocking `<=` is the assignment you use inside that clocked block, so every flip-flop reads the old value before any of them update.

```verilog
module count3(input clk, input rst, output reg [2:0] q);
  always @(posedge clk) begin
    if (rst) q <= 3'b000;
    else     q <= q + 3'b001;
  end
endmodule
```

The lab tutorials are VHDL: `entity` / `architecture`, concurrent `<=`, and a `process` with a `case`. The idea is the same language split. Concurrent statements are combinational. A process that waits on the clock is sequential. If the paper says Verilog, write Verilog. If it says VHDL, write the entity and one clocked process.

## Morning card

1. Hex is 4 bits, octal is 3. Two’s complement: copy through the first 1, invert the rest.
2. One 4-variable K-map, SOP, don’t-cares only when they enlarge a group.
3. Full adder: sum $A\oplus B\oplus C$, carry = majority. MUX data pins are $0,1,D,D'$.
4. Excitation table, especially JK and D. Synchronous counter, unused states as $X$, then check one unused state for lockout.
5. Mealy output depends on state and input. Non-overlapping `1101` resets after a hit. Draw the diagram before the gates.
6. One `always @(posedge clk)` counter, only after the paper counter already works.
