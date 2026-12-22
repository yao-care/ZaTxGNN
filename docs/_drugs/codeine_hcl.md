---
layout: default
title: Codeine Hcl
parent: Model Prediction Only (L5)
nav_order: 141
evidence_level: L5
indication_count: 3
drugbank_id: DB00318
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Codeine Hcl: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 269 SAHPRA registrations (150 valid)"
---

# Codeine Hcl
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Codeine Hcl: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Codeine HCL is a well-known opioid analgesic and antitussive agent used for pain management and cough suppression. The TxGNN model returned **no predicted indications** for this candidate, most likely because the DrugBank ID could not be resolved, preventing the drug from being matched to the knowledge graph. The current Evidence Pack contains **multiple critical data gaps** that block a complete repurposing evaluation.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | N/A |
| South Africa Market Status | Marketed (valid licences: 150 of 269; 5 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 269 (valid: 150, of which 5 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| B1192 | Codeine | tablet | Valid |
| 27/10.1/0536 | Trifen expect paediatric | syrup | Valid |
| 27/10.1/0537 | Trifen expect adult | syrup | Valid |
| 27/2.8/0137 | Astrapain forte | tablet | Valid |
| 27/2.8/0139 | Astrapain | syrup | Valid |

Showing 5 of 269 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN knowledge graph pipeline could not generate any repurposing predictions for Codeine HCL because the DrugBank ID was not resolved, meaning the drug could not be linked to the knowledge graph. Without predictions, a repurposing evaluation cannot proceed.

**To proceed, the following is needed:**

- **Resolve DrugBank ID** — Search DrugBank for "codeine" (likely DB00318) and confirm the correct entry for Codeine HCL; update the candidate record with the verified `drugbank_id`.
- **Retrieve MOA data** — Query the DrugBank API for mechanism of action (opioid receptor agonism) to populate the `original_moa` field and enable mechanistic reasoning.
- **Obtain SAHPRA PI / safety data** — Confirm whether Codeine HCL is registered in South Africa under a combination product (e.g., with paracetamol or ibuprofen); download the approved Professional Information (PI) to extract warnings and contraindications.
- **Verify market status** — Codeine-containing products are commonly registered as combination medicines in many markets; a targeted SAHPRA database search under combination product names is recommended before concluding the drug is entirely absent from the South African market.

> **Note:** This report cannot be used for clinical or formulary decision-making. All drug repurposing candidates require clinical validation before application. This output is for research reference only and does not constitute medical advice.
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

