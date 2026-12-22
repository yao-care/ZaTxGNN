---
layout: default
title: Cyclizine
parent: Model Prediction Only (L5)
nav_order: 155
drugbank_id: DB01176
evidence_level: L5
indication_count: 7
monitor_inn: "Cyclizine"
predicted_indications: ["allergic urticaria", "nasal cavity disease", "cold urticaria", "rosacea conjunctivitis", "headache disorder", "trigeminal autonomic cephalalgia", "recalcitrant atopic dermatitis"]
last_modified_at: 2026-11-24
description: "Cyclizine: predicted new indication allergic urticaria (evidence level L5). In South Africa: 31 SAHPRA registrations (18 valid)"
---

# Cyclizine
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

## Cyclizine: First-generation H1 antihistamine with anticholinergic activity → allergic urticaria
{: .text-alpha }

## One-Sentence Summary

Cyclizine is a first-generation H1 antihistamine with anticholinergic activity. The TxGNN model predicts it may be useful for **allergic urticaria**, with a score of **0.9998**. No clinical trials or publications in the data compiled for this report directly study cyclizine in this condition, so support rests on model prediction and class-level reasoning only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | allergic urticaria |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 18 of 31) |
| Number of SAHPRA Registrations | 31 (valid: 18) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of cyclizine as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1200497 (cyclizine lactate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200497), CC BY-SA 3.0; accessed 2026-12-01.) Based on its drug class, cyclizine is a first-generation H1 antihistamine with anticholinergic properties.

Allergic urticaria is a histamine-mediated condition, and blocking the H1 receptor is the standard therapeutic principle in this disease. This gives the prediction class-level plausibility. However, current guidance generally favours second-generation antihistamines because first-generation agents cause more sedation and anticholinergic burden. No cyclizine-specific evidence was supplied, so the support is a high model score plus class-level reasoning only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for allergic urticaria.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/5.7.2/0203 | Medazine nausea | tablet | Valid |
| 27/5.7.2/0386 | Adco-cyclizine | tablet | Valid |
| 28/5.7.2/0435 | Dischem emitex(was emitex) | tablet | Valid |
| 28/5.7/0499 | Covamet | tablet | Valid |
| B0769 | Cyclimorph 1ml | injection | Valid |

Showing 5 of 31 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-cyclizine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The product is a single-ingredient registration with a valid status. Essential Medicines List (EML) inclusion status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-cyclizine-1 -->

---

## Safety Considerations

- **Drug Interactions** (100 interactions recorded; examples below):
  - **Major**: potassium citrate, potassium chloride
  - **Moderate**: other anticholinergic agents (e.g. atropine, hyoscyamine, scopolamine, glycopyrronium, dicyclomine, trospium), opioids (morphine, opium, loperamide), cannabinoids (dronabinol, nabilone), and prokinetic or gut-motility agents (metoclopramide, prucalopride, eluxadoline)

For other safety information, please refer to the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no trials or publications directly study cyclizine in allergic urticaria. Evidence is limited to model prediction (L5) and class-level reasoning, and second-generation antihistamines are generally preferred in current practice.

**To proceed, the following is needed:**
- Clinical or observational evidence of cyclizine in allergic urticaria
- Mechanism of action data
- SAHPRA Professional Information, including warnings and contraindications, for safety screening
- Comparison against second-generation antihistamines, given sedation and anticholinergic burden

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "The product is a single-ingredient registration with a valid status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200497 (cyclizine lactate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200497) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

