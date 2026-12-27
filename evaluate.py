import json
import os

import anthropic

import review

OUT = "evaluation/results.json"
os.makedirs("evaluation", exist_ok=True)

cases = json.load(open("testset/auto.json"))
try:
    from manual_cases import CASES as manual
    cases += manual
except ImportError:
    print("No manual_cases.py found; using the generated cases only.")

done = json.load(open(OUT)) if os.path.exists(OUT) else {}
client = anthropic.Anthropic()

for case in cases:
    if case["name"] in done:
        done[case["name"]]["expected_fail"] = case["expected_fail"]  # pick up label fixes
        json.dump(done, open(OUT, "w"), indent=2)
        print("Skipping (already done):", case["name"])
        continue
    try:
        results = review.review_response(case["text"], client=client)
    except Exception as e:
        print("ERROR on", case["name"], "-", e)
        continue
    done[case["name"]] = {"expected_fail": case["expected_fail"], "results": results}
    json.dump(done, open(OUT, "w"), indent=2)
    print("Done:", case["name"])

print("Finished.", len(done), "of", len(cases), "cases saved.")