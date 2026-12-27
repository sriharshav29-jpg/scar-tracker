import json
import os
import random

from rubric import CHECKS

IDS = [c["id"] for c in CHECKS]

# Each section has a good version, and one or more weakened versions. All fake data.
SECTIONS = [
    ("problem_scope", {
        "good": "Response to SCAR-2026-001: 6205 bearings, lot L4411, 3 customer returns for noise after run-in (about 2,000 pcs in the lot).",
        "bad": "Thank you for your SCAR. We have reviewed it.",
    }),
    ("containment", {
        "good": "Containment (completed 12/20): we sorted 100% of our stock (1,200 pcs), our WIP (800 pcs), and parts in transit using an NVH test against limit samples. 38 pcs were rejected. The customer is sorting their stock with the same limit samples.",
        "bad": "Containment: none was needed.",
    }),
    ("certified_material", {
        "good": "Certified parts carry a green dot on the carton and a 'C' suffix on the date code, starting with the shipment of 12/21.",
        "bad": "",
    }),
    ("root_cause_is_cause", {
        "good": "Root cause: the greasing station filter was bypassed after a maintenance change on 11/04, so particles above 50 microns entered the grease.",
        "bad": "Root cause: operator error.",
    }),
    ("root_cause_evidence", {
        "good": "Evidence: teardown of the 3 returned units showed debris in the grease. Particle count data, photos, and a 5-Why are attached.",
        "bad": "",
    }),
    ("escape_point", {
        "good": "Escape: the final NVH limit was set at 0.8 g, too wide to detect this noise, and it was never validated against a known-bad sample.",
        "bad": "",
    }),
    ("corrective", {
        "good": "Corrective actions: (1) Install a fixed in-line filter with a flow interlock so the station cannot run without it. Owner: Maintenance, due 1/10. (2) Tighten the NVH limit to 0.5 g and validate it with limit samples. Owner: Quality, due 1/05. (3) Add the filter check to the daily start-up checklist. Owner: Production, due 12/28.",
        "no_plan": "Corrective actions: (1) Install a fixed in-line filter with a flow interlock so the station cannot run without it. (2) Tighten the NVH limit to 0.5 g and validate it with limit samples. (3) Add the filter check to the daily start-up checklist.",
        "weak": "Corrective actions: all operators have been reminded to follow the procedure, and the maintenance team will be retrained.",
    }),
    ("verification", {
        "good": "Verification: we will track the NVH reject rate and customer returns over the next 20 lots and 90 days. Success means zero noise returns and no weekly particle count above 25 microns.",
        "bad": "Verification: we will monitor performance going forward.",
    }),
    ("prevention", {
        "good": "Prevention: the PFMEA and control plan are updated (attached), and the same filter interlock is being added to the other two greasing stations by 1/20.",
        "bad": "",
    }),
]

# Breaking one check also makes these fail, because they depend on it.
DEPENDS = {
    "containment": {"certified_material"},
    "root_cause_is_cause": {"root_cause_evidence"},
    "corrective_action_systemic": {"action_plan"},
}


def expand(broken):
    out = set(broken)
    for b in broken:
        out |= DEPENDS.get(b, set())
    return out


def build(failing):
    parts = []
    for key, texts in SECTIONS:
        if key == "corrective":
            if "corrective_action_systemic" in failing:
                state = "weak"
            elif "action_plan" in failing:
                state = "no_plan"
            else:
                state = "good"
        else:
            state = "bad" if key in failing else "good"
        if texts[state]:
            parts.append(texts[state])
    return "\n\n".join(parts)


random.seed(11)
cases = [("all_good", set())]
for check_id in IDS:
    cases.append((f"single_{check_id}", {check_id}))

seen = set()
while len(seen) < 10:
    combo = frozenset(random.sample(IDS, random.randint(2, 4)))
    seen.add(combo)
for i, combo in enumerate(sorted(seen, key=sorted), 1):
    cases.append((f"combo_{i:02d}", set(combo)))

out = []
for name, broken in cases:
    failing = expand(broken)
    out.append({"name": name, "expected_fail": sorted(failing), "text": build(failing)})

os.makedirs("testset", exist_ok=True)
json.dump(out, open("testset/auto.json", "w"), indent=2)
print("Wrote testset/auto.json with", len(out), "cases")