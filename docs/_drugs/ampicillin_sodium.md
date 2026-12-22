---
layout: default
title: Ampicillin Sodium
parent: Model Prediction Only (L5)
nav_order: 36
evidence_level: L5
indication_count: 9
drugbank_id: DB00415
monitor_inn: "Ampicillin"
predicted_indications: ["laryngitis", "Ureaplasma urethritis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
last_modified_at: 2026-12-22
description: "Ampicillin Sodium: predicted new indication Laryngitis (evidence level L5). In South Africa: 64 SAHPRA registrations (24 valid)"
---

# Ampicillin Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Ampicillin Sodium: Laryngitis
{: .text-alpha }

---

## One-Sentence Summary

Ampicillin Sodium is a well-established broad-spectrum beta-lactam antibiotic, used globally to treat bacterial infections including pneumonia, meningitis, and urinary tract infections. Until missing drug profile data are resolved and predictions are generated, no repurposing pathway can be evaluated.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Laryngitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | N/A — no predictions generated |
| South Africa Market Status | Marketed (valid licences: 24 of 64; 4 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 64 (valid: 24, of which 4 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why No Prediction Was Generated

Ampicillin Sodium is an aminopenicillin antibiotic whose mechanism centres on binding to penicillin-binding proteins (PBPs) in bacterial cell walls, inhibiting peptidoglycan cross-linking and ultimately causing cell lysis. This mechanism is highly specific to bacterial targets and does not directly map onto the host-disease pathways — oncological, immunological, or metabolic — that TxGNN most commonly identifies as repurposing opportunities.

The absence of predictions is likely compounded by missing input data. No DrugBank ID, no enumerated original indications, and no structured mechanism of action entry were available for this analysis run.

There is a growing body of literature exploring indirect repurposing angles for beta-lactam antibiotics — for example, ceftriaxone's glutamate-transporter upregulation in ALS research — but these findings relate to specific structural features of individual agents rather than to the penicillin core shared by Ampicillin. No analogous repurposing signal has been established for Ampicillin Sodium specifically, and the current evidence pack provides no basis to investigate such a direction.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 30/20.1.2/0247 | Ampicillin 250 injection unimed vial | injection | Valid |
| 30/20.1.2/0248 | Ampicillin 500 injection unimed vial | injection | Valid |
| 41/20.1.2/0122 | Auro ampicillin powder for injection via | injection | Valid |
| H/20.1.2/26 | Ampicillin-fresenius vial | injection | Valid |
| V/20.1.2/115 | Ampipen | capsule | Valid (status not confirmed by SAHPRA) |

Showing 5 of 64 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA via the MedSafety reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There is no actionable repurposing signal to assess at this stage.

**To proceed, the following is needed:**

- **Resolve DrugBank linkage**: Query the DrugBank API to confirm or assign a DrugBank ID for Ampicillin Sodium and retrieve the structured MOA entry.
- **Populate original indications**: Retrieve the SAHPRA-approved Professional Information (PI) PDF for any registered Ampicillin Sodium product (including products registered under a combination or generic programme) and parse the approved indication text.
- **Clarify registration status**: Confirm whether Ampicillin Sodium (as a standalone product or as part of Ampicillin + Sulbactam combinations) has any active, suspended, or historically cancelled SAHPRA registration.
- **Re-run TxGNN pipeline**: Once the drug profile is complete, resubmit to the prediction pipeline to obtain scored repurposing candidates.
- **Complete safety review**: Retrieve key warnings, contraindications, and relevant drug–drug interaction data before any S1 safety screen can be performed.

> ⚠️ **Disclaimer**: This report is for research reference only and does not constitute medical advice. Any drug repurposing candidate must be validated through appropriate clinical investigation before clinical application.
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

