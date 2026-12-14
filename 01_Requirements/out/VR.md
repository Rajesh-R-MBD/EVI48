| ID | Requirement | Source | Traces to | Verify |
|---|---|---|---|---|
| VR-01 | **Top speed:** Reach 55 km/h at GVW on a level road in Boost mode. | [Class benchmark](https://mahindralastmilemobility.com/treoxtra): 55 km/h | CR-01, CR-02 | MIL |
| VR-02 | **Hill start:** Start and climb a 15% grade at GVW. | Above the [class figure of 12.7%](https://tractorkarvan.com/commercial-vehicle/variant/mahindra/e-rickshaw/treo-hrt) | CR-01, CR-02 | MIL |
| VR-03 | **Acceleration:** Accelerate from 0 to 30 km/h in 6 s or less at GVW on a level road. | Traffic flow; the derivation gives 5.4 s | CR-02 | MIL |
| VR-04 | **Sustained cruise:** Sustain 55 km/h on a level road at GVW for at least 30 minutes without derating. | Highway stretches between towns | CR-09 | MIL, Analysis |
| VR-05 | **Reverse speed:** Limit reverse speed to 10 km/h. | Manoeuvring safety | CR-04 | MIL, HIL-lite |
| VR-06 | **Hill hold:** Hold the vehicle on grades up to 15% for at least 5 s after brake release, with roll-back of 0.2 m or less. | Hill-hold assist feature | CR-04 | MIL, HIL-lite |
| VR-07 | **Regenerative deceleration:** Provide calibratable regenerative deceleration up to 1.0 m/s² on throttle release and 1.5 m/s² on brake, within battery limits. | Energy recovery | CR-05 | MIL |
| VR-08 | **Economy mode:** In Economy mode, cap speed at 45 km/h and power at 5.5 kW (both calibratable). | Range extension | CR-04 | MIL, HIL-lite |
| VR-09 | **No movement while charging:** Prevent movement by the vehicle's own propulsion while the charging connector is connected. | [UN R136 para 5.3](https://eur-lex.europa.eu/eli/reg/2019/1120/oj/eng) | RG-01, RG-02, RG-13 | HIL-lite |
| VR-10 | **Reverse interlock:** Prevent reverse from engaging while the vehicle moves forward. | [UN R136 para 5.3.1.4](https://eur-lex.europa.eu/eli/reg/2019/1120/oj/eng) | RG-01, RG-02, RG-13 | HIL-lite |