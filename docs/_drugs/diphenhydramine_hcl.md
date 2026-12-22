---
layout: default
title: Diphenhydramine Hcl
parent: Model Prediction Only (L5)
nav_order: 185
evidence_level: L5
indication_count: 1
drugbank_id: DB01075
monitor_inn: "Diphenhydramine"
predicted_indications: ["rosacea conjunctivitis"]
last_modified_at: 2026-12-22
description: "Diphenhydramine Hcl: predicted new indication Rosacea conjunctivitis (evidence level L5). In South Africa: 106 SAHPRA registrations (67 valid)"
---

# Diphenhydramine Hcl
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

<!-- review:begin za-lic-20261105-diphenhydramine_hcl-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Looking at this Evidence Pack, I can see it has significant issues: no TxGNN predictions, a null DrugBank ID, zero SAHPRA registrations (likely a data retrieval error for a known drug), and two blocking/high-severity data gaps. I'll generate an honest, complete report that reflects this situation." Removed: leftover text from the model's notes about its input data, not part of the report. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-diphenhydramine_hcl-1 -->

I'll generate an honest, complete report that reflects this situation.

---

## Diphenhydramine Hcl: Rosacea conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Diphenhydramine HCl is a well-established first-generation H1 antihistamine used globally for allergic conditions, motion sickness, and short-term insomnia.
The current Evidence Pack contains **no TxGNN repurposing predictions** and carries **critical data gaps** in DrugBank linkage, regulatory data, and mechanism-of-action information.
A full repurposing evaluation cannot be completed until these gaps are resolved; this report documents the current state and required remediation steps.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 — insufficient data for classification |
| South Africa Market Status | Marketed (valid licences: 67 of 106; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 106 (valid: 67, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

---

## Why Evaluation Cannot Proceed

The Evidence Pack has two data gaps that block the standard repurposing evaluation pathway:

**DG001 — Blocking: SAHPRA Professional Information (PI) not retrieved.**
Without the approved PI document, warnings, contraindications, and confirmed approved indications cannot be assessed. This is a hard prerequisite for all safety and regulatory analysis steps.

**DG002 — High: Mechanism of action (MOA) not available.**
The MOA is the foundation of any repurposing rationale. Without formally confirmed pharmacodynamic data, mechanistic links to new candidate indications cannot be established.

Beyond the data gaps, the TxGNN model returned **zero repurposing candidates**. Three likely causes:

1. **Null DrugBank ID** — The Evidence Pack records `drugbank_id: null`. TxGNN graph traversal requires a confirmed DrugBank node.
2. **INN normalisation mismatch** — The query term `"DIPHENHYDRAMINE HCL"` (salt form, all-caps) may not resolve to the expected DrugBank entry.

---

## Known Background (General Pharmacology)

Although the Evidence Pack is incomplete, diphenhydramine HCl has a well-documented international profile that can guide remediation:

- **Drug class**: First-generation (sedating) H1 antihistamine; also possesses anticholinergic, mild antiemetic, and local anaesthetic properties
- **Primary uses**: Allergic rhinitis, urticaria, angioedema, motion sickness, short-term insomnia, nausea
- **Mechanism**: Competitive antagonist at peripheral and central H1 histamine receptors; readily crosses the blood–brain barrier, producing sedation as a prominent side effect
- **South Africa market reality**: Diphenhydramine-containing products (e.g., Benadryl formulations) are commercially available in South Africa and have historically been registered with SAHPRA.

This background suggests that once DrugBank linkage is corrected and the TxGNN pipeline is re-run, repurposing candidates are likely to emerge — particularly in areas such as sleep disorders, vertigo, or pruritic conditions where the drug's known pharmacology may intersect with underserved disease nodes in the knowledge graph.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| G1077 | Diphenhydramine Expect. | liquid | Valid (status not confirmed by SAHPRA) |
| N/2.2/37 | Sleep-eze pm | tablet | Valid |
| 27/10.1/0013 | Amcough | solution | Valid |
| 28/10.1/0248 | Expectalin | syrup | Valid |
| 28/10.1/0249 | Expectalin with cod | syrup | Valid |

Showing 5 of 106 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA at [www.sahpra.org.za](https://www.sahpra.org.za).

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No TxGNN repurposing predictions were generated due to a broken DrugBank linkage, and two critical data gaps (approved PI and MOA) block the standard evaluation pathway. Proceeding to indication assessment without resolving these issues would produce an unreliable report.

**To proceed, the following is needed:**

1. **Resolve DrugBank ID linkage** — Query the DrugBank API using the normalised INN `"Diphenhydramine"` (not the salt form) to obtain the correct `drugbank_id`.
2. **Re-run the TxGNN prediction pipeline** — Once the DrugBank ID is confirmed, re-run both the KG (`run_kg_prediction.py`) and DL (`txgnn_model.py`) modules to generate repurposing candidates.
3. **Retrieve SAHPRA Professional Information** — Download and parse the SAHPRA-approved PI to populate approved indications, warnings, and contraindications (resolves DG001 — Blocking).
4. **Retrieve MOA from DrugBank** — Extract pharmacodynamics, mechanism of action, and toxicity data once DrugBank linkage is established (resolves DG002 — High).
5. **Audit SAHPRA registration data** — Manually verify South African market status and retrieve active registration numbers; the current 0-count is inconsistent with known commercial availability.
6. **Resubmit Evidence Pack** — Once items 1–5 are complete, regenerate the Evidence Pack (target version ≥ v5) and submit for full repurposing evaluation.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Looking at this Evidence Pack, I can see it has significant issues: no TxGNN predictions, a null DrugBank ID, zero SAHPRA registrations (lik" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

