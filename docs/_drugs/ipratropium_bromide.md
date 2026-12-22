---
layout: default
title: Ipratropium Bromide
parent: Model Prediction Only (L5)
nav_order: 282
evidence_level: L5
indication_count: 9
drugbank_id: DB00332
monitor_inn: "Ipratropium"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
last_modified_at: 2026-12-22
description: "Ipratropium Bromide: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 31 SAHPRA registrations (17 valid)"
---

# Ipratropium Bromide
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

## Ipratropium Bromide: Nasal cavity disease
{: .text-alpha }

---

## One-Sentence Summary

Ipratropium bromide is a well-established anticholinergic bronchodilator, widely used for the management of COPD and bronchospasm. However, this Evidence Pack contains **no TxGNN-generated repurposing predictions**, and critical data — including mechanism of action, safety warnings, and South African market registration records — are absent. A complete repurposing evaluation cannot be performed until these data gaps are resolved.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | N/A — No prediction available |
| South Africa Market Status | Marketed (valid licences: 17 of 31; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 31 (valid: 17, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

> ⚠️ **Data Quality Flag:** Ipratropium bromide (e.g., Atrovent®) is a globally available bronchodilator. Manual verification against the SAHPRA online register is strongly recommended before drawing any regulatory conclusions.

<!-- review:begin za-lic-20261105-ipratropium_bromide-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Zero SAHPRA registrations is unexpected and likely reflects a **data query mismatch** (e.g., spelling variant or salt-form mismatch) rather than true market absence. Manual verification against the SAHPRA online register is strongly recommended before drawing any regulatory conclusions." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ipratropium_bromide-1 -->

---

## Why is This Prediction Reasonable?

No TxGNN repurposing prediction has been generated for this drug in the current Evidence Pack. Therefore, no mechanism-based rationale for a new indication can be provided at this time.

**General pharmacological context (from public knowledge):** Ipratropium bromide is a competitive antagonist at muscarinic acetylcholine receptors (M1, M2, M3). By blocking parasympathetic bronchoconstriction and secretomotor tone, it produces bronchodilation and reduces mucus secretion. This cholinergic blockade mechanism may have relevance beyond the respiratory tract — including secretion control, gastrointestinal motility, and vagal tone modulation — but **no TxGNN-derived predicted indication is available to anchor a repurposing rationale in this report**.

Once TxGNN predictions are generated and validated, this section will be populated with mechanistic linkage analysis connecting the original indication to the predicted new target.

> **Note on DrugBank query:** The query log records a *successful* DrugBank lookup (`result_status: success`, `result_count: 1`), yet `drugbank_id` remains `null` in the drug record. This is a **data pipeline inconsistency** that should be investigated and resolved before re-running the prediction workflow.

---

## Clinical Trial Evidence

No TxGNN-predicted indication is available in this Evidence Pack. Clinical trial evidence cannot be mapped to a repurposing target at this stage.

---

## Literature Evidence

No TxGNN-predicted indication is available in this Evidence Pack. Literature evidence cannot be mapped to a repurposing target at this stage.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 37/10.2.1/0273 | Atrovent HFA 200dose | inhaler | Valid |
| 41/10.2.1/0699 | Tropivent 1ml | vial | Valid (status not confirmed by SAHPRA) |
| 30/10.2.1/0476 | Combivent udv | vial | Valid |
| 33/10.2.1/0270 | Adco-ipratropium  (ni101) | vial | Valid |
| 33/10.2.1/0271 | Adco-ipratropium  (ni201) | vial | Valid |

Showing 5 of 31 registrations (valid registrations first).

<!-- licenses:end -->

> ⚠️ **Verification Required:** Ipratropium bromide preparations (e.g., Atrovent® by Boehringer Ingelheim) are known to be registered and routinely dispensed in South Africa, including in public sector formularies. A **manual search of the SAHPRA online register** using the INN "ipratropium" is strongly recommended to retrieve confirmed registration numbers, approved dosage forms, and the current Professional Information (PI) document.

<!-- review:begin za-lic-20261105-ipratropium_bromide-2 -->

> **Review correction (2026-11-05)**: Originally stated: "No SAHPRA registration records were found for Ipratropium Bromide in the current data pull." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ipratropium_bromide-2 -->

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for complete safety information. Report adverse drug reactions to SAHPRA via the MedSafety reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
This Evidence Pack is incomplete — no TxGNN repurposing predictions were generated, SAHPRA registration data could not be verified, and all safety fields (warnings, contraindications, drug interactions) are absent. A meaningful repurposing evaluation cannot be completed under current conditions.

**To proceed, the following is needed:**

- [ ] **Re-run TxGNN pipeline** with "Ipratropium Bromide" to generate repurposing candidate predictions
- [ ] **Resolve DrugBank pipeline issue** — the query returned 1 result but `drugbank_id` was not stored; confirm the DrugBank ID and extract MOA, drug categories, and toxicity data
- [ ] **Manually verify SAHPRA registration status** — search the SAHPRA register for "ipratropium" to retrieve registration numbers and approved Professional Information
- [ ] **Extract safety data from PI** — populate key warnings, contraindications, and known drug interactions for the South African-approved formulation
- [ ] **Re-populate `original_indications`** from SAHPRA-approved labelling or DrugBank approved indication field
- [ ] **Resubmit Evidence Pack** for full evaluation once all Blocking (DG001) and High (DG002) data gaps are resolved

---

*This report is intended for research reference only and does not constitute medical advice. All repurposing candidates require clinical validation before any therapeutic application.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Zero SAHPRA registrations is unexpected and likely reflects a **data query mismatch** (e.g., spelling variant or salt-form mismatch) rather " | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "No SAHPRA registration records were found for Ipratropium Bromide in the current data pull" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

