---
layout: default
title: Dorzolamide Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 200
evidence_level: L5
indication_count: 7
drugbank_id: DB00869
monitor_inn: "Dorzolamide"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "congestive heart failure", "acute pulmonary heart disease", "respiratory failure"]
last_modified_at: 2026-12-22
description: "Dorzolamide Hydrochloride: predicted new indication Hypotrichosis simplex of the scalp (evidence level L5). In South Africa: 34 SAHPRA registrations (29 valid)"
---

# Dorzolamide Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Dorzolamide Hydrochloride: Hypotrichosis simplex of the scalp
{: .text-alpha }

---

## One-Sentence Summary

Dorzolamide hydrochloride is a carbonic anhydrase inhibitor conventionally used as a topical ophthalmic agent to reduce elevated intraocular pressure in glaucoma and ocular hypertension. The current Evidence Pack contains **no TxGNN-predicted new indications** for this drug, and two critical data gaps — missing mechanism of action data and absent SAHPRA registration records — prevent a complete repurposing evaluation. No decision on repurposing can be made until the prediction pipeline is re-run with complete drug identity data.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 — no predictions generated; evaluation cannot proceed |
| South Africa Market Status | Marketed (valid licences: 29 of 34) |
| Number of SAHPRA Registrations | 34 (valid: 29) |
| Recommended Decision | **Hold** |

---

## Why No Prediction is Available

The TxGNN model requires a resolved DrugBank ID and at least one mapped original indication to generate repurposing candidates via the knowledge graph. For this drug record, **both fields are absent**:

- `drugbank_id` is null — the drug has not been linked to a DrugBank node, so no graph traversal can occur.
- `original_indications` is empty — the indication anchor required for similarity-based prediction is missing.

According to the Mechanism of Action section of the US FDA-approved prescribing information for dorzolamide hydrochloride: "Carbonic anhydrase (CA) is an enzyme found in many tissues of the body including the eye. It catalyzes the reversible reaction involving the hydration of carbon dioxide and the dehydration of carbonic acid. […] Dorzolamide hydrochloride ophthalmic solution contains dorzolamide hydrochloride, an inhibitor of human carbonic anhydrase II." ([DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea), label version 2026-11-14; accessed 2026-12-21.) Based on known pharmacological information, dorzolamide hydrochloride is a sulfonamide-derived **carbonic anhydrase inhibitor** targeting isoenzymes CA-II and CA-IV in the ciliary epithelium. By blocking bicarbonate secretion, it reduces aqueous humour production and lowers intraocular pressure. Its established efficacy in open-angle glaucoma and ocular hypertension is well documented, but until this information is formally captured in the pipeline's structured data, the model cannot reason about mechanistic overlap with candidate diseases.

Before a repurposing hypothesis can be assessed, the data gaps listed below must be resolved and the TxGNN pipeline re-run.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/15.4/0766 | Trusopt 5ml owi | drops | Valid |
| 32/15.4/0525 | Cosopt 5ml | drops | Valid |
| 45/15.4/1035 | Glaucopress 5ml | drops | Valid |
| 46/15.4/0684 | Glaumide-co 5ml | drops | Valid |
| 51/15.4/0066 | Glautidor | drops | Valid |

Showing 5 of 34 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
A repurposing evaluation cannot be meaningfully completed or acted upon under these conditions.

**To proceed, the following is needed:**

- **Resolve DrugBank ID** for dorzolamide hydrochloride (search term: "dorzolamide") to enable knowledge graph traversal — this is the highest-priority unblocking step
- **Record structured original indication(s)** (e.g., "open-angle glaucoma", "ocular hypertension") to provide a disease anchor for TxGNN
- **Re-run the TxGNN prediction pipeline** once the above two items are complete, to generate candidate indications and confidence scores
- **Obtain SAHPRA-approved PI or equivalent prescribing information** to populate safety warnings and contraindications *(Data Gap DG001 — Blocking severity)*
- **Retrieve mechanism of action data from DrugBank API** to support mechanistic rationale analysis *(Data Gap DG002 — High severity)*
- **Verify South Africa regulatory pathway**: if the drug is not currently registered with SAHPRA, determine whether a Section 21 authorisation or new registration application would be required before any clinical repurposing study

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "and there are zero SAHPRA registrations on file. A repurposing evaluation cannot be meaningfully completed or acted upon under these conditi" | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the Evidence Pack" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

