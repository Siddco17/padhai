---
tags: [course, course/mpmc, hub]
aliases: [MPMC, Microprocessors and Microcontrollers, ECL315, 8051, 8086]
code: ECL315
credits: 2
ltp: 2-1-2
---

# Microprocessors

Log: [[sem4/04-microprocessors/SESSION|SESSION]] · Lab: [[Microprocessors Lab]] · Syllabus: [[sem4/04-microprocessors/notes/syllabus|syllabus]]

**4 credits, 2-1-2.** This hub is the lectures and the tutorial. The practical hours are [[Microprocessors Lab]]. Prerequisite: [[DCHD]]. Assembly and C both count.

## Units

1. 8086 — architecture, stack, interrupts and service routines, byte and string instructions, signals, minimum/maximum mode at the level taught, bus timing, system bus
2. 8051 — programming model, addressing modes, instruction set, on-chip hardware, the C toolchain
3. Peripherals — ports, timers, serial, interrupts
4. Interfacing — keyboard, LED, seven-segment, LCD, ADC, DAC, relay, stepper, DC motor, external memory, real-time clock
5. Buses and a first RTOS picture — I2C, SPI, and what an RTOS is for. The outcome is “distinguish and use,” not write a scheduler

## Do this semester

- [ ] One tutorial a week in `tutorial/`: an 8086 addressing or string question, then an 8051 peripheral question.
- [ ] Ten experiments in [[Microprocessors Lab]], both assembly and C, written the same day.
- [ ] After the architecture lectures, sit the two papers already on disk: `sem3/_inbox/pyqs-other/ECL315_Microprocessor_Mid_2023-24.pdf` and `ECL315_Microprocessor_End_2023-24.pdf`.
- [ ] Keep a one-page register and flag map for the 8051. The course is unreadable without it.

## Books

Mazidi, Mazidi, and McKinlay, *The 8051 Microcontroller and Embedded Systems Using Assembly and C*, 2nd ed. Ayala is the alternate 8051 book. Bhurchandi and Ray, *Advanced Microprocessors and Peripherals*, is the 8086 book. Also named: Lyla B. Das, Raj Kamal, and K. V. Shibu.

## Traps

Writing 8085 code in an 8086 paper. Forgetting that an 8051 port pin is open-drain on P0 and needs a pull-up. Starting the LCD interface before the delay loops are real. Treating I2C and SPI as the same chip-select story.
