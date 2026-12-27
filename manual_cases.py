"""Hand-written fake supplier responses. Labels are drafts for me to confirm."""

CASES = [
    {
        "name": "manual_01_training_only",
        "expected_fail": [
            "containment", "certified_material", "root_cause_is_cause",
            "root_cause_evidence", "escape_point", "corrective_action_systemic",
            "verification", "prevention",
        ],
        "text": (
            "Re: SCAR-2026-014, housing HSG-1001, porosity on lot 7782 (60 pcs).\n"
            "We sorted what we had on the shelf (about 300 pcs) and found 12 more bad ones. "
            "The cause was lack of training on the new casting parameters, the operator on second shift "
            "wasn't aware. All operators were retrained 12/18 (sign-in sheet attached). Owner: J. Smith. "
            "We will keep an eye on it for the next few months."
        ),
    },
    {
        "name": "manual_02_partial_containment",
        "expected_fail": ["containment", "certified_material"],
        "text": (
            "SCAR-2026-021, M8 hex bolts, lot 5530, 4 customer complaints of thread stripping.\n"
            "We checked everything in our warehouse (about 2,500 pcs) with a thread gauge and pulled 61. "
            "Cause: the thread-rolling die was worn past its limit. The work instruction says to change the die "
            "at 500k pieces, but the counter was not reset after the last repair (counter log attached). "
            "Why it escaped: our in-process check is a visual check once per shift and does not gauge thread form.\n"
            "Maintenance replaced the die on 12/22 and added a die-life counter lock to the machine PLC, due 1/08. "
            "Quality switched the in-process check to a thread go/no-go gauge every 2 hours, due 1/05. "
            "The same lock is going onto the other 3 rolling machines by 1/20, and the PFMEA and control plan are "
            "updated (attached).\n"
            "We will check the next 10 lots; success is zero thread returns and go/no-go rejects under 0.1%."
        ),
    },
    {
        "name": "manual_03_inspection_only",
        # borderline: verification (has a date and a goal, but no clear numeric criterion)
        "expected_fail": ["corrective_action_systemic", "prevention"],
        "text": (
            "Response to SCAR-2026-033: brackets BRK-310, burrs on the mounting holes, lot 9014, 140 pcs affected.\n"
            "Containment: we sorted all stock at our plant (1,100 pcs) and our warehouse, the 2 pallets in transit, "
            "and asked your receiving to hold lot 9014 (your 300 pcs). Good parts carry a blue sticker from 12/22.\n"
            "Root cause: the punch was dull and burr height exceeded 0.3 mm (photos and burr measurements attached). "
            "Escape: our first-piece check is done only at the start of the shift.\n"
            "Corrective action: 100% visual inspection of the mounting holes after punching, Quality, starting 12/21 "
            "and continuing until further notice.\n"
            "Verification: we will review the reject data at the end of January. Success is no customer complaints."
        ),
    },
    {
        "name": "manual_04_vague_verification",
        "expected_fail": ["verification"],
        "text": (
            "SCAR-2026-047 / gaskets GSK-88, leak at customer test, 6 pcs returned, lot 2210.\n"
            "We contained 100% of stock at our site (3,000), the truck (800), and the customer's receiving stock "
            "(400), and pulled 22. Good lots have 'REV C' on the box from 12/23.\n"
            "Root cause: the cure oven temperature controller drifted low by 8 C after the 11/10 maintenance "
            "(calibration record and oven log chart attached), so the rubber was under-cured. Escape: our leak test "
            "runs on 1 piece per lot, which was not enough to see the shift.\n"
            "Actions: recalibrate and add a high/low temperature alarm that stops the oven, Maintenance, 1/05. "
            "Change leak test to 5 pieces per lot, Quality, 12/30. Add the oven alarm to the PM schedule, "
            "Maintenance, 1/12.\n"
            "We will monitor the process for 3 months. PFMEA and control plan updated; the same alarm is being "
            "added to ovens 2 and 3."
        ),
    },
    {
        "name": "manual_05_missing_escape",
        "expected_fail": ["escape_point"],
        "text": (
            "SCAR-2026-052, valve bodies VB-12, porosity found at machining, lot 3341, 70 pcs.\n"
            "We sorted our inventory (900), parts at the foundry, parts in transit (200), and your plant stock (350) "
            "with an X-ray sample plan; 41 rejects. Good parts are identified by lot code plus a green dot from 12/21.\n"
            "Root cause: degassing time was cut from 8 to 5 minutes on 11/18 to speed up cycle time. Porosity measured "
            "4.2% against a 1.5% limit (density test results and 5-Why attached).\n"
            "Corrective action: the degassing time is now locked in the recipe and cannot be changed without engineering "
            "approval, Process Eng, 12/28. Degasser flow is monitored with an alarm, Maintenance, 1/10.\n"
            "Verification: density test on every melt for 60 days; success means no result above 1.5%. "
            "Control plan and PFMEA updated, and the lock is applied to all 4 casting lines."
        ),
    },
    {
        "name": "manual_06_good_but_messy",
        "expected_fail": [],
        "text": (
            "Hi team - here's where we landed on SCAR-2026-060 (shaft seals SS-45, leaking at the customer's "
            "end-of-line test, 5 returns, lots 8801 and 8802).\n"
            "Quick note on timing: we did the sort over the weekend. All our stock (1,500) and the stuff on the dock "
            "(600) got a pressure-decay test and 47 failed. Your receiving has 800 on hand and they are re-testing "
            "with our fixture, which we shipped to them Monday. Any new boxes have a yellow tag and 'RT' written "
            "on the label, first shipment 12/23.\n"
            "We think the lip got damaged by the new press-fit tool. It has a sharp edge (photos 1-4), and the lip "
            "cross sections under the microscope showed a nick at the same place on all 5 samples. We did a 5-Why "
            "too, it's the last page.\n"
            "Why didn't we catch it? Honestly our leak test was only done on the first and last piece of each shift, "
            "and the tool was changed mid-shift.\n"
            "What we're doing: Dave in tooling polished and re-inspected the tool and added a chamfer to the drawing "
            "(done 12/21, drawing rev B attached). Maria in quality is changing the leak test to every 50th piece and "
            "after every tool change (due 12/30), and Raj in process engineering will add a tool-change checklist (1/08).\n"
            "To prove it works we will track returns and the in-process leak test for the next 15 lots or 60 days, "
            "whichever is longer. Success means zero returns and no in-process leaks over 0.2%.\n"
            "PFMEA is updated, and the same tool inspection is now being done on the other 2 presses by 1/15."
        ),
    },
]