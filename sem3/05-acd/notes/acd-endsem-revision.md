# ACD endsem revision sheet

## Formulas we covered

### 1. Ideal op-amps

- With negative feedback in the linear region, v₋ = v₊ and i₊ = i₋ = 0. Grounding the + pin makes the − pin a virtual ground.
- Inverting: vₒ = −(R_F/R₁)vᵢ and Rᵢₙ = R₁.
- Non-inverting: vₒ = (1 + R_F/R₁)vᵢ. Follower: vₒ = vᵢ.
- Inverting summer: vₒ = −R_F(v₁/R₁ + v₂/R₂ + …).
- Output-pin current, with the arrow out of the chip: Iₒ = Σ[(vₒ − V_far)/R] over resistors attached to the output node. A negative result means the chip sinks current. Read the printed arrow first.
- T feedback: find the junction voltage by KCL at the virtual ground, use KCL at the junction to find vₒ, then find the pin current. May 2025 Q1 left checks at −8 V and −4.8 mA.

### 2. Active filters

- Butterworth attenuation down from the passband: A = 10 log₁₀(1 + r²ⁿ) dB. Low-pass uses r = f/f_c. High-pass uses r = f_c/f. At f_c, A ≈ 3 dB. Test the stopband edge and choose the smallest order that meets the target.
- Equal-R low-pass table: R = C₁,ₙₒᵣₘ/(2π f_c C₁) and Cⱼ = C₁(Cⱼ,ₙₒᵣₘ/C₁,ₙₒᵣₘ). Use farads in the R calculation.
- Equal-C high-pass table: Rⱼ = Rⱼ,ₙₒᵣₘ/(2π f_c C). The table's component positions still apply.
- First-order RC corner: f_c = 1/(2πRC). For a first-order all-pass, |H| = 1 and the phase shift is 90° in magnitude at this frequency. The sign depends on the circuit.
- Attenuation slope from two readings: 20 log₁₀(|V₁|/|V₂|) / log₁₀(f₂/f₁) dB/decade. An asymptotic Butterworth stopband changes by 20n dB/decade in magnitude.
- Low-pass check: 4 kHz / 1 kHz = 4. Orders 2 and 3 give 24.1 and 36.1 dB. Use n = 3, R = 12.0 kΩ, C₁ = 47 nF, C₂ = 18.5 nF, C₃ = 2.68 nF.
- High-pass check: 1 kHz / 200 Hz = 5. Orders 2 and 3 give 28.0 and 41.9 dB. With C = 10 nF and n = 3, the three resistors are 4.49, 11.4 and 78.6 kΩ.

### 3. Comparator, Schmitt trigger, log amplifier

- Comparator: v₊ > v₋ gives high output. v₊ < v₋ gives low output.
- Inverting Schmitt with the divider from output to + pin to ground: β = R_G/(R_F + R_G), loop gain = A_OL β and R_G = βR_F/(1 − β).
- Symmetric output levels ±V_sat give thresholds V_UT = +βV_sat and V_LT = −βV_sat. Hysteresis V_H = 2βV_sat, so V_sat = V_H/(2β). Rising input crosses V_UT to switch low. Falling input crosses V_LT to switch high.
- Inverting log amplifier for positive vᵢ: vₒ = −V_T ln[vᵢ/(RI_S)], where V_T = kT/q ≈ 25.85 mV at 300 K. Doubling the input changes the output by −V_T ln 2 ≈ −17.9 mV.

### 4. Differential pair, CMRR and bandwidth

- Matched pair, equal inputs: I_E = I_T/2 per transistor. I_C ≈ I_E for large transistor β. V_C = V_CC − I_C R_C.
- v_d = v₊ − v₋ and v_cm = (v₊ + v₋)/2. Equal inputs give v_d = 0.
- CMRR = A_d/A_cm and CMRR_dB = 20 log₁₀(CMRR). Convert dB back with 10^(CMRR_dB/20).
- A_cm = A_d/CMRR and vₒ = A_d v_d + A_cm v_cm. Keep both output terms in the same units before adding.
- Dominant-pole op-amp: f_3dB ≈ f_T/G_noise, with G_noise = 1 + R_F/R₁. For an inverting amplifier, use 1 + |A_v|. For a non-inverting amplifier, use its signal gain. Convert gain from dB with |A_v| = 10^(gain_dB/20). The 40 dB inverting example gives G_noise = 101 and bandwidth 7.43 kHz for f_T = 750 kHz.

