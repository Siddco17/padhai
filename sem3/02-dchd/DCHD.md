---
tags: [course, course/dchd, hub]
aliases: [Digital Circuits, ECL216, ECLA201]
code: ECL216
credits: 3
ltp: 3-1-2
---

# Digital Circuits & Hardware Design

Log: [[sem3/02-dchd/SESSION|SESSION]] · Lab hub: [[DCHD Lab]] · Drive: [folder](https://drive.google.com/drive/folders/1BM1RwNNibRMTeN4AvcC2dktET3yiORZz) · Section B dump (public): [ECE 2nd year 26–27](https://drive.google.com/drive/folders/1wE_u39keArGQGWuYq_hYMPTH67zzMgYF) · [DCHD](https://drive.google.com/drive/folders/1GVpdIC9xnog8ugnlIzCqlm9gm0Rz0zNh) · Section A dump (college account): [folder](https://drive.google.com/drive/folders/1lljMyxt4PRYGFAF7ilxp6l2Z2HP4HklQ)

**5-credit course** (this hub is the 3-cr theory+tutorial). Cannot be the soft subject. Independent of the EE/EDC hole — protect it.

## Endsem

Mon 30 Nov, Slot H, 2:00–5:00 pm. Cold read: [[sem3/02-dchd/notes/summary-sheet|summary sheet]]. Section list includes hazards, master-slave, shift registers, counters, and Verilog. Study guide: [PDF](study-guide/DCHD-Study-Guide.pdf) · [HTML](study-guide/DCHD-Study-Guide.html) · [drills](study-guide/dchd-interactive.html). Quiz date was still open on 12 Nov (Satpute asked the CRs; 30 Nov 6–7 pm was only a proposal, and that is after this paper). Index: [[sem3/_meta/endsem-syllabus|endsem syllabus]].

## Tutorials & Problem Sets
- [[sem3/02-dchd/notes/tutorial-2-solutions|Tutorial 2 solutions]] · [[sem3/02-dchd/notes/tutorial-3-solutions|Tutorial 3 solutions]]
- [[sem3/02-dchd/notes/tutorial-4-solutions|Tutorial 4 solutions (MUX, Decoder, Priority Encoder)]]
- [[sem3/02-dchd/notes/tutorial-5-solutions|Tutorial 5 solutions (5- & 6-var K-maps, Quine–McCluskey)]]
- After-mid class notes, filed 14 Nov from the Section B Drive: `resources/notes/drive-sec-b/` (`DCHD_AFTER_MID_merged.pdf`, `Counters.pdf`, `dchd-till-15oct-aftermids.pdf`, `DCHD.pdf`)
- Extra mids: `resources/pyqs/MS-S24-ECL207.pdf`, `resources/pyqs/MS-S25-ECL207.pdf` (EEE ECL207, combinational only)
- Tutorial 6: Submitted (`resources/20261017T153739Z_89d6b9fc_Tutorial 6 DCHD (1).pdf`)
- Tutorial 7: Due Monday, 2 Nov 2026 (`resources/20261101T141021Z_34b1a1f7_DCHD_Tutorial7_Solutions.pdf`)
- Tutorial 8: Due Friday, 6 Nov 2026 (`resources/20261101T141023Z_e18e326a_Tutorial 8 DCHD.pdf` — VHDL synthesis of adders, MUXes, decoders, ALU, shift registers, and counters)

## Post-Mid & End-Sem Exam Rules
- **Morris Mano Don't-Care ($X$) Rule for Counters (Dr. Satpute)**: Reference book *Morris Mano* treats unused states in counter design as **Don't-Care ($X$)** by default (rather than explicitly forcing them to initial state). Always assume Don't-Care by default in exams unless specified otherwise.
- **Tutorial 8 VHDL Focus**: Master entity/architecture syntax, dataflow concurrent assignments (`<=`), and behavioral processes with `case` statements for 8-bit ALU and Universal Shift Register.

## MST-1
Crash: [[sem3/02-dchd/notes/midsem-map|map]] · [[sem3/02-dchd/notes/midsem-formulas|formulas]] · [[sem3/02-dchd/notes/crash-course|crash-course]] · [[sem3/02-dchd/notes/START-CHAT|START-CHAT]]

Scope: BEFORE MID + tutorials 1–3 + QM. Skip FPGA/HDL. Sequential = formula sheet unless leftover time.

## Units

1. Combinational minimization — Quine–McCluskey, don’t-cares → [[Boolean minimization]]
2. Sequential — registers, counters, race-free, [[Moore and Mealy]]
3. [[Finite state machines]], ASM, PLA/FPGA
4. [[HDL]] and CAD (netlist, STA)
5. Bus / simple processor / timing
6. Async logic, hazards, ROM/SRAM, faults

## Concepts

- [[Number systems]] · [[Boolean minimization]]
- [[Moore and Mealy]] · [[Finite state machines]] · [[HDL]]

## Books

Kohavi/Jha · Mano (Verilog) or Brown (VHDL) — match lab HDL.

## Traps

Async vs sync counters. Overlapping Mealy/Moore sequences. FPGA labs with no writeup.
