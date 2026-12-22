---
layout: default
title: Diphenylpyraline
parent: Model Prediction Only (L5)
nav_order: 186
drugbank_id: DB01146
evidence_level: L5
indication_count: 1
monitor_inn: "Diphenylpyraline"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Diphenylpyraline: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Allergic rhinitis"
---

# Diphenylpyraline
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

## Diphenylpyraline: From Allergic Rhinitis to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Diphenylpyraline is a first-generation antihistamine. The relations recorded in the knowledge graph place it in allergic rhinitis, vasomotor rhinitis, common cold and related allergic conditions. The TxGNN model predicts it may be effective for **nasal cavity disease**, but **no clinical trials and no publications** in the data compiled for this report directly support this prediction. It is best read as a broad re-labelling of uses already recorded for the drug.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis (a relation recorded in the knowledge graph; the SAHPRA licence records contain no indication text) |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9915 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 4 of 8) |
| Number of SAHPRA Registrations | 8 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of diphenylpyraline as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1564 (diphenylpyraline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1564), CC BY-SA 3.0; accessed 2026-12-01.) Based on general pharmacology, diphenylpyraline is a first-generation H1 antihistamine. Blocking H1 receptors would be expected to reduce histamine-mediated nasal congestion, runny nose and mucosal swelling. First-generation agents also have anticholinergic drying effects. These points come from general knowledge and could not be verified against the supplied data.

The drug is already used for allergic rhinitis, vasomotor rhinitis, pharyngitis and the common cold. These are all conditions of the nose and upper airway. "Nasal cavity disease" is a broad umbrella term that covers them. The high score (0.9915) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It probably does not point to a genuinely new repurposing opportunity. The novelty and specificity of this prediction are low.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

The licence records contain no approved-indication text. Essential Medicines List (EML) status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-diphenylpyraline-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are single-ingredient products and are currently valid. The licence records contain no approved-indication text." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-diphenylpyraline-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/10.1/0529 | Dynalex | syrup | Valid |
| G0703 | Solphyllex | syrup | Valid |
| N/10.1/98 | Theophen Compound Elixir | syrup | Valid |
| W/10.1/0194 | Actophlem | syrup | Valid |
| 29/10.1/0431 | Equabron Co Elixer | elixir | Cancelled |

Showing 5 of 8 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

The knowledge graph records contraindication relations (these are not label text) with the following conditions:

- **Cardiovascular and endocrine:** hypertensive disorder, hypertension, hyperthyroidism, Graves disease, thyrotoxicosis
- **Gastrointestinal:** peptic ulcer disease
- **Genitourinary:** benign prostatic hyperplasia, bladder neck obstruction
- **Eye:** ocular hypertension, angle-closure glaucoma, closed-angle glaucoma

These are consistent with the anticholinergic profile of first-generation antihistamines, but they must be confirmed against the product label.

No drug interaction records were found in the data compiled for this report.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings, contraindications and interactions. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but no clinical trial or publication directly studies nasal cavity disease, so the evidence level is L5 (model prediction only). The prediction also largely overlaps with uses already recorded for the drug, so it adds little new information.

**To proceed, the following is needed:**
- The SAHPRA package insert (PI), to confirm approved indications, warnings and contraindications
- Mechanism of action data for diphenylpyraline
- A more specific target condition (for example a defined nasal disease) in place of the broad "nasal cavity disease" category
- A literature and trial search for specific nasal conditions
- A safety review of the anticholinergic-related contraindications in the intended population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are single-ingredient products and are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1564 (diphenylpyraline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1564) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

