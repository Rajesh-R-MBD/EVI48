| ID | Requirement | Source | Verify |
|---|---|---|---|
| CR-01 | **Vehicle application:** Suit L5 passenger and cargo e-3Ws with a 48 V lithium-ion battery and a GVW up to 720 kg. | [Reference class](https://www.91trucks.com/three-wheelers/mahindra/treo): 48 V, 720 kg GVW | Review |
| CR-02 | **Motor class:** Drive a 3-phase PMSM delivering up to 42 Nm and 8 kW peak, with Hall-sensor position feedback. | [Class benchmark](https://mahindralastmilemobility.com/treoxtra): 8 kW, 42 Nm | MIL, Bench |
| CR-03 | **Calibratable platform:** Make motor parameters, limits and maps calibratable so one hardware fits several motors and vehicles. | OEM variants on one platform | Review, Bench |
| CR-04 | **Drive features:** Support Forward/Neutral/Reverse, Economy and Boost modes, and hill-hold assist as commanded by the VCU. | Class features: [FNR, Economy, Boost](https://tractorkarvan.com/commercial-vehicle/variant/mahindra/e-rickshaw/treo-hrt); [hill hold](https://mahindralastmilemobility.com/treoxtra) | MIL, HIL-lite |
| CR-05 | **Regeneration:** Provide regenerative braking on throttle release and on brake request, within the battery's charge limits. | Range and brake wear | MIL, HIL-lite |
| CR-06 | **Vehicle network:** Communicate with VCU, BMS, cluster and telematics over CAN 2.0B at 500 kbit/s, using a jointly agreed DBC. | OEM E/E architecture | HIL-lite |
| CR-07 | **Workshop diagnostics:** Let workshops read and clear faults, read live data and identify software versions with a standard UDS tester. | After-sales service | HIL-lite |
| CR-08 | **Software update:** Allow software updates over CAN in the workshop, and be prepared for over-the-air updates through telematics. | Field fixes without part replacement | HIL-lite, Review |
| CR-09 | **Indian operating conditions:** Work in Indian climate and roads: -20 to +60 °C ambient, dust, monsoon water and rough-road vibration. | Usage profile | Analysis, Bench |
| CR-10 | **Durability:** Support the vehicle warranty of 5 years or 120,000 km without loss of function. | [Class warranty](https://mahindralastmilemobility.com/treoxtra): 5 years or 120,000 km | Analysis |
| CR-11 | **Efficiency:** Reach at least 95% controller efficiency at typical operating points. | [Tier-1 benchmark](https://www.hella.com/microsite-electronics/en/Products/Motor-Controllers-2-3-Wheeler-4861/): efficiency above 95% | Bench, Analysis |
| CR-12 | **Safe behaviour:** Never cause unintended movement or unexpected braking through an inverter fault; apply ISO 26262 as agreed in the development interface agreement. | OEM safety policy | Analysis, HIL-lite |
| CR-13 | **Acoustic comfort:** Keep inverter switching noise inaudible in the passenger cabin in normal driving. | Passenger comfort | Bench |
| CR-14 | **Cost and localisation:** Meet the OEM target cost (to be agreed) and allow manufacturing in India for incentive localisation rules. | [PMP already requires domestic assembly of traction motor controllers for e-trucks](https://www.energetica-india.net/news/mhi-tightens-localisation-norms-for-n2-n3-e-trucks-under-pm-e-drive) | Review |
| CR-15 | **Field data:** Log fault and usage data (temperatures, peak currents, operating hours) for warranty analysis. | Warranty cost control | HIL-lite |
| CR-16 | **Ready to drive:** Be ready to drive within 1 s of key-on. | Driver experience | PIL, HIL-lite |