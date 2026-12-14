# Stakeholder analysis
> Draft. Check each requirement ID against requirements v0.3 and rewrite in your own words.

| Stakeholder | What they need from the inverter | Answered by |
|---|---|---|
| Driver | Smooth torque, regenerative braking, no unintended torque, a safe state after any fault | PT requirements, FR-08, SR requirements incl. SR-06 |
| Vehicle maker (OEM) | Torque control over CAN, status and fault reporting, fit in the 48 V system | FR (CAN), VR requirements, FR-27 |
| Battery and BMS supplier | Voltage and current inside pack limits; precharge and contactor stay with the BMS | Decision D7, voltage limits 39 to 58 V |
| Service engineer | Fault codes, freeze frames, reprogramming with a standard tester | FR-20 to FR-22 |
| Manufacturing | Fast end-of-line programming, calibration, a test record per unit | NFR-20 to NFR-24 |
| Regulator | Voltage class A, functional safety, L5 approval rules | RG and SR requirements, ASIL B target |

**Conflict to watch:** the driver wants strong regenerative braking; the BMS must keep charge current and voltage within limits. The torque manager's regeneration limit, set from BMS signals, resolves it.
