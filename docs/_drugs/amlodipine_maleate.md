---
layout: default
title: Amlodipine Maleate
parent: Model Prediction Only (L5)
nav_order: 31
evidence_level: L5
indication_count: 9
drugbank_id: DB00381
monitor_inn: "Amlodipine"
predicted_indications: ["brain stem infarction", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "cerebral artery occlusion", "Braddock syndrome", "MRI defined brain infarct", "ABri amyloidosis", "intracerebral hemorrhage"]
last_modified_at: 2026-12-22
description: "Amlodipine Maleate: predicted new indication Brain stem infarction (evidence level L5). In South Africa: 318 SAHPRA registrations (287 valid)"
---

# Amlodipine Maleate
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

## Amlodipine Maleate: Brain stem infarction
{: .text-alpha }

---

## One-Sentence Summary

Amlodipine maleate is a specific salt form of the dihydropyridine calcium channel blocker amlodipine, used in the management of hypertension and angina pectoris in other markets. This report therefore functions as an initial data gap assessment rather than a full repurposing evaluation.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Brain stem infarction |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | Cannot be determined — no predictions available |
| South Africa Market Status | Marketed (valid licences: 287 of 318; 12 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 318 (valid: 287, of which 12 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

---

## Why a Full Prediction Rationale Cannot Be Provided

According to the Mechanism of Action section of the US FDA-approved prescribing information for amlodipine maleate: "Amlodipine is a dihydropyridine calcium antagonist (calcium ion antagonist or slow-channel blocker) that inhibits the transmembrane influx of calcium ions into vascular smooth muscle and cardiac muscle. Experimental data suggest that amlodipine binds to both dihydropyridine and nondihydropyridine binding sites." ([DailyMed: Amlodipine Besylate 2.5 Mg (amlodipine besylate) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1080fcea-a5da-499d-a855-690c13559071), label version 2026-07-17; accessed 2026-12-21.) Although amlodipine maleate is a recognised salt form of a widely used active moiety, the DrugBank ID was not linked in the submission — despite the query log confirming a **successful DrugBank search returning 1 result** (`query_date: 2026-03-26`, `result_count: 1`). This disconnect between a successful query and an empty `drugbank_id` field suggests a data extraction or mapping failure in the pipeline, rather than an absence of DrugBank coverage.

Until the DrugBank ID is resolved and original indication data is populated, the TxGNN model cannot be run, and no mechanistic reasoning can be formally assessed.

> **Note on salt form:** Amlodipine besylate is the salt form most commonly registered globally, including in South Africa. If this evaluation is intended to cover the active moiety (amlodipine) across all salt forms, SAHPRA registration data for the besylate formulation should be retrieved separately and may substantially change the market status assessment.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 36/7.1/0480 | Norcard | tablet | Valid |
| 36/7.1/0481 | Norcard | tablet | Valid |
| 37/7.1/0376 | Amlodipine 5 oethmaan | tablet | Valid |
| 37/7.1/0377 | Amlodipine 10 oethmaan | tablet | Valid |
| 37/7.1/0378 | Amlodipine 5 Biotech | tablet | Valid |

Showing 5 of 318 registrations (valid registrations first).

<!-- licenses:end -->

> Amlodipine besylate products are widely available in South Africa. If coverage of the active moiety is intended, a separate regulatory search using the maleate and besylate salt forms together is recommended.

<!-- review:begin za-lic-20261105-amlodipine_maleate-2 -->

> **Review correction (2026-11-05)**: Originally stated: "No SAHPRA registrations were found for **amlodipine maleate** specifically." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-amlodipine_maleate-2 -->

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA via the MedSafety reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No TxGNN predictions were generated, and three blocking data gaps — original indications, mechanism of action, and safety information — remain unresolved. A meaningful repurposing evaluation cannot proceed until these are addressed.

**To proceed, the following is needed:**

- **Resolve the DrugBank ID linkage** — the query returned 1 result but no ID was captured; re-extract and verify the DrugBank ID (likely `DB00381` for amlodipine)
- **Retrieve MOA data** from DrugBank API once the ID is confirmed
- **Populate original indication(s)** from SAHPRA PI or DrugBank approved indications
- **Clarify the evaluation scope** — determine whether the target is the maleate salt specifically, or the amlodipine active moiety (covering besylate and all other registered salts)
- **Re-run the TxGNN prediction pipeline** once DrugBank ID and indication data are available
- **Obtain SAHPRA PI** for amlodipine-containing products to address the blocking safety data gap (DG001)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "and the maleate salt formulation holds no SAHPRA registrations on record" | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "No SAHPRA registrations were found for **amlodipine maleate** specifically" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-21 | "Detailed mechanism of action data is also absent from this Evidence Pack" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Amlodipine Besylate 2.5 Mg (amlodipine besylate) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1080fcea-a5da-499d-a855-690c13559071) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

