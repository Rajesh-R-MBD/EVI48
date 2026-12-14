# Scope document
> Draft. Rewrite every sentence in your own words, then delete this line.

EVI-48 is a 48 V, 8 kW-peak PMSM traction inverter controller for an L5 electric three-wheeler. Level 1 takes it from requirements to a controller model validated in MIL by 28 February 2027.

| Item | Value |
|---|---|
| Vehicle | L5 electric three-wheeler, Treo class |
| DC supply | 48 V nominal, 39 to 58 V operating, never above 60 V (voltage class A) |
| Power | 8 kW peak, 4.5 kW continuous |
| Motor | PMSM, 4 pole pairs, flux linkage about 23.8 mWb, Hall sensors |
| Torque and speed | 42 Nm peak, 6,000 rpm maximum |
| Vehicle speed | 55 km/h through a single-reduction 8:1 gear |
| Phase current | 300 A peak, 150 A rms continuous |
| Communication | Classic CAN 500 kbit/s, UDS diagnostics |
| Safe states | Freewheel below the uncontrolled-generator speed, ASC above it |

## In scope (Level 1)
Requirements with traceability, system architecture, hardware selection, preliminary safety concept, control design, plant models, Simulink controller model, MIL validation, 10 release documents.

## Out of scope (Level 1)
PCB design, embedded C, SIL, PIL, HIL and hardware testing. Level 2 covers these.

## Constraints
MATLAB Home (no Embedded Coder, Simulink Test or Simulink Coverage). Personal, clean-room work. About 10 hours a week.

## Assumptions
Motor resistance, inductances and inertia are assumed values until a real motor datasheet is found.

## Success criteria
About 40 MIL test cases with results, requirement coverage computed by script, 10 documents exported, v1.0 tagged on 21 February 2027.
