---
layout: default
title: Diclofenac
parent: Model Prediction Only (L5)
nav_order: 174
drugbank_id: DB00586
evidence_level: L5
indication_count: 10
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
last_modified_at: 2026-11-24
description: "Diclofenac: predicted new indication hypotrichosis simplex of the scalp (evidence level L5). In South Africa: 107 SAHPRA registrations (86 valid)"
---

# Diclofenac
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Diclofenac: NSAID (COX inhibitor) → hypotrichosis simplex of the scalp
{: .text-alpha }

## One-Sentence Summary

Diclofenac is a non-steroidal anti-inflammatory drug (NSAID) that inhibits cyclo-oxygenase (COX). The TxGNN model predicts it may be effective for **hypotrichosis simplex of the scalp**, but **no clinical trials and no publications** were found for this disease, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9969 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 86 of 107; 7 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 107 (valid: 86, of which 7 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for diclofenac: "Diclofenac has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of diclofenac, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970), label version 2026-09-24; accessed 2026-11-19.) Diclofenac belongs to the NSAID class, which acts by inhibiting COX-1 and COX-2 and thereby reducing prostaglandin-mediated inflammation, pain and swelling.

Hypotrichosis simplex of the scalp is a genetic hair-loss disorder (for example, variants in CDSN, APCDD1 or RPL21). No mechanistic link to prostaglandin inhibition has been established. The high TxGNN score is a model-based prediction only and is not supported by any trial or publication. This prediction should be regarded as a hypothesis, not as a reasoned therapeutic proposal.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

Diclofenac is marketed in South Africa. The records list single-ingredient products in oral (tablet, capsule), injectable, suppository, sachet and topical gel forms. Indication text is not recorded in the local data. The main registrations are:

<!-- review:begin za-lic-20261105-diclofenac-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Diclofenac is marketed in South Africa, with 14 valid SAHPRA registrations and none cancelled. The records list single-ingredient products in oral (tablet, capsule), injectable, suppository, sachet and topical gel forms." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-diclofenac-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/3.1/0121 | Panamor supp | suppository | Valid |
| 27/3.1/0314 | A-lennon diclofenac | tablet | Valid |
| 27/3.1/0315 | A-lennon diclofenac | tablet | Valid |
| 27/3.1/0321 | Veltex 75cr | Src | Valid |
| 28/3.1/0306 | Cataflam d dispersible | effervescent tablet | Valid |

Showing 5 of 107 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status is not available in the data compiled for this report.

---

## Safety Considerations

SAHPRA package-insert warnings and contraindications were not available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

**Drug Interactions** (interaction screening returned 100 entries; examples shown):
- **Moderate**: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide (corticosteroids); acetylsalicylic acid; mesalazine and balsalazide; metformin; sulfonylureas (glipizide, glimepiride, chlorpropamide, acetohexamide); aprepitant; exenatide; fenfluramine and dexfenfluramine
- **Minor**: famotidine, ranitidine, cimetidine

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. There are no trials or publications for this disease, and no plausible mechanism links COX inhibition to a genetic hair-follicle disorder.

**To proceed, the following is needed:**
- A credible mechanistic rationale linking diclofenac to the pathology of hypotrichosis simplex
- Preclinical or clinical evidence that directly studies this disease
- SAHPRA Professional Information, to complete the safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 14 valid SAHPRA registrations and none cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism-of-action data for diclofenac are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