### 5. Integrator and differentiator

- Ideal inverting integrator: vₒ(t) = vₒ(0) − (1/RC) ∫₀ᵗ vᵢ(τ)dτ. For a constant input, slope = −vᵢ/(RC) and Δvₒ = −vᵢ Δt/(RC).
- Symmetric square to triangle: Δt per half-cycle = 1/(2f), and Vₒ,ₚₚ = Vᵢ,ₚₚ/(4fRC) before clipping. A positive input makes the output fall. The May 2026 example gives 10 Vpp.
- Time to the rail the ramp is approaching: t_sat = |V_rail − vₒ(0)|RC/|vᵢ| for a constant nonzero input.
- Practical integrator with R_F across C: DC gain = −R_F/R_in and corner = 1/(2πR_F C). Integration uses R_in C well above the corner.
- Ideal inverting differentiator: vₒ = −RC(dvᵢ/dt). For a straight segment use Δvᵢ/Δt. Triangle in gives square out. May 2025 Q2 prints vᵢ = +5t V, giving −50 mV with RC = 0.01 s.

### 6. Timers and square-wave oscillator

- 555 monostable: trigger below V_CC/3 starts the pulse. Capacitor reaching 2V_CC/3 ends it. t_w = RC ln 3 ≈ 1.1RC. For 18 V, 3.3 kΩ and 0.3 µF, the end threshold is 12 V and t_w ≈ 1.089 ms using the rounded formula.
- 555 astable: t_H = 0.693(R_A + R_B)C and t_L = 0.693R_BC. T = t_H + t_L, f = 1/T, D = 100t_H/T %. With T in µs, f in kHz is 1000/T. May 2025 check: 62.37 µs, 47.12 µs, 9.13 kHz, 57%.
- Op-amp square-wave oscillator: T = 2RC ln[(1 + β)/(1 − β)] for symmetric output levels. With equal threshold resistors, β = 1/2 and f ≈ 0.455/(RC). Use f_max to find R_min and f_min for R_max. At 5–20 kHz with C = 10 nF, the timing resistance spans about 2.28–9.10 kΩ.

### 7. R–2R DAC, LM723 and PLL

- 4-bit ladder: I = (V_ref/R)(b₃/2 + b₂/4 + b₁/8 + b₀/16), and the inverting output is vₒ = −R_F I. Code 1000 gives 0.5 mA for 10 V and 10 kΩ. With R_F = 12 kΩ the output is −6 V. A unity-gain inverter gives +6 V.
- Zero-based n-bit DAC: V_FS = (2ⁿ − 1)Δ, where Δ is one step. Percent resolution relative to full scale is 100/(2ⁿ − 1) %. The 10-bit, 10 mV/step example gives 10.23 V and 0.0978%.
- LM723 above its nominal 7.15 V reference: Vₒ = V_ref(1 + R_top/R_bottom). Rearrange to R_top = R_bottom(Vₒ/V_ref − 1). Current limit: R_sense ≈ 0.7 V/I_limit using the exam approximation. For 12 V and 50 mA, use R_bottom = 10 kΩ, R_top ≈ 6.78 kΩ and R_sense ≈ 14 Ω.
- PLL in lock: f_VCO = f_in. With VCO sensitivity K in Hz/V, Δf = KΔv_control. For FM demodulation, take the recovered signal at the loop-filter output.

**Units:** kΩ × mA = V · kΩ × nF = µs · kΩ × µF = ms · 1000 µV = 1 mV.

## Optional formulas

- **Offset and slew rate:** Vₒ,offset ≈ V_IO G_noise. Slew-limited swing time is |ΔV|/SR. For a sine wave, SR ≥ 2πfV_peak.
- **BJT pair small signal:** rₑ ≈ V_T/I_E and I_C = βI_E/(β + 1). With a stiff tail, matched transistors and negligible loading, differential gain magnitude is approximately R_C/rₑ across both collectors or R_C/(2rₑ) at one collector. With emitter degeneration R_E per side, use rₑ + R_E.
- **Three-op-amp instrumentation amplifier:** G = (1 + 2R_f/R_G)(R₂/R₁) for a matched difference stage. Input-referred residual common-mode signal has magnitude |v_cm|/CMRR.
- **Biased Schmitt trigger:** With R_G going to a fixed V_B instead of ground, V_switch = βVₒ + (1 − β)V_B. Evaluate it at each output level.
- **Antilog design:** e^(2 ln x) = x² for x > 0, with log and antilog scale factors accounted for. Form the log, multiply by two, then take the antilog.
- **Triangle generator:** For an inverting integrator driven by ±V_sat and a triangle of peak V_p, f = V_sat/(4V_pRC).
- **Sine oscillators:** Equal-component three-section RC phase shift gives f ≈ 1/(2πRC√6) and needs inverting gain magnitude at least 29 in the standard topology. Equal-RC Wien bridge gives f = 1/(2πRC) and needs gain 3 at steady state.
- **Band-pass:** BW = f_H − f_L, f₀ = √(f_L f_H), Q = f₀/BW for the standard second-order response.
- **Low-output LM723:** Divide the reference and compare the divided voltage with the output. For a reference divider with its bottom resistor to ground, Vₒ = V_ref R_bottom/(R_top + R_bottom).

