"""EVI-48 Phase 3: hardware selection calculations.

Every number in the Phase 3 document that is computed (not quoted from a
datasheet) comes from this script. Assumptions are named where they are used.
"""
import math

ADC_FS = 3.3          # V, MCU ADC full scale (3.3 V reference)
ADC_BITS = 12
USD_INR = 95.0        # assumption, same rate as the Phase 1 and 2 documents


def line(title):
    print("\n" + title + "\n" + "-" * len(title))


# 1. MCU weighted scoring -------------------------------------------------------
line("1. MCU scoring (score 1-5 x weight, normalised to 100)")
crit = ["motor_hw", "auto_safety", "hw_48v", "autosar", "security", "cost"]
weights = {"base": [25, 20, 20, 10, 10, 15],
           "autosar_first": [20, 20, 15, 25, 10, 10]}
scores = {
    "F28P65x-Q1": [5, 4, 5, 2, 3, 4],
    "S32K344": [3, 5, 2, 5, 5, 2],
    "F280049C-Q1": [4, 3, 4, 2, 2, 4],
    "STM32G474": [5, 1, 2, 1, 2, 5],
}
for wname, w in weights.items():
    res = {m: sum(a * b for a, b in zip(s, w)) / 5 for m, s in scores.items()}
    print(wname, {m: round(v) for m, v in sorted(res.items(), key=lambda kv: -kv[1])})

# 2. DC-link voltage divider ----------------------------------------------------
line("2. DC-link voltage divider")
R1 = 2 * 110e3        # two 110 kOhm 0.1% resistors in series (one can short safely)
R2 = 10e3             # 0.1%
k = R2 / (R1 + R2)
v_fs = ADC_FS / k
lsb = v_fs / 2 ** ADC_BITS
print(f"ratio {k:.5f}, full scale {v_fs:.1f} V, resolution {lsb*1000:.1f} mV per count")
for v in (39, 48, 58, 59, 60, 103):
    print(f"  {v:>3} V -> {v*k:.3f} V at the pin")
i_div = 58 / (R1 + R2)
print(f"divider current at 58 V {i_div*1e6:.0f} uA, power {58*i_div*1e3:.1f} mW")
r_th = R1 * R2 / (R1 + R2)
for c in (10e-9, 100e-12):
    print(f"  filter C {c*1e9:g} nF -> tau {r_th*c*1e6:.2f} us, corner {1/(2*math.pi*r_th*c)/1e3:.1f} kHz")
for c_link in (33.6e-6, 1e-3):
    print(f"  bleed tau with {c_link*1e6:g} uF link: {(R1+R2)*c_link:.1f} s")

# OV trip band: nominal 59.0 V, total error +-1% (resistor ratio + comparator reference)
for err in (0.01, 0.003):
    lo, hi = 59.0 * (1 - err), 59.0 * (1 + err)
    print(f"  OV trip at 59.0 V with +-{err*100:.1f}% error: {lo:.2f} to {hi:.2f} V")

# 3. Temperature: 10 kOhm NTC, B = 3435 K, pull-up to 3.3 V --------------------
line("3. NTC pull-up choice (10 kOhm at 25 C, B 3435 K)")


def r_ntc(t_c, r25=10e3, b=3435.0):
    return r25 * math.exp(b * (1 / (t_c + 273.15) - 1 / 298.15))


temps = (-40, 25, 85, 100, 125, 150)
for rp in (1e3, 2.2e3, 4.7e3, 10e3):
    volts = [ADC_FS * r_ntc(t) / (r_ntc(t) + rp) for t in temps]
    slope = (ADC_FS * r_ntc(124) / (r_ntc(124) + rp) - ADC_FS * r_ntc(126) / (r_ntc(126) + rp)) / 2
    p125 = (ADC_FS / (r_ntc(125) + rp)) ** 2 * r_ntc(125)
    print(f"pull-up {rp/1e3:>4.1f}k: " + ", ".join(f"{t}C {v:.2f}V" for t, v in zip(temps, volts))
          + f" | slope at 125C {slope*1000:.1f} mV/C, NTC power at 125C {p125*1e3:.2f} mW")

