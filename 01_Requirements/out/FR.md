| ID | Requirement | Traces to | Verify |
|---|---|---|---|
| FR-01 | **Operating modes:** Implement the modes Off, Init, Standby, Ready, Run, Derated, LimpHome, Fault and Shutdown with a defined transition table, and report the mode on CAN. | CR-07, CR-12 | MIL, SIL |
| FR-02 | **Torque enable:** Produce torque only in Run, which requires the VCU's active-driving-possible flag, BMS ready, DC voltage in range, no severe fault and no charger connected. | CR-12, RG-02, VR-09 | MIL, HIL-lite |
| FR-03 | **Torque control:** Follow the VCU torque request within the available envelope: the minimum of motor capability, thermal, voltage and BMS limits. | CR-02, PT-01, PT-02 | MIL, SIL |
| FR-04 | **Drive direction:** Apply Forward, Neutral and Reverse from the VCU; give zero torque in Neutral. | CR-04 | MIL, HIL-lite |
| FR-05 | **Reverse interlock:** Reject reverse requests while forward speed exceeds 3 km/h (about 280 rpm), and limit reverse to 10 km/h (about 940 rpm). | RG-02, VR-05, VR-10 | MIL, HIL-lite |
| FR-06 | **Drive modes:** Apply Economy and Boost limits for speed, power and torque ramps from a calibratable table. | CR-04, VR-08 | MIL |
| FR-07 | **Speed limiter:** Limit motor speed to the active mode's limit by reducing torque, with overshoot of 2 km/h or less. | VR-01, VR-05, VR-08 | MIL |
| FR-08 | **Regeneration:** Execute negative torque requests within the BMS charge-current limit and a DC-voltage ceiling of 58 V. | CR-05, VR-07, PT-12 | MIL, HIL-lite |
| FR-09 | **Hill hold:** On VCU request, hold zero speed for up to 5 s, then hand over smoothly to the torque request. | CR-04, VR-06, PT-11 | MIL, HIL-lite |
| FR-10 | **MTPA:** Below base speed, take d/q current references from a calibratable maximum-torque-per-ampere table. | PT-01, CR-11 | MIL |
| FR-11 | **Field weakening:** Above base speed, keep current control up to 6,000 rpm using voltage-feedback field weakening. | PT-04 | MIL, SIL |
| FR-12 | **Thermal derating:** Derate torque from MOSFET, motor-winding and DC-link capacitor temperatures using calibratable curves, and flag derating on CAN. | CR-09, PT-03 | MIL, HIL-lite |
| FR-13 | **Voltage derating:** Derate power linearly from 44 V down to 39 V, disable torque below 36 V, and limit regeneration above 56 V. | PT-14, RG-03 | MIL, HIL-lite |
| FR-14 | **Protections:** Detect and react to overcurrent, DC over- and undervoltage, overspeed, overtemperature, phase loss and short circuit per the fault-reaction matrix. | CR-12 | MIL, HIL-lite |
| FR-15 | **Sensor monitoring:** Monitor current, DC-voltage, temperature and position sensors for range and plausibility, and react per the fault-reaction matrix. | CR-12 | MIL, HIL-lite |
| FR-16 | **Safe-state selection:** Select freewheeling below the uncontrolled-generator speed and active short circuit above it. | CR-12, RG-03 | MIL, HIL-lite |
| FR-17 | **Limp-home:** On degradable faults, continue with torque of 50% or less and speed of 25 km/h or less, and report limp-home on CAN. | CR-04, CR-12 | MIL, HIL-lite |
| FR-18 | **CAN interface:** Receive VCU commands and BMS limits, and transmit status, feedback and fault messages per the DBC at the defined cycle times. | CR-06 | HIL-lite |
| FR-19 | **Command validation:** Check alive counter, CRC and range on safety-relevant commands; after 3 missed cycles, ramp torque to zero and set a DTC. | CR-06, CR-12 | SIL, HIL-lite |
| FR-20 | **UDS services:** Support UDS services 0x10, 0x11, 0x14, 0x19, 0x22, 0x27, 0x28, 0x2E, 0x31, 0x3E and 0x85 over ISO-TP. | CR-07 | HIL-lite |
| FR-21 | **DTC handling:** Store DTCs with ISO 14229 status bits, debouncing, freeze frames and aging in non-volatile memory. | CR-07, CR-15 | SIL, HIL-lite |
| FR-22 | **Usage logging:** Log operating hours, energy throughput, peak currents and temperature histograms for warranty analysis. | CR-10, CR-15 | HIL-lite |
| FR-23 | **Reprogramming:** Support flash reprogramming over UDS (0x34, 0x36, 0x37) with an image integrity and authenticity check. | CR-08 | HIL-lite |
| FR-24 | **Calibration access:** Expose calibration parameters over XCP on CAN in development builds, and disable this access in production builds. | CR-03 | HIL-lite, Review |
| FR-25 | **AVAS and cluster data:** Broadcast motor speed and rotation direction every 10 ms for the AVAS unit and the instrument cluster. | RG-11, CR-06 | HIL-lite |
| FR-26 | **Charging interlock:** Inhibit propulsion torque while the charger-connected signal is active. | RG-02, VR-09 | MIL, HIL-lite |
| FR-27 | **Precharge support:** Report DC-link voltage every 10 ms so the BMS can confirm precharge before closing its contactor. | CR-06 | HIL-lite |