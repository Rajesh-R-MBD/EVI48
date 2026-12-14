| Requirement | Allocated to | Discipline | Designed in |
|---|---|---|---|
| PT-01 Peak torque | Power stage, Motor control | Electronics, Control | Phase 3, 5 |
| PT-02 Peak power | Power stage, Motor control | Electronics, Control | Phase 3, 5 |
| PT-03 Continuous power | Power stage, Housing and connectors | Electronics, Mechanical | Phase 3, 7 |
| PT-04 Maximum speed | Motor control | Control | Phase 5 |
| PT-05 Phase current | Power stage | Procurement, Electronics | Phase 3 |
| PT-06 DC-link current | Power stage, Torque manager | Electronics, Software | Phase 3, 9 |
| PT-07 Torque accuracy | Motor control, Sensor processing, Calibration | Control, Calibration | Phase 5, 16 |
| PT-08 Torque response | Motor control, Scheduler | Control | Phase 5, 13 |
| PT-09 Efficiency | Power stage, Motor control | Electronics, Control | Phase 3, 5 |
| PT-10 Switching frequency | Power stage, Scheduler | Electronics, Software | Phase 3, 12 |
| PT-11 Zero-speed hold | Motor control, Sensor processing | Control | Phase 5 |
| PT-12 Regenerative torque | Torque manager, Motor control | Control | Phase 5 |
| PT-13 Start-up time | Scheduler, Mode manager | Software | Phase 10 |
| PT-14 Voltage operating range | Torque manager, Power stage | Software, Electronics | Phase 3, 9 |
| FR-01 Operating modes | Mode manager | Software | Phase 6, 9 |
| FR-02 Torque enable | Mode manager | Software, Safety | Phase 6, 9 |
| FR-03 Torque control | Torque manager, Motor control | Control | Phase 5, 6 |
| FR-04 Drive direction | Torque manager | Software | Phase 6 |
| FR-05 Reverse interlock | Torque manager, Safety monitor | Software, Safety | Phase 6, 17 |
| FR-06 Drive modes | Torque manager, Calibration | Software, Calibration | Phase 6, 16 |
| FR-07 Speed limiter | Torque manager | Control | Phase 5 |
| FR-08 Regeneration | Torque manager | Control | Phase 5 |
| FR-09 Hill hold | Motor control, Torque manager | Control | Phase 5 |
| FR-10 MTPA | Motor control, Calibration | Control, Calibration | Phase 5, 16 |
| FR-11 Field weakening | Motor control | Control | Phase 5 |
| FR-12 Thermal derating | Torque manager, Sensor processing, Calibration | Control, Calibration | Phase 5, 16 |
| FR-13 Voltage derating | Torque manager | Software | Phase 6 |
| FR-14 Protections | Protection and faults, Power stage | Electronics, Software | Phase 3, 10 |
| FR-15 Sensor monitoring | Sensor processing, Protection and faults | Software, Safety | Phase 6, 17 |
| FR-16 Safe-state selection | Protection and faults, Power stage | Electronics, Safety | Phase 3, 17 |
| FR-17 Limp-home | Mode manager, Protection and faults | Software | Phase 6 |
| FR-18 CAN interface | Comms stack, Controller board | Software, Electronics | Phase 4, 10 |
| FR-19 Command validation | Comms stack, Safety monitor | Software, Safety | Phase 4, 10 |
| FR-20 UDS services | Diagnostics | Software | Phase 15 |
| FR-21 DTC handling | Diagnostics | Software | Phase 15 |
| FR-22 Usage logging | Diagnostics | Software | Phase 15 |
| FR-23 Reprogramming | Bootloader | Software | Phase 10 |
| FR-24 Calibration access | Calibration | Software | Phase 16 |
| FR-25 AVAS and cluster data | Comms stack | Software | Phase 4 |
| FR-26 Charging interlock | Mode manager, Controller board | Software, Electronics | Phase 3, 9 |
| FR-27 Precharge support | Comms stack, Sensor processing | Software | Phase 4 |
| NFR-01 Traction supply | Power stage | Electronics, Procurement | Phase 3 |
| NFR-02 Logic supply | Supplies | Electronics | Phase 3 |
| NFR-03 Sleep current | Supplies | Electronics | Phase 3, 12 |
| NFR-04 Temperature range | Housing and connectors, Power stage | Mechanical, Procurement | Phase 3 |
| NFR-05 Ingress protection | Housing and connectors | Mechanical | Phase 3 |
| NFR-06 Vibration and shock | Housing and connectors, Controller board | Mechanical | Phase 3 |
| NFR-07 EMC | Controller board, Power stage | Electronics | Phase 3, 18 |
| NFR-08 Lifetime | Power stage, Housing and connectors | Electronics, Procurement | Phase 3 |
| NFR-09 Size and mass | Housing and connectors | Mechanical | Phase 3 |
| NFR-10 Coding standard | All software | Software | Phase 9 |
| NFR-11 Test coverage | All software | Software | Phase 11 |
| NFR-12 Timing budget | Scheduler | Software | Phase 9, 13 |
| NFR-13 Memory budget | All software | Software | Phase 13 |
| NFR-14 Identification | Diagnostics | Software | Phase 15 |
| NFR-15 End-of-line self-test | Diagnostics, End-of-line | Manufacturing | Phase 15, 18 |
| NFR-16 Process | Process | Process | Phase 18 |
| NFR-17 Security | Bootloader, Diagnostics | Software | Phase 10, 15 |
| NFR-18 Design to cost | Process | Procurement | Phase 3, 18 |
| NFR-19 Type-approval data | Process | Process | Phase 18 |
| NFR-20 End-of-line programming | Bootloader, End-of-line | Software, Manufacturing | Phase 10, 18 |
| NFR-21 Current-sensor calibration | Sensor processing, Calibration, End-of-line | Calibration, Manufacturing | Phase 16, 18 |
| NFR-22 Position-sensor alignment | Sensor processing, Calibration, End-of-line | Control, Manufacturing | Phase 5, 16, 18 |
| NFR-23 End-of-line record | Diagnostics, End-of-line | Software, Manufacturing | Phase 15, 18 |
| NFR-24 Test access | Controller board, Power stage | Electronics, Manufacturing | Phase 3, 12 |
| SR-01 No unintended propulsion | Safety concept | Safety | Phase 17 |
| SR-02 No destabilising braking | Safety concept | Safety | Phase 17 |
| SR-03 No wrong direction | Safety concept | Safety | Phase 17 |
| SR-04 No movement while charging | Safety concept | Safety | Phase 17 |
| SR-05 Torque monitor | Safety monitor | Safety, Software | Phase 9, 17 |
| SR-06 Safe state | Power stage, Protection and faults | Electronics, Safety | Phase 3, 17 |
| SR-07 Command and direction checks | Safety monitor, Comms stack | Safety, Software | Phase 17 |
| SR-08 Sensor fault detection | Sensor processing, Safety monitor | Safety | Phase 17 |
| SR-09 MCU supervision | Controller board, Scheduler | Electronics, Safety | Phase 3, 17 |
| SR-10 60 V ceiling in faults | Power stage, Protection and faults | Electronics, Safety | Phase 3, 17 |
| SR-11 Independent charging inhibit | Controller board, Mode manager | Electronics, Safety | Phase 3, 17 |
| SR-12 Safe state on loss of 12 V | Supplies, Controller board, Power stage | Electronics, Safety | Phase 12, 17 |