# 4. Hall inputs -----------------------------------------------------------------
line("4. Hall input timing")
poles_pairs = 4
n_max = 6000
f_el = n_max / 60 * poles_pairs
print(f"electrical frequency at {n_max} rpm: {f_el:.0f} Hz, Hall edges {6*f_el:.0f} per s, "
      f"shortest edge gap {1e6/(6*f_el):.0f} us")
r_f, c_f = 1e3, 1e-9
print(f"input filter 1 kOhm + 1 nF: tau {r_f*c_f*1e6:.1f} us")

# 5. End-of-line programming time (NFR-20) ---------------------------------------
line("5. End-of-line programming over classic CAN")
bits_per_frame = 125          # 8-byte classic frame with typical stuffing, 11-bit id
frames_s = 500e3 / bits_per_frame
raw = frames_s * 7            # ISO-TP consecutive frame carries 7 payload bytes
practical = 20e3              # assumption: about 20 KB/s after flow control and flash writes
for size_kb in (512, 1024):
    print(f"{size_kb} KB image: {size_kb*1024/raw:.0f} s at the {raw/1e3:.0f} KB/s ceiling, "
          f"{size_kb*1024/practical:.0f} s at {practical/1e3:.0f} KB/s")

# 6. BOOSTXL-3PHGANINV current sensing and trip level -----------------------------
line("6. A-sample current sensing (5 mOhm shunt, +-16.5 A full scale)")
fs = 16.5
print(f"full scale {fs} A over {ADC_FS/2:.2f} V each way: {fs/(2**ADC_BITS/2):.4f} A per count")
print("trip level suggestion: 12 A, between the 10 A peak rating and the 16.5 A full scale")

# 7. Bench battery margin -----------------------------------------------------------
line("7. Bench battery against the 60 V power board")
for name, cells, vmax in (("13S NMC", 13, 4.2), ("16S LFP", 16, 3.65)):
    v = cells * vmax
    print(f"{name}: {v:.2f} V full charge, margin to 60 V {60 - v:.2f} V")

# 8. A-sample bill of materials -------------------------------------------------------
line("8. A-sample bill of materials (INR, before shipping)")
bom = [
    ("LAUNCHXL-F28P65X LaunchPad", 55.65 * USD_INR),
    ("BOOSTXL-3PHGANINV power board", 58.80 * USD_INR),
    ("48 V 1 kW BLDC motor with Hall sensors", 5879),
    ("48 V 13S 20 Ah Li-ion battery with BMS (low quote)", 18380),
    ("CANable 2.0 USB-CAN adapter", 35.00 * USD_INR),
]
total = 0
for name, inr in bom:
    total += inr
    print(f"  {name:<52} Rs {inr:>8,.0f}")
print(f"  {'total (low battery quote)':<52} Rs {total:>8,.0f}")
print(f"  {'total with the Rs 25,991 battery quote':<52} Rs {total - 18380 + 25991:>8,.0f}")
landed = 58052.73 / (395 * USD_INR)
print(f"landed-cost factor seen for one imported board (S32K3X4EVB-T172): {landed:.2f}x the USD list price")

# 9. DC-link ripple from Phase 2 (for the B-sample capacitor choice) ---------------------
line("9. DC-link ripple (Kolar formula, worst case M = 0.61, cos phi = 1)")
kmax = math.sqrt(2 * 0.613 * (math.sqrt(3) / (4 * math.pi) + (math.sqrt(3) / math.pi - 9 * 0.613 / 16)))
print(f"ripple factor {kmax:.3f}: {kmax*150:.0f} A rms at 150 A rms, {kmax*300/math.sqrt(2):.0f} A rms at 300 A peak")
