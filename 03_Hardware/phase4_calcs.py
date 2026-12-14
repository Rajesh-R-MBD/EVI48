"""EVI-48 Phase 4: detailed hardware design calculations.

Computed numbers in the Phase 4 document come from this script. Datasheet values
are named where used; assumptions are marked "assumption".
"""
import itertools

ADC_FS, ADC_COUNTS = 3.3, 4096


def line(t):
    print("\n" + t + "\n" + "-" * len(t))


# 1. B-sample current chain: ACS772ECB-400B (5 mV/A at 5 V, zero at VCC/2, ratiometric)
line("1. ACS772ECB-400B into the 3.3 V ADC")
S, VCC = 0.005, 5.0
r_top, r_bot = 2.0e3, 3.9e3
k = r_bot / (r_top + r_bot)
zero = VCC / 2 * k
print(f"divider {r_top/1e3:g}k / {r_bot/1e3:g}k, ratio {k:.3f}, load {(r_top+r_bot)/1e3:.1f} kOhm")
print(f"zero current at the pin {zero:.3f} V; +-400 A -> {zero-400*S*k:.3f} to {zero+400*S*k:.3f} V")
print(f"resolution {1/(S*k*ADC_COUNTS/ADC_FS):.3f} A per count")
r_th = r_top * r_bot / (r_top + r_bot)
print(f"Thevenin {r_th:.0f} Ohm; with 1 nF: tau {r_th*1e-9*1e6:.2f} us, corner {1/(2*3.14159*r_th*1e-9)/1e3:.0f} kHz")
for i_trip in (350,):
    print(f"window trip at +-{i_trip} A: {zero-i_trip*S*k:.3f} V and {zero+i_trip*S*k:.3f} V")
print(f"1% error in the sensor's 5 V supply moves zero by {0.01*VCC/2*1000:.0f} mV at the sensor = "
      f"{0.01*VCC/2/S:.0f} A")
print("conductor loss at 150 A rms with 100 uOhm: %.2f W per sensor" % (150**2 * 100e-6))

# 2. A-sample current chain: BOOSTXL-3PHGANINV, +-16.5 A full scale around 1.65 V
line("2. BOOSTXL-3PHGANINV current chain")
gain = (ADC_FS / 2) / 16.5
for i in (10, 12):
    print(f"{i} A -> {1.65 - i*gain:.2f} V and {1.65 + i*gain:.2f} V")

# 3. DC-link divider accuracy (220 k / 10 k, 0.1%, 25 ppm/C)
line("3. DC-link divider ratio error")
tol, tcr, dT = 0.001, 25e-6, 60     # 25 C to 85 C board temperature
r1, r2 = 220e3, 10e3
k0 = r2 / (r1 + r2)
worst = []
for s1, s2 in itertools.product((-1, 1), repeat=2):
    e1 = s1 * (tol + tcr * dT)
    e2 = s2 * (tol + tcr * dT)
    k1 = r2 * (1 + e2) / (r1 * (1 + e1) + r2 * (1 + e2))
    worst.append(k1 / k0 - 1)
print(f"worst-case ratio error {max(abs(w) for w in worst)*100:.2f}% "
      f"(tolerance 0.1% plus 25 ppm/C over {dT} C, opposite directions)")
print(f"at 59 V that is +-{59*max(abs(w) for w in worst):.2f} V; "
      f"the MCU-side error budget left for +-1% total is +-{1-max(abs(w) for w in worst)*100:.2f}%")

# 4. Divider failure modes, reading at a true 48 V
line("4. Divider failure modes at a true 48 V")
v = 48.0


def reading(r1_, r2_):
    if r1_ is None:          # R1 open
        return 0.0
    if r2_ is None:          # R2 open: pin pulled to the link through R1, clamped at the rail
        return ADC_FS / k0
    if r2_ == 0:
        return 0.0
    return min(v * r2_ / (r1_ + r2_), ADC_FS) / k0


cases = {
    "healthy": (220e3, 10e3),
    "one 110 k resistor shorted": (110e3, 10e3),
    "R1 open": (None, 10e3),
    "R2 open": (220e3, None),
    "R2 or filter capacitor shorted": (220e3, 0),
}
for name, (a, b) in cases.items():
    print(f"  {name:<32} reads {reading(a, b):6.1f} V")

# 5. Hall stuck-at faults: 120-degree sensors, one electrical cycle
line("5. Hall stuck-at faults over one electrical cycle")
seq = [(1, 0, 1), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)]
valid = set(seq)
for idx, name in enumerate("ABC"):
    for stuck in (0, 1):
        states = [tuple(stuck if j == idx else s[j] for j in range(3)) for s in seq]
        bad = sorted({''.join(map(str, s)) for s in states if s not in valid})
        repeats = sum(1 for a, b in zip(states, states[1:] + states[:1]) if a == b)
        print(f"  Hall {name} stuck {'high' if stuck else 'low'}: invalid codes {bad}, "
              f"repeated steps {repeats}")
print("  supply lost (pull-ups to 3.3 V): all lines high -> 111; supply shorted: 000")
for rpm in (100, 1000, 6000):
    print(f"  detection within one electrical cycle at {rpm} rpm: {60/rpm/4*1000:.1f} ms")

# 6. Gate-drive supply current for the B-sample (DRV3255-Q1 from the 12 V rail)
line("6. B-sample gate-drive current")
qg, n_par, f_sw = 216e-9, 4, 16e3     # Qg max of the IAU*300N10S5N015 class; 4 in parallel (as TIDM-02017)
print(f"6 switches x {n_par} x {qg*1e9:.0f} nC x {f_sw/1e3:.0f} kHz = {6*n_par*qg*f_sw*1e3:.0f} mA average")

# 7. CAN split termination
line("7. CAN termination")
print("split termination 2 x 60 Ohm = 120 Ohm per end; two ends in parallel = 60 Ohm bus load")
