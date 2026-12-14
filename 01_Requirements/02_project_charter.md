# Project charter
> Draft. Rewrite in your own words, then delete this line.

**Objective:** run a complete Tier-1 style V-cycle for a traction inverter controller, from requirements to a model validated against its requirements, and record every decision so it can be defended.

**Deliverables:** Requirements Specification, System Architecture, Hardware Selection Report, Safety Concept, Motor Control Design, Plant Modeling, Simulink Architecture, MIL Test Report, Traceability Matrix, Portfolio Summary.

| Milestone | Date |
|---|---|
| Level 1 starts | 1 Dec 2026 |
| Checkpoint 1: review and safety concept | 20 Dec 2026 |
| Checkpoint 2: plant models | 17 Jan 2027 |
| Checkpoint 3: MIL tests | 14 Feb 2027 |
| v1.0 tagged | 21 Feb 2027 |
| Level 1 closed | 28 Feb 2027 |

**Effort:** about 108 hours at 10 hours a week, plus a buffer week. No hardware is bought in Level 1.

**Roles:** I own the project, build every model, run every test and make every decision. An AI assistant drafts documents and reference scripts and reviews my work.

**Top risks:**
- Fewer hours than planned: buffer week and checkpoints.
- No real motor datasheet: assumed parameters, checked by the torque-speed envelope in week 5.
- No Stateflow: the state machine becomes a MATLAB Function block.

**Change control:** decisions are numbered (D1, D2, ...) with the reason recorded. Requirements change only through requirements_data.py, with the version raised.