## Circuits to revisit

- **Inverting and non-inverting op-amp:** use the [existing op-amp figures](endsem-blocks/figures/inverting-noninv.svg). The summing amplifier, follower into a non-inverting stage, and T feedback are [May 2025 p. 1, Q1 and Q3](../resources/pyqs/ACD_25.pdf#page=1).
- **Butterworth LP and HP:** May 2026 p. 1, Q3(b) and May 2025 Q7(a) give the design questions. The third-order design uses one first-order section and one second-order section. [Filter notes and section sketches](endsem-blocks/05-active-filters.md) · [May 2026 PDF](../resources/pyqs/ACD_End_May2026.pdf) · [May 2025 PDF](../resources/pyqs/ACD_25.pdf).
- **Schmitt trigger:** use the grounded divider version for May 2026 Q2(e). [Existing Schmitt schematic](endsem-blocks/figures/schmitt.svg).
- **BJT differential pair:** use the matched-pair diagram for the May 2026 Q1(b) tail-current split. [Existing differential-pair schematic](endsem-blocks/figures/diff-pair.svg).
- **Integrator and differentiator:** [May 2025 p. 1, Q2](../resources/pyqs/ACD_25.pdf#page=1). The 4 Vpp square-wave sketch question is [May 2026 p. 1, Q1(c)](../resources/pyqs/ACD_End_May2026.pdf#page=1).
- **555 astable and monostable:** the astable calculation is [May 2025 Q6(b)](../resources/pyqs/ACD_25.pdf). May 2026 Q4(b) uses Figure 6 on p. 2 for its **trigger waveform**. [Astable hookup](endsem-blocks/figures/timer-555.svg) · [TI monostable hookup, Figure 6-2](https://www.ti.com/lit/ds/symlink/ne555.pdf#page=11) · [Figure 6 on p. 2](../resources/pyqs/ACD_End_May2026.pdf#page=2).
- **Op-amp square generator:** for May 2026 Q3(a), use the existing schematic. Divider to the + pin, timing resistor from output to the − pin and capacitor from the − pin to ground. [Microchip square-wave oscillator schematic](https://developerhelp.microchip.com/xwiki/bin/view/products/amplifiers-linear/operational-amplifier-ics/introduction/square-wave-oscillators/).
- **R–2R DAC:** for May 2026 Q5(a), copy the ladder in Figure 5, with the MSB on the right. Connect its output to the inverting op-amp with 12 kΩ feedback. Use a gain −1 stage after it for +6 V. [Analog Devices MT-015, Figure 5](https://www.analog.com/media/en/training-seminars/tutorials/MT-015.pdf#page=4).
- **LM723 positive regulator:** for May 2026 Q4(a), use the high-voltage hookup and identify the output divider and sense resistor. [TI LM723 datasheet, Figure 17](https://www.ti.com/lit/ds/symlink/lm723.pdf#page=9).
- **Log amplifier:** use the transistor-feedback schematic alongside [May 2025 Q5(a)](../resources/pyqs/ACD_25.pdf). [TI log amp schematic, Figure 4](https://www.ti.com/lit/an/slyt088/slyt088.pdf).
- **PLL:** phase detector → low-pass filter → VCO, with the VCO fed back into the detector. [Existing PLL block figure, lower right](endsem-blocks/figures/regulator-dac-pll.svg).
- **May 2026 extra figure review:** p. 2 has the original instrumentation-amplifier and nonlinear-circuit figures for Q1(a) and Q2(a–d). [May 2026 p. 2](../resources/pyqs/ACD_End_May2026.pdf#page=2).
