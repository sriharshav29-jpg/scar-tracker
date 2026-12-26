"""Fake supplier responses for testing. Not real data."""

SAMPLES = {
    "weak": {
        "expected_fail": [
            "containment", "certified_material", "root_cause_is_cause",
            "root_cause_evidence", "escape_point", "corrective_action_systemic",
            "action_plan", "verification", "prevention",
        ],
        "text": (
            "Thank you for SCAR-2026-001 about noise on 6205 bearings from lot L4411 "
            "(3 customer returns).\n\n"
            "Root cause: Operator error during assembly.\n"
            "Corrective action: We have reminded all operators to be careful during assembly "
            "and will retrain the operator involved.\n"
            "Please close this SCAR."
        ),
    },
    "strong": {
        "expected_fail": [],
        "text": (
            "Response to SCAR-2026-001 - 6205 bearings, lot L4411, 3 returns for noise after run-in.\n\n"
            "Containment (completed 12/20): We sorted 100% of our stock (1,200 pcs), WIP (800 pcs), "
            "and parts in transit using an NVH test against limit samples. 38 pcs were rejected. "
            "The customer is sorting their stock with the same limit samples. "
            "Certified parts carry a green dot on the carton and the date code suffix 'C', "
            "starting with shipment on 12/21.\n\n"
            "Root cause: Teardown of 3 returned units showed debris in the grease. Greasing station "
            "filter was bypassed after a maintenance change on 11/04, allowing particles above 50 microns "
            "(particle count data and photos attached). 5-Why completed and attached. "
            "Escape: final NVH test limit was set at 0.8 g, too wide to detect this noise; "
            "the limit was never validated against a known-bad sample.\n\n"
            "Corrective actions: (1) Install a fixed in-line filter with a flow interlock so the station "
            "cannot run without it - Maintenance, due 1/10. (2) Tighten the NVH limit to 0.5 g and validate "
            "it with limit samples - Quality, due 1/05. (3) Add the filter check to the daily "
            "start-up checklist - Production, due 12/28.\n\n"
            "Verification: Track NVH reject rate and returns on the next 20 lots and 90 days. "
            "Success = zero returns for noise and no particle count above 25 microns in weekly samples.\n\n"
            "Prevention: PFMEA and control plan updated (attached). The same filter interlock is being "
            "applied to the other two greasing stations, completed by 1/20."
        ),
    },
}