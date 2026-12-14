| ID | Requirement | Traces to | Verify |
|---|---|---|---|
| NFR-01 | **Traction supply:** Operate from a 48 V nominal battery over 39 to 58 V, with the working voltage never above 60 V. | RG-03, RG-09 | Analysis, Bench |
| NFR-02 | **Logic supply:** Run the control electronics from the 12 V auxiliary supply over 9 to 16 V, waking on KL15 or CAN. | CR-01 | Bench |
| NFR-03 | **Sleep current:** Draw 1 mA or less from the 12 V supply in sleep. | CR-01 | Bench |
| NFR-04 | **Temperature range:** Operate from -20 to +60 °C ambient with full performance up to +45 °C; survive storage from -40 to +85 °C. | CR-09, RG-05 | Analysis, Bench |
| NFR-05 | **Ingress protection:** Achieve IP67 for the housing and connectors. | CR-09, RG-08 | Bench |
| NFR-06 | **Vibration and shock:** Withstand the customer's e-3W vibration and shock profile, using ISO 16750-3 as the reference. | CR-09 | Analysis, Bench |
| NFR-07 | **EMC:** Pass the OEM's component EMC specification, which flows down the vehicle's AIS-004 Part 3 (Rev. 1) requirements. | RG-04, RG-05 | Bench |
| NFR-08 | **Lifetime:** Achieve a design life of at least 8 years or 20,000 operating hours under the agreed mission profile. | CR-10 | Analysis |
| NFR-09 | **Size and mass:** Stay within 2.5 kg and 2.0 litres (targets to agree with the OEM). | CR-01 | Review |
| NFR-10 | **Coding standard:** Write production C to MISRA C:2012 with documented deviations, and close all static-analysis findings. | CR-12 | Review, SIL |
| NFR-11 | **Test coverage:** Reach 100% statement and at least 90% branch coverage in unit tests, and MC/DC on safety-related units. | CR-12 | SIL |
| NFR-12 | **Timing budget:** Run current control at the PWM rate and keep worst-case CPU load at 70% or less. | PT-08 | PIL |
| NFR-13 | **Memory budget:** Keep flash and RAM use at 75% or less at each release. | CR-03, CR-08 | PIL |
| NFR-14 | **Identification:** Make hardware and software versions, serial number and calibration ID readable over UDS. | CR-07 | HIL-lite |
| NFR-15 | **End-of-line self-test:** Provide an end-of-line self-test routine over UDS that checks supplies, sensors, gate drive and CAN, and reports pass or fail for each item. | CR-14 | HIL-lite |
| NFR-16 | **Process:** Develop to an ASPICE capability level 2 aligned process with bidirectional traceability. | CR-12, RG-10 | Review |
| NFR-17 | **Security:** Require security access for write and reprogramming services, and authenticate firmware images. | CR-08, RG-12 | HIL-lite, Review |
| NFR-18 | **Design to cost:** Keep a costed bill of materials for every release, preferring parts available from Indian distributors or local makers. | CR-14 | Review |
| NFR-19 | **Type-approval data:** Deliver a technical data sheet and test reports (peak and 30-minute power, maximum speed, efficiency, EMC) for the OEM's type-approval file. | RG-05, RG-06, RG-07 | Review |
| NFR-20 | **End-of-line programming:** Program the application and calibration data at end of line over CAN through the bootloader, without a debugger, in 60 s or less. | CR-14, CR-08 | HIL-lite, Bench |
| NFR-21 | **Current-sensor calibration:** Measure and store each phase-current sensor's gain at end of line, leaving a gain error of 1% or less; measure offsets at every start-up with the PWM off. | CR-14, PT-07 | Bench |
| NFR-22 | **Position-sensor alignment:** Learn and store the Hall-sensor transition angles relative to the rotor at end of line, to within 3 degrees electrical. | CR-14, PT-07 | Bench |
| NFR-23 | **End-of-line record:** Store the end-of-line result with its station and date in non-volatile memory, readable over UDS. | CR-14, CR-15 | HIL-lite |
| NFR-24 | **Test access:** Provide test points for every supply rail, gate-drive signal and sensor output, reachable by a bed-of-nails fixture from one side of the board. | CR-14 | Review |