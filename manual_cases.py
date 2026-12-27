"""Hand-written fake supplier responses. Labels are my own judgment."""

CASES = [
    {
        "name": "manual_01_training_only",
        "expected_fail": ["root_cause_is_cause", "corrective_action_systemic"],
        "text": (
            "Re: SCAR-2026-014, housing HSG-1001, porosity on lot 7782 (60 pcs).\n"
            "We sorted what we had on the shelf (about 300 pcs) and found 12 more bad ones. "
            "The cause was lack of training on the new casting parameters, the operator on second shift "
            "wasn't aware. All operators were retrained 12/18 (sign-in sheet attached). Owner: J. Smith. "
            "We will keep an eye on it for the next few months."
        ),
    },
    # Add 5 more below. Ideas:
    # 2. Containment covers the supplier's stock only, not in-transit or the customer's stock.
    # 3. Corrective action is "add 100% inspection" and nothing else.
    # 4. Verification says "monitor for 3 months" with no success criterion.
    # 5. Root cause is real and has evidence, but there is no word on why it escaped.
    # 6. A long, informal, out-of-order response that is actually good (expected_fail = []).
]