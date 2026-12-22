---
layout: default
title: Fentanyl
parent: Model Prediction Only (L5)
nav_order: 226
drugbank_id: DB00813
evidence_level: L5
indication_count: 2
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
last_modified_at: 2026-12-22
description: "Fentanyl: predicted new indication nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). In South Africa: 33 SAHPRA registrations (21 valid)"
---

# Fentanyl
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Fentanyl: Synthetic mu-opioid receptor agonist → nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Fentanyl is a potent synthetic opioid used in injectable and effervescent tablet forms in South Africa.
The TxGNN model predicts it may be relevant to **nephrogenic syndrome of inappropriate antidiuresis**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction is computational only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 21 of 33; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 33 (valid: 21, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fentanyl: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), label version 2026-10-23; accessed 2026-11-19.) Fentanyl is a strong opioid analgesic, and opioids are generally understood to act on mu-opioid receptors.

Nephrogenic syndrome of inappropriate antidiuresis (NSIAD) is caused by gain-of-function mutations in the vasopressin V2 receptor gene (AVPR2), which leads to water retention despite low antidiuretic hormone levels. Fentanyl has no established mechanistic link to this pathway. Opioids can modulate antidiuretic hormone release in general, but this would not address a defect located in the kidney receptor itself. The high score should therefore be treated as a computational signal only, not as a biologically supported rationale.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/2.9/0288 | Durogesic 4.2mg/patch | patch | Valid |
| 28/2.9/0289 | Durogesic 8.4mg/patch | patch | Valid |
| 28/2.9/0290 | Durogesic 12.6mg/patch 75mcg per hour | patch | Valid |
| 28/2.9/0291 | Durogesic  16.8mg/patch | patch | Valid |
| 29/2.7/0604 | Pharma-q fentanyl ampoule 10ml | injection | Valid |

Showing 5 of 33 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-fentanyl-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are single-ingredient products and both are currently valid. Essential Medicines List status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fentanyl-1 -->

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified in the interaction screening. Examples of those rated **Major**: alvimopan, aprepitant, bupropion, clarithromycin, clotrimazole, dexamethasone, dexfenfluramine, dolasetron, fenfluramine, granisetron, lorcaserin. Examples rated **Moderate**: atropine, cimetidine, clidinium, dicyclomine, dronabinol, eluxadoline, glycopyrronium, hyoscyamine.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no clinical trials or publications addressing nephrogenic syndrome of inappropriate antidiuresis, and no plausible mechanistic link to the vasopressin V2 receptor defect that causes it.

**To proceed, the following is needed:**
- Mechanistic evidence for any fentanyl effect on the AVPR2 / vasopressin pathway
- Preclinical or case-based studies in this disease
- The SAHPRA Professional Information (warnings, contraindications, approved indications) for a safety review
- Detailed mechanism of action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are single-ingredient products and both are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

