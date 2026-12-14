"""Validate the EVI-48 Phase 1 requirements and render document tables and exports."""
import csv
import pathlib
import sys
from collections import Counter, defaultdict

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from requirements_data import UPSTREAM, DOWNSTREAM, VERSION  # noqa: E402

OUT = pathlib.Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)

ALL = {}
for group in (UPSTREAM, DOWNSTREAM):
    for set_name, reqs in group.items():
        for r in reqs:
            if r["id"] in ALL:
                sys.exit(f"duplicate id {r['id']}")
            ALL[r["id"]] = dict(r, set=set_name)

errors = []
children = defaultdict(list)
for rid, r in ALL.items():
    for t in r.get("traces", []):
        if t not in ALL:
            errors.append(f"{rid} traces to unknown {t}")
        children[t].append(rid)
    if "|" in r["text"] or "|" in r["title"]:
        errors.append(f"{rid} contains a pipe character")
    if not r.get("verify"):
        errors.append(f"{rid} has no verification method")

uncovered = [rid for rid, r in ALL.items() if r["set"] in UPSTREAM and not children.get(rid)]
for rid in uncovered:
    errors.append(f"{rid} has no downstream requirement")
untraced = [rid for rid, r in ALL.items() if r["set"] in DOWNSTREAM and not r.get("traces")]
for rid in untraced:
    errors.append(f"{rid} traces to nothing")

if errors:
    print("\n".join(errors))
    sys.exit(1)


def cell(r):
    return f"**{r['title']}:** {r['text']}"


def table_upstream(reqs, with_traces=False):
    if with_traces:
        lines = ["| ID | Requirement | Source | Traces to | Verify |", "|---|---|---|---|---|"]
        for r in reqs:
            lines.append(f"| {r['id']} | {cell(r)} | {r['source']} | {', '.join(r['traces'])} | {', '.join(r['verify'])} |")
    else:
        lines = ["| ID | Requirement | Source | Verify |", "|---|---|---|---|"]
        for r in reqs:
            lines.append(f"| {r['id']} | {cell(r)} | {r['source']} | {', '.join(r['verify'])} |")
    return "\n".join(lines)


def table_downstream(reqs, safety=False):
    if safety:
        lines = ["| ID | Type | Requirement | Traces to | ASIL | Verify |", "|---|---|---|---|---|---|"]
        for r in reqs:
            lines.append(f"| {r['id']} | {r['kind']} | {cell(r)} | {', '.join(r['traces'])} | {r['asil']} | {', '.join(r['verify'])} |")
    else:
        lines = ["| ID | Requirement | Traces to | Verify |", "|---|---|---|---|"]
        for r in reqs:
            lines.append(f"| {r['id']} | {cell(r)} | {', '.join(r['traces'])} | {', '.join(r['verify'])} |")
    return "\n".join(lines)


(OUT / "CR.md").write_text(table_upstream(UPSTREAM["CR"]), encoding="utf-8")
(OUT / "VR.md").write_text(table_upstream(UPSTREAM["VR"], with_traces=True), encoding="utf-8")
(OUT / "RG.md").write_text(table_upstream(UPSTREAM["RG"]), encoding="utf-8")
for name in ("PT", "FR", "NFR"):
    (OUT / f"{name}.md").write_text(table_downstream(DOWNSTREAM[name]), encoding="utf-8")
(OUT / "SR.md").write_text(table_downstream(DOWNSTREAM["SR"], safety=True), encoding="utf-8")

# trace matrix: upstream -> children
rows = ["| Source requirement | Covered by |", "|---|---|"]
for set_name in ("CR", "VR", "RG"):
    for r in UPSTREAM[set_name]:
        rows.append(f"| {r['id']} {r['title']} | {', '.join(sorted(children[r['id']]))} |")
(OUT / "trace.md").write_text("\n".join(rows), encoding="utf-8")

# summary per set
names = {"CR": "Customer", "VR": "Vehicle-level", "RG": "Regulatory", "PT": "Performance",
         "FR": "Functional", "NFR": "Non-functional", "SR": "Safety (preliminary)"}
summary = ["| Set | Count | Traced |", "|---|---|---|"]
for set_name, label in names.items():
    reqs = [r for r in ALL.values() if r["set"] == set_name]
    traced = "up to source" if set_name in ("CR", "RG") else "all traced up"
    if set_name in UPSTREAM:
        traced = "all covered downstream"
    summary.append(f"| {label} ({set_name}) | {len(reqs)} | {traced} |")
summary.append(f"| **Total** | **{len(ALL)}** | |")
(OUT / "summary.md").write_text("\n".join(summary), encoding="utf-8")

# verification allocation (system-level sets only)
alloc = Counter()
for r in ALL.values():
    if r["set"] in DOWNSTREAM:
        for v in r["verify"]:
            alloc["Review or analysis" if v in ("Review", "Analysis") else v] += 1
order = ["MIL", "SIL", "PIL", "HIL-lite", "Bench", "Review or analysis"]
ver = ["| Verification level | System requirements verified there |", "|---|---|"]
for k in order:
    ver.append(f"| {k} | {alloc[k]} |")
(OUT / "verification.md").write_text("\n".join(ver), encoding="utf-8")

# exports
export = []
for rid, r in ALL.items():
    item = {"id": rid, "set": r["set"], "title": r["title"], "text": r["text"],
            "verify": r["verify"], "status": "draft", "version": VERSION}
    if "source" in r:
        item["source"] = r["source"]
    if r.get("traces"):
        item["traces"] = r["traces"]
    if "asil" in r:
        item["kind"] = r["kind"]
        item["asil"] = r["asil"]
    export.append(item)
(OUT / f"evi48_requirements_v{VERSION}.yaml").write_text(
    yaml.safe_dump(export, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
with open(OUT / f"evi48_requirements_v{VERSION}.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "set", "title", "text", "source", "traces", "verify", "asil"])
    for item in export:
        w.writerow([item["id"], item["set"], item["title"], item["text"], item.get("source", ""),
                    ", ".join(item.get("traces", [])), ", ".join(item["verify"]), item.get("asil", "")])

print(f"OK: {len(ALL)} requirements, all links resolve, every source requirement covered.")
print(dict(Counter(r["set"] for r in ALL.values())))
print(dict(alloc))
