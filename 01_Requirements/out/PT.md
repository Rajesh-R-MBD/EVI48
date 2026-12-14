| ID | Requirement | Traces to | Verify |
|---|---|---|---|
| PT-01 | **Peak torque:** Deliver 42 Nm motor torque from 0 to about 1,800 rpm for 30 s at a DC voltage of 44 V or more. | CR-02, VR-02, VR-03 | MIL, Bench |
| PT-02 | **Peak power:** Deliver 8 kW mechanical power from about 1,800 to 5,000 rpm for 30 s at 44 V or more. | CR-02, VR-03 | MIL |
| PT-03 | **Continuous power:** Deliver 4.5 kW continuously (30-minute power per IS 17191 Part 3) at about 5,200 rpm and 45 °C ambient. | VR-04, RG-05, RG-06 | MIL, Analysis |
| PT-04 | **Maximum speed:** Control the motor up to 6,000 rpm using field weakening. | VR-01 | MIL |
| PT-05 | **Phase current:** Supply 300 A peak phase current for 30 s and 150 A rms continuously (to be confirmed with the customer's motor data). | CR-02, VR-04 | Analysis, Bench |
| PT-06 | **DC-link current:** Draw up to 240 A from the DC link when motoring at 39 V; limit regeneration current to the BMS-reported limit. | CR-05, VR-07 | MIL, HIL-lite |
| PT-07 | **Torque accuracy:** Keep steady-state torque error within ±5% of the request or ±1 Nm, whichever is larger. | CR-02 | MIL, Bench |
| PT-08 | **Torque response:** Keep the torque rise time (10 to 90%) at 10 ms or less for steps inside the envelope. | VR-03 | MIL, PIL |
| PT-09 | **Efficiency:** Reach at least 97% inverter efficiency at the continuous operating point and 95% at 25% load. | CR-11 | Bench, Analysis |
| PT-10 | **Switching frequency:** Switch at 16 kHz or higher in normal operation. | CR-13 | Bench |
| PT-11 | **Zero-speed hold:** Hold zero speed against at least 31 Nm for 5 s; in speed mode, keep steady-state error within ±30 rpm. | VR-06 | MIL, HIL-lite |
| PT-12 | **Regenerative torque:** Provide up to 30 Nm regenerative torque, limited by the BMS charge-current limit and the DC voltage. | VR-07 | MIL |
| PT-13 | **Start-up time:** Reach Standby within 300 ms of wake-up, and Run within 100 ms of all enable conditions being met. | CR-16 | PIL, HIL-lite |
| PT-14 | **Voltage operating range:** Give full performance from 44 to 58 V, derate linearly from 44 down to 39 V, and disable torque below 36 V or above 60 V. | CR-01, RG-03 | MIL, HIL-lite |