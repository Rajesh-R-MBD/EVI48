"""EVI-48 Phase 2: allocate every system requirement to an architecture element.

Reads the Phase 1 single source (requirements_data.py), checks that all 71
system requirements are allocated, and renders the allocation table.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "01_Requirements"))
from requirements_data import DOWNSTREAM  # noqa: E402

# element -> (layer, short description)
ELEMENTS = {
    "Power stage": "HW", "Controller board": "HW", "Supplies": "HW", "Housing and connectors": "Mech",
    "Motor control": "SW", "Torque manager": "SW", "Mode manager": "SW", "Sensor processing": "SW",
    "Protection and faults": "SW", "Safety monitor": "SW", "Comms stack": "SW", "Diagnostics": "SW",
    "Calibration": "SW", "Bootloader": "SW", "Scheduler": "SW", "All software": "SW",
    "Safety concept": "Safety", "Process": "Process", "End-of-line": "Mfg",
}

# requirement -> (elements, disciplines, phases)
A = {
    "PT-01": (["Power stage", "Motor control"], ["Electronics", "Control"], [3, 5]),
    "PT-02": (["Power stage", "Motor control"], ["Electronics", "Control"], [3, 5]),
    "PT-03": (["Power stage", "Housing and connectors"], ["Electronics", "Mechanical"], [3, 7]),
    "PT-04": (["Motor control"], ["Control"], [5]),
    "PT-05": (["Power stage"], ["Procurement", "Electronics"], [3]),
    "PT-06": (["Power stage", "Torque manager"], ["Electronics", "Software"], [3, 9]),
    "PT-07": (["Motor control", "Sensor processing", "Calibration"], ["Control", "Calibration"], [5, 16]),
    "PT-08": (["Motor control", "Scheduler"], ["Control"], [5, 13]),
    "PT-09": (["Power stage", "Motor control"], ["Electronics", "Control"], [3, 5]),
    "PT-10": (["Power stage", "Scheduler"], ["Electronics", "Software"], [3, 12]),
    "PT-11": (["Motor control", "Sensor processing"], ["Control"], [5]),
    "PT-12": (["Torque manager", "Motor control"], ["Control"], [5]),
    "PT-13": (["Scheduler", "Mode manager"], ["Software"], [10]),
    "PT-14": (["Torque manager", "Power stage"], ["Software", "Electronics"], [3, 9]),
    "FR-01": (["Mode manager"], ["Software"], [6, 9]),
    "FR-02": (["Mode manager"], ["Software", "Safety"], [6, 9]),
    "FR-03": (["Torque manager", "Motor control"], ["Control"], [5, 6]),
    "FR-04": (["Torque manager"], ["Software"], [6]),
    "FR-05": (["Torque manager", "Safety monitor"], ["Software", "Safety"], [6, 17]),
    "FR-06": (["Torque manager", "Calibration"], ["Software", "Calibration"], [6, 16]),
    "FR-07": (["Torque manager"], ["Control"], [5]),
    "FR-08": (["Torque manager"], ["Control"], [5]),
    "FR-09": (["Motor control", "Torque manager"], ["Control"], [5]),
    "FR-10": (["Motor control", "Calibration"], ["Control", "Calibration"], [5, 16]),
    "FR-11": (["Motor control"], ["Control"], [5]),
    "FR-12": (["Torque manager", "Sensor processing", "Calibration"], ["Control", "Calibration"], [5, 16]),
    "FR-13": (["Torque manager"], ["Software"], [6]),
    "FR-14": (["Protection and faults", "Power stage"], ["Electronics", "Software"], [3, 10]),
    "FR-15": (["Sensor processing", "Protection and faults"], ["Software", "Safety"], [6, 17]),
    "FR-16": (["Protection and faults", "Power stage"], ["Electronics", "Safety"], [3, 17]),
    "FR-17": (["Mode manager", "Protection and faults"], ["Software"], [6]),
    "FR-18": (["Comms stack", "Controller board"], ["Software", "Electronics"], [4, 10]),
    "FR-19": (["Comms stack", "Safety monitor"], ["Software", "Safety"], [4, 10]),
    "FR-20": (["Diagnostics"], ["Software"], [15]),
    "FR-21": (["Diagnostics"], ["Software"], [15]),
    "FR-22": (["Diagnostics"], ["Software"], [15]),
    "FR-23": (["Bootloader"], ["Software"], [10]),
    "FR-24": (["Calibration"], ["Software"], [16]),
    "FR-25": (["Comms stack"], ["Software"], [4]),
    "FR-26": (["Mode manager", "Controller board"], ["Software", "Electronics"], [3, 9]),
    "FR-27": (["Comms stack", "Sensor processing"], ["Software"], [4]),
    "NFR-01": (["Power stage"], ["Electronics", "Procurement"], [3]),
    "NFR-02": (["Supplies"], ["Electronics"], [3]),
    "NFR-03": (["Supplies"], ["Electronics"], [3, 12]),
    "NFR-04": (["Housing and connectors", "Power stage"], ["Mechanical", "Procurement"], [3]),
    "NFR-05": (["Housing and connectors"], ["Mechanical"], [3]),
    "NFR-06": (["Housing and connectors", "Controller board"], ["Mechanical"], [3]),
    "NFR-07": (["Controller board", "Power stage"], ["Electronics"], [3, 18]),
    "NFR-08": (["Power stage", "Housing and connectors"], ["Electronics", "Procurement"], [3]),
    "NFR-09": (["Housing and connectors"], ["Mechanical"], [3]),
    "NFR-10": (["All software"], ["Software"], [9]),
    "NFR-11": (["All software"], ["Software"], [11]),
    "NFR-12": (["Scheduler"], ["Software"], [9, 13]),
    "NFR-13": (["All software"], ["Software"], [13]),
    "NFR-14": (["Diagnostics"], ["Software"], [15]),
    "NFR-15": (["Diagnostics", "End-of-line"], ["Manufacturing"], [15, 18]),
    "NFR-16": (["Process"], ["Process"], [18]),
    "NFR-17": (["Bootloader", "Diagnostics"], ["Software"], [10, 15]),
    "NFR-18": (["Process"], ["Procurement"], [3, 18]),
    "NFR-19": (["Process"], ["Process"], [18]),
    "NFR-20": (["Bootloader", "End-of-line"], ["Software", "Manufacturing"], [10, 18]),
    "NFR-21": (["Sensor processing", "Calibration", "End-of-line"], ["Calibration", "Manufacturing"], [16, 18]),
    "NFR-22": (["Sensor processing", "Calibration", "End-of-line"], ["Control", "Manufacturing"], [5, 16, 18]),
    "NFR-23": (["Diagnostics", "End-of-line"], ["Software", "Manufacturing"], [15, 18]),
    "NFR-24": (["Controller board", "Power stage"], ["Electronics", "Manufacturing"], [3, 12]),
    "SR-01": (["Safety concept"], ["Safety"], [17]),
    "SR-02": (["Safety concept"], ["Safety"], [17]),
    "SR-03": (["Safety concept"], ["Safety"], [17]),
    "SR-04": (["Safety concept"], ["Safety"], [17]),
    "SR-05": (["Safety monitor"], ["Safety", "Software"], [9, 17]),
    "SR-06": (["Power stage", "Protection and faults"], ["Electronics", "Safety"], [3, 17]),
    "SR-07": (["Safety monitor", "Comms stack"], ["Safety", "Software"], [17]),
    "SR-08": (["Sensor processing", "Safety monitor"], ["Safety"], [17]),
    "SR-09": (["Controller board", "Scheduler"], ["Electronics", "Safety"], [3, 17]),
    "SR-10": (["Power stage", "Protection and faults"], ["Electronics", "Safety"], [3, 17]),
    "SR-11": (["Controller board", "Mode manager"], ["Electronics", "Safety"], [3, 17]),
    "SR-12": (["Supplies", "Controller board", "Power stage"], ["Electronics", "Safety"], [12, 17]),
}

system = {r["id"]: r for reqs in DOWNSTREAM.values() for r in reqs}
missing = sorted(set(system) - set(A))
extra = sorted(set(A) - set(system))
bad = [e for v in A.values() for e in v[0] if e not in ELEMENTS]
if missing or extra or bad:
    sys.exit(f"missing={missing} extra={extra} unknown elements={bad}")

lines = ["| Requirement | Allocated to | Discipline | Designed in |", "|---|---|---|---|"]
for rid, r in system.items():
    els, disc, ph = A[rid]
    lines.append(f"| {rid} {r['title']} | {', '.join(els)} | {', '.join(disc)} | "
                 f"{'Phase ' + ', '.join(str(p) for p in ph)} |")
out = pathlib.Path(__file__).parent / "out"
out.mkdir(exist_ok=True)
(out / "allocation.md").write_text("\n".join(lines), encoding="utf-8")

from collections import Counter  # noqa: E402
disc = Counter(d for v in A.values() for d in v[1])
els = Counter(e for v in A.values() for e in v[0])
print(f"OK: {len(A)} of {len(system)} system requirements allocated")
print("by discipline:", dict(disc.most_common()))
print("by element:", dict(els.most_common()))
