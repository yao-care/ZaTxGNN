---
layout: default
title: Fexofenadine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 238
evidence_level: L5
indication_count: 1
drugbank_id: DB00950
monitor_inn: "Fexofenadine"
predicted_indications: ["rosacea conjunctivitis"]
last_modified_at: 2026-12-22
description: "Fexofenadine Hydrochloride: predicted new indication Rosacea conjunctivitis (evidence level L5). In South Africa: 40 SAHPRA registrations (36 valid)"
---

# Fexofenadine Hydrochloride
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

## Fexofenadine Hydrochloride: Rosacea conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Fexofenadine Hydrochloride is a second-generation, non-sedating H1 antihistamine widely used for allergic rhinitis and chronic idiopathic urticaria. No TxGNN repurposing predictions have been generated for this drug in the current Evidence Pack, and critical data fields — including mechanism of action, SAHPRA registration status, and safety information — are absent. A **Hold** decision is recommended until the Evidence Pack is completed.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 — no prediction or supporting studies available |
| South Africa Market Status | Marketed (valid licences: 36 of 40) |
| Number of SAHPRA Registrations | 40 (valid: 36) |
| Recommended Decision | **Hold** |

---

## Why is This Prediction Reasonable?

No TxGNN repurposing prediction has been generated for Fexofenadine Hydrochloride in this Evidence Pack. Without a target indication, a mechanistic plausibility analysis cannot be completed.

ChEMBL (EMBL-EBI) records the mechanism of action of fexofenadine hydrochloride as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618), CC BY-SA 3.0; accessed 2026-12-21.) Based on established pharmacological knowledge, Fexofenadine Hydrochloride is a selective peripheral histamine H1 receptor antagonist — the active carboxylate metabolite of terfenadine — and is clinically proven for seasonal allergic rhinitis and chronic idiopathic urticaria. However, because the DrugBank ID has not been mapped (currently null) and no MOA entry is present in the Evidence Pack, formal mechanistic analysis must await data completion.

Once TxGNN predictions are generated and DrugBank data is retrieved, this section will assess whether the drug's antihistaminergic and potentially anti-inflammatory properties support any predicted new indication.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 32/5.7.1/0446 | Telfast | tablet | Valid |
| 32/5.7.1/0447 | Telfast | tablet | Valid |
| 41/5.7.1/0133 | Fexaway | tablet | Valid |
| 41/5.7.1/0134 | Fexaway | tablet | Valid |
| 41/5.7.1/0319 | Fastway | tablet | Valid |

Showing 5 of 40 registrations (valid registrations first).

<!-- licenses:end -->

> **Note:** Fexofenadine-containing products (e.g., branded antihistamines) may exist in the South African market under names not yet captured in this Evidence Pack. SAHPRA registration data should be verified directly via the SAHPRA online register before drawing conclusions about market availability.

<!-- review:begin za-lic-20261105-fexofenadine_hydrochloride-1 -->

> **Review correction (2026-11-05)**: Originally stated: "No SAHPRA registrations are recorded for Fexofenadine Hydrochloride in the current Evidence Pack, and market status is listed as not registered." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fexofenadine_hydrochloride-1 -->

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA via the MedWatch/ADR reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack for Fexofenadine Hydrochloride is critically incomplete — no TxGNN predictions have been generated, the DrugBank ID is unmapped, and safety, regulatory, and mechanistic data are all absent. A meaningful repurposing evaluation cannot be conducted in this state.

**To proceed, the following is needed:**

- **Generate TxGNN predictions:** Run the repurposing pipeline for Fexofenadine Hydrochloride; currently `predicted_indications` is empty
- **Map DrugBank ID:** `drugbank_id` is null — query the DrugBank API using the INN "fexofenadine hydrochloride" to retrieve the canonical ID, MOA, categories, and toxicity data *(Data Gap DG002)*
- **Retrieve safety data:** Download and parse the relevant Professional Information (PI) / package insert for key warnings, contraindications, and drug interactions *(Data Gap DG001)*
- **Verify SAHPRA registration status:** Cross-reference the SAHPRA online register to confirm whether any fexofenadine-containing products hold current registration; update `market_status` and `total_licenses` accordingly
- **Confirm original indication text:** Populate `original_indications` from SAHPRA-approved labelling or DrugBank indication field
- **Re-run Evidence Pack generation** after resolving the above gaps before advancing to clinical evaluation

---

*⚠️ This report is for research purposes only and does not constitute medical advice. Any drug repurposing candidate requires clinical validation before therapeutic application.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "No SAHPRA registrations are recorded for Fexofenadine Hydrochloride in the current Evidence Pack, and market status is listed as not registe" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-21 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

