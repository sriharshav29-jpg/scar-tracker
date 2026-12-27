import json
from collections import defaultdict

from rubric import CHECKS

severity = {c["id"]: c["severity"] for c in CHECKS}
data = json.load(open("evaluation/results.json"))


def verdict_from(failed):
    if any(severity[i] == "critical" for i in failed):
        return "reject"
    return "needs work" if failed else "acceptable"


def summarize(label, names):
    tp = fn = fp = tn = unknown = exact = verdict_ok = 0
    per_check = defaultdict(lambda: [0, 0, 0, 0])  # tp, fn, fp, tn
    misses, false_flags = [], []
    for name in names:
        d = data[name]
        expected = set(d["expected_fail"])
        reasons = {r["id"]: r["reason"] for r in d["results"]}
        actual = {r["id"] for r in d["results"] if r["pass"] is False}
        unknown += sum(r["pass"] is None for r in d["results"])
        for c in CHECKS:
            cid = c["id"]
            exp, got = cid in expected, cid in actual
            if exp and got:
                tp += 1; per_check[cid][0] += 1
            elif exp and not got:
                fn += 1; per_check[cid][1] += 1; misses.append((name, cid, reasons[cid]))
            elif got:
                fp += 1; per_check[cid][2] += 1; false_flags.append((name, cid, reasons[cid]))
            else:
                tn += 1; per_check[cid][3] += 1
        exact += expected == actual
        verdict_ok += verdict_from(expected) == verdict_from(actual)

    n = len(names)
    print(f"\n=== {label}: {n} cases ===")
    print(f"Cases with every check correct: {exact}/{n}")
    print(f"Verdict correct (reject / needs work / acceptable): {verdict_ok}/{n}")
    if tp + fn:
        print(f"Flaws caught: {tp}/{tp + fn} ({100 * tp / (tp + fn):.0f}%)")
    if fp + tn:
        print(f"Good checks wrongly flagged: {fp}/{fp + tn} ({100 * fp / (fp + tn):.0f}%)")
    if unknown:
        print(f"Checks with no result returned: {unknown}")
    return per_check, misses, false_flags


auto = [n for n in data if not n.startswith("manual")]
manual = [n for n in data if n.startswith("manual")]

pc, misses, flags = summarize("Generated cases", auto)
if manual:
    pc2, misses2, flags2 = summarize("My manual cases", manual)
    misses += misses2
    flags += flags2
    for cid, v in pc2.items():
        for i in range(4):
            pc[cid][i] += v[i]

print("\n=== By check (all cases): flaws caught | wrongly flagged ===")
for c in CHECKS:
    tp, fn, fp, tn = pc[c["id"]]
    print(f"{c['id']:28} caught {tp}/{tp + fn}   wrongly flagged {fp}/{fp + tn}")

print("\n=== Missed flaws ===")
for name, cid, reason in misses:
    print(f"- {name} | {cid} | reviewer said: {reason}")
print("\n=== Wrongly flagged ===")
for name, cid, reason in flags:
    print(f"- {name} | {cid} | reviewer said: {reason}")