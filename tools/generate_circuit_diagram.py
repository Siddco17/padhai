#!/usr/bin/env python3
"""
Generate a clean, high-resolution schematic diagram for the ESP32-S3 Guitar Pedal
featuring both the Analog Front-End (TL072 JFET Buffer + Virtual Ground)
and the full system block interconnect (ADC, MCU, DAC, Display, Controls).
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

def draw_circuit():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), dpi=300, gridspec_kw={'height_ratios': [1.2, 1.0]})
    fig.patch.set_facecolor('white')

    # ----------------------------------------------------
    # Subplot 1: Analog Front-End (AFE) Buffer Schematic
    # ----------------------------------------------------
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6)
    ax1.axis('off')
    ax1.set_title("3.1 Analog Front-End (TL072 Input Buffer & 1.65V Virtual Ground)", fontsize=11, fontweight='bold', color='#1B365D', pad=10)

    # Power rail +3.3V
    ax1.plot([1.5, 4.0], [5.2, 5.2], color='#1B365D', lw=2)
    ax1.text(1.3, 5.2, "+3.3V", fontsize=9, fontweight='bold', color='#1B365D', va='center', ha='right')

    # Divider R1, R2
    # Node at x=2.5
    ax1.plot([2.5, 2.5], [5.2, 4.6], color='black', lw=1.5)
    ax1.add_patch(patches.Rectangle((2.35, 3.8), 0.3, 0.8, edgecolor='black', facecolor='#E8EEF5', lw=1.5))
    ax1.text(2.8, 4.2, "R1\n100 kΩ", fontsize=8, va='center')

    ax1.plot([2.5, 2.5], [3.8, 3.0], color='black', lw=1.5)
    # Virtual ground node at y=3.0
    ax1.scatter([2.5], [3.0], color='#1B365D', s=35, zorder=5)
    ax1.text(2.65, 3.2, "V_ref = 1.65V", fontsize=8.5, fontweight='bold', color='#B22222', va='bottom')

    ax1.plot([2.5, 2.5], [3.0, 2.2], color='black', lw=1.5)
    ax1.add_patch(patches.Rectangle((2.35, 1.4), 0.3, 0.8, edgecolor='black', facecolor='#E8EEF5', lw=1.5))
    ax1.text(2.8, 1.8, "R2\n100 kΩ", fontsize=8, va='center')

    ax1.plot([2.5, 2.5], [1.4, 0.8], color='black', lw=1.5)
    # Ground at (2.5, 0.8)
    ax1.plot([2.2, 2.8], [0.8, 0.8], color='black', lw=1.5)
    ax1.plot([2.3, 2.7], [0.65, 0.65], color='black', lw=1.2)
    ax1.plot([2.4, 2.6], [0.5, 0.5], color='black', lw=1.0)

    # Bypass capacitor C_bypass across R2
    ax1.plot([2.5, 3.5], [3.0, 3.0], color='black', lw=1.5)
    ax1.plot([3.5, 3.5], [3.0, 2.0], color='black', lw=1.5)
    ax1.plot([3.3, 3.7], [2.0, 2.0], color='black', lw=1.5)
    ax1.plot([3.3, 3.7], [1.8, 1.8], color='black', lw=1.5)
    ax1.text(3.9, 1.9, "C_bypass\n10 µF", fontsize=7.5, va='center')
    ax1.plot([3.5, 3.5], [1.8, 0.8], color='black', lw=1.5)
    ax1.plot([3.2, 3.8], [0.8, 0.8], color='black', lw=1.5)
    ax1.plot([3.3, 3.7], [0.65, 0.65], color='black', lw=1.2)

    # Guitar Input Jack (x=0.8, y=3.0)
    ax1.text(0.7, 3.0, "Guitar In\n(1/4\" Jack)", fontsize=8, fontweight='bold', color='#1B365D', ha='right', va='center')
    ax1.plot([0.8, 1.3], [3.0, 3.0], color='black', lw=1.5)

    # Input capacitor Cin = 0.1 uF
    ax1.plot([1.3, 1.3], [2.7, 3.3], color='black', lw=1.5)
    ax1.plot([1.5, 1.5], [2.7, 3.3], color='black', lw=1.5)
    ax1.text(1.4, 3.5, "Cin = 0.1 µF\n(AC Coupling)", fontsize=7.5, ha='center', va='bottom')
    ax1.plot([1.5, 5.0], [3.0, 3.0], color='black', lw=1.5)

    # Pull-down resistor Rin = 1M to Ground at x=4.5
    ax1.scatter([4.5], [3.0], color='black', s=25, zorder=5)
    ax1.plot([4.5, 4.5], [3.0, 2.2], color='black', lw=1.5)
    ax1.add_patch(patches.Rectangle((4.35, 1.4), 0.3, 0.8, edgecolor='black', facecolor='#E8EEF5', lw=1.5))
    ax1.text(4.8, 1.8, "R_in\n1 MΩ", fontsize=8, va='center')
    ax1.plot([4.5, 4.5], [1.4, 0.8], color='black', lw=1.5)
    ax1.plot([4.2, 4.8], [0.8, 0.8], color='black', lw=1.5)
    ax1.plot([4.3, 4.7], [0.65, 0.65], color='black', lw=1.2)

    # Connection from V_ref to input bias at x=5.0
    ax1.plot([3.5, 5.2], [3.0, 3.0], color='black', lw=1.5)

    # Op-Amp TL072 Triangle (Base from x=5.5 to x=7.2, y=2.0 to 4.0)
    opamp_poly = patches.Polygon([[5.5, 1.8], [5.5, 4.2], [7.3, 3.0]], closed=True,
                                 edgecolor='#1B365D', facecolor='#F4F6F9', lw=2)
    ax1.add_patch(opamp_poly)
    ax1.text(6.1, 3.0, "TL072\nOp-Amp", fontsize=8.5, fontweight='bold', color='#1B365D', ha='center', va='center')

    # Non-inverting (+) input at (5.5, 3.5)
    ax1.text(5.65, 3.5, "+", fontsize=11, fontweight='bold', color='#1B365D', va='center')
    ax1.plot([5.2, 5.5], [3.5, 3.5], color='black', lw=1.5)
    ax1.plot([5.2, 5.2], [3.0, 3.5], color='black', lw=1.5)

    # Inverting (-) input at (5.5, 2.5)
    ax1.text(5.65, 2.5, "−", fontsize=11, fontweight='bold', color='#1B365D', va='center')
    ax1.plot([5.2, 5.5], [2.5, 2.5], color='black', lw=1.5)

    # Output at (7.3, 3.0)
    ax1.plot([7.3, 8.5], [3.0, 3.0], color='black', lw=1.5)
    ax1.scatter([7.9], [3.0], color='black', s=25, zorder=5)

    # Negative feedback loop (voltage follower, Av = 1)
    ax1.plot([7.9, 7.9], [3.0, 1.2], color='black', lw=1.5)
    ax1.plot([7.9, 5.2], [1.2, 1.2], color='black', lw=1.5)
    ax1.plot([5.2, 5.2], [1.2, 2.5], color='black', lw=1.5)
    ax1.text(6.5, 1.0, "Negative Feedback (Av = 1 Follower)", fontsize=7.5, color='#555555', ha='center')

    # Output terminal
    ax1.plot([8.5, 9.2], [3.0, 3.0], color='#1B365D', lw=2)
    ax1.scatter([9.2], [3.0], color='#1B365D', s=35, zorder=5)
    ax1.text(9.3, 3.0, "Conditioned Output\n(0 - 3.3V, Biased @ 1.65V)\n→ To PCM1808 ADC Pin 1",
             fontsize=8, fontweight='bold', color='#1B365D', va='center')

    # ----------------------------------------------------
    # Subplot 2: Full System Interconnect Architecture
    # ----------------------------------------------------
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 4)
    ax2.axis('off')
    ax2.set_title("3.2 System Interconnect & Synchronous I2S Digital Audio Bus", fontsize=11, fontweight='bold', color='#1B365D', pad=10)

    # Blocks
    # Block 1: Guitar & Buffer
    b_guitar = patches.FancyBboxPatch((0.2, 1.2), 1.6, 1.8, boxstyle="round,pad=0.1",
                                     edgecolor='#1B365D', facecolor='#E8EEF5', lw=1.5)
    ax2.add_patch(b_guitar)
    ax2.text(1.0, 2.1, "GUITAR &\nAFE BUFFER\n(TL072, Zin=1MΩ)", fontsize=7.5, fontweight='bold', color='#1B365D', ha='center', va='center')

    # Arrow 1
    ax2.annotate("", xy=(2.4, 2.1), xytext=(1.9, 2.1),
                 arrowprops=dict(arrowstyle="->", color='#1B365D', lw=1.5))
    ax2.text(2.15, 2.3, "Analog", fontsize=7, ha='center', color='#555555')

    # Block 2: PCM1808 ADC
    b_adc = patches.FancyBboxPatch((2.4, 1.2), 1.6, 1.8, boxstyle="round,pad=0.1",
                                  edgecolor='#1B365D', facecolor='#E8EEF5', lw=1.5)
    ax2.add_patch(b_adc)
    ax2.text(3.2, 2.1, "ADC MODULE\nTI PCM1808\n(24-bit ΔΣ)\nSlave Mode", fontsize=7.5, fontweight='bold', color='#1B365D', ha='center', va='center')

    # Arrow 2 (I2S Bus)
    ax2.annotate("", xy=(4.6, 2.1), xytext=(4.1, 2.1),
                 arrowprops=dict(arrowstyle="<->", color='#B22222', lw=2))
    ax2.text(4.35, 2.4, "I2S BUS\nMCLK(2), BCLK(5)\nWS(6), DIN(7)", fontsize=6.5, fontweight='bold', color='#B22222', ha='center')

    # Block 3: ESP32-S3 Core
    b_esp = patches.FancyBboxPatch((4.6, 0.8), 2.2, 2.4, boxstyle="round,pad=0.1",
                                  edgecolor='#1B365D', facecolor='#D0E1FD', lw=2)
    ax2.add_patch(b_esp)
    ax2.text(5.7, 2.2, "ESP32-S3 CORE\n(240 MHz Dual-Core)", fontsize=8, fontweight='bold', color='#1B365D', ha='center')
    ax2.text(5.7, 1.4, "• DMA Ring Buffers\n• 8MB Octal PSRAM\n• DSP: tanh, Filter", fontsize=7, color='#222222', ha='center')

    # Arrow 3 (I2S Bus Out)
    ax2.annotate("", xy=(7.4, 2.1), xytext=(6.9, 2.1),
                 arrowprops=dict(arrowstyle="->", color='#B22222', lw=2))
    ax2.text(7.15, 2.4, "I2S BUS\nBCLK(5), WS(6)\nDOUT(15)", fontsize=6.5, fontweight='bold', color='#B22222', ha='center')

    # Block 4: PCM5102A DAC
    b_dac = patches.FancyBboxPatch((7.4, 1.2), 1.6, 1.8, boxstyle="round,pad=0.1",
                                  edgecolor='#1B365D', facecolor='#E8EEF5', lw=1.5)
    ax2.add_patch(b_dac)
    ax2.text(8.2, 2.1, "DAC MODULE\nTI PCM5102A\n(32-bit ΔΣ)\nInternal PLL", fontsize=7.5, fontweight='bold', color='#1B365D', ha='center', va='center')

    # Arrow 4
    ax2.annotate("", xy=(9.4, 2.1), xytext=(9.1, 2.1),
                 arrowprops=dict(arrowstyle="->", color='#1B365D', lw=1.5))
    ax2.text(9.5, 2.1, "AMP OUT\n(2.1 Vrms\nLine Out)", fontsize=7.5, fontweight='bold', color='#1B365D', va='center')

    # Controls below ESP32
    ax2.annotate("", xy=(5.7, 0.7), xytext=(5.7, 0.2),
                 arrowprops=dict(arrowstyle="<-", color='#555555', lw=1.2))
    ax2.text(5.7, 0.05, "Controls: Pots on ADC1 (GPIO1, 3) | 1.3\" I2C OLED (GPIO8, 18)", fontsize=7, color='#555555', ha='center')

    plt.tight_layout()
    
    out_img = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/mini-project/circuit_diagram.png")
    out_img.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(str(out_img), bbox_inches='tight', dpi=300)
    plt.close()
    
    # Also copy to docs/
    import shutil
    shutil.copyfile(str(out_img), "/Users/sidd/Desktop/padhai/docs/esp-guitar-pedal/circuit_diagram.png")
    print(f"Generated schematic diagram successfully at: {out_img}")

if __name__ == "__main__":
    draw_circuit()
