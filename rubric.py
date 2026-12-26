"""Checks used to review a supplier's response to a SCAR.

Each check has:
  id       - short code used in results
  name     - what the check looks at
  question - the yes/no question the reviewer answers
  pass_if  - what a passing response looks like
  fail_if  - what a failing response looks like
  severity - "critical" or "major". Critical gaps usually mean the response is rejected.
"""

CHECKS = [
    {
        "id": "problem_scope",
        "name": "Problem and scope understood",
        "question": "Does the response show the supplier understood the problem and its scope (part, lots or date codes, quantities affected)?",
        "pass_if": "Restates the defect and names the affected lots, date codes, or quantities.",
        "fail_if": "Ignores the specifics, or says no problem was found without evidence.",
        "severity": "major",
    },
    {
        "id": "containment",
        "name": "Containment covers all locations",
        "question": "Does containment cover every place suspect material could be (supplier stock and WIP, in transit, and the customer's stock) and state the sort or inspection method?",
        "pass_if": "Names the locations covered and how the material is sorted or inspected.",
        "fail_if": "No containment, or only one location is covered, or no method is given.",
        "severity": "critical",
    },
    {
        "id": "certified_material",
        "name": "Certified-good material is identifiable",
        "question": "Does the response say how certified-good material will be told apart from suspect material (marking, date code, label) and when it ships?",
        "pass_if": "Describes a marking or identification method and a start date for certified material.",
        "fail_if": "Says nothing about how the customer can recognize good material.",
        "severity": "major",
    },
    {
        "id": "root_cause_is_cause",
        "name": "Root cause is a real cause",
        "question": "Is the stated root cause an actual cause (a condition in the process, equipment, material, or system), and not a restatement of the defect, 'operator error', 'human error', or 'handling damage'?",
        "pass_if": "Names a process, equipment, material, or system condition that produced the defect.",
        "fail_if": "Restates the defect, blames an operator, or names only a general category.",
        "severity": "critical",
    },
    {
        "id": "root_cause_evidence",
        "name": "Root cause is supported by evidence",
        "question": "Is the root cause supported by evidence (data, photos, test or teardown results) or a structured method such as 5-Why, fishbone, or Is/Is-Not?",
        "pass_if": "Cites specific evidence or shows the analysis steps.",
        "fail_if": "States a cause with no evidence or method.",
        "severity": "critical",
    },
    {
        "id": "escape_point",
        "name": "Escape point is explained",
        "question": "Does the response explain why the defect was not caught by the supplier's own inspection or controls?",
        "pass_if": "Identifies the control that failed or was missing and why.",
        "fail_if": "Only addresses why the defect was made, and not why it escaped.",
        "severity": "critical",
    },
    {
        "id": "corrective_action_systemic",
        "name": "Corrective action fixes the system",
        "question": "Does the corrective action remove or control the root cause through a process, design, tooling, packaging, or system change, and not rely only on retraining, reminders, or extra inspection?",
        "pass_if": "At least one action changes the process or system so the cause cannot recur.",
        "fail_if": "Only retraining, a reminder, or more inspection.",
        "severity": "critical",
    },
    {
        "id": "action_plan",
        "name": "Actions have owners and dates",
        "question": "Does each action have an owner and a due date?",
        "pass_if": "Every action lists who is responsible and a date.",
        "fail_if": "No owners or no dates.",
        "severity": "major",
    },
    {
        "id": "verification",
        "name": "Effectiveness verification is planned",
        "question": "Is there a plan to verify the fix worked, stating how, for how long (or how many units or lots), and what result counts as success?",
        "pass_if": "States the method, the period or quantity, and a measurable success criterion.",
        "fail_if": "No verification, or only vague wording such as 'we will monitor'.",
        "severity": "critical",
    },
    {
        "id": "prevention",
        "name": "Recurrence is prevented elsewhere",
        "question": "Does the response cover preventing recurrence, such as updating the PFMEA, control plan, or work instructions, and checking similar parts, lines, or suppliers?",
        "pass_if": "Names the documents updated and where else the fix is applied.",
        "fail_if": "Fixes this one case only.",
        "severity": "major",
    },
]


def checklist_text():
    """The checks as numbered text, ready to put into a prompt."""
    lines = []
    for i, c in enumerate(CHECKS, 1):
        lines.append(f"{i}. [{c['id']}] {c['question']}")
        lines.append(f"   Passes if: {c['pass_if']}")
        lines.append(f"   Fails if: {c['fail_if']}")
    return "\n".join(lines)


if __name__ == "__main__":
    for c in CHECKS:
        print(f"{c['id']:28} {c['severity']:9} {c['name']}")
    print()
    print(len(CHECKS), "checks,", sum(c["severity"] == "critical" for c in CHECKS), "critical")