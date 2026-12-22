---
layout: default
title: Cinchocaine
parent: Model Prediction Only (L5)
nav_order: 121
drugbank_id: DB00527
evidence_level: L5
indication_count: 7
monitor_inn: "CINCHOCAINE"
predicted_indications: ["bronchitis", "acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "acne keloid", "hydroa vacciniforme, familial", "amyopathic dermatomyositis"]
last_modified_at: 2026-11-24
description: "Cinchocaine: predicted new indication Bronchitis (evidence level L5). In South Africa: 6 SAHPRA registrations (5 valid)"
---

# Cinchocaine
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

## Cinchocaine: Amide-type local anaesthetic (sodium channel blocker) → Bronchitis
{: .text-alpha }

## One-Sentence Summary

Cinchocaine (dibucaine) is an amide-type local anaesthetic that blocks voltage-gated sodium channels and is marketed in South Africa in ointment and suppository products.
The TxGNN model predicts it may be effective for **bronchitis**, but **no clinical trials and no publications** were found to support this direction, so it remains a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 5 of 6; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 6 (valid: 5, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Cinchocaine is a local anaesthetic that blocks voltage-gated sodium channels in nerve membranes. Detailed mechanism of action data is not available in the data compiled for this report, so this description is based on general pharmacological knowledge of the drug class.

A theoretical link to bronchitis would be suppression of airway sensory nerve activity, which drives the cough reflex. Other local anaesthetics, such as lidocaine, have been studied for cough. However, cinchocaine is not established for inhaled or systemic use, and its toxicity profile argues for caution. The high TxGNN score is a computational output only and is not evidence of clinical benefit.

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
| E/11.8/0667 | Scheriproct (new formulary) | ointment | Valid |
| E/11.8/0668 | Scheriproct (new formulary) | Suh | Valid |
| E529 (ACT 101 1965) | Proctosedyl Suppositories | suppository | Valid (status not confirmed by SAHPRA) |
| E530 (ACT 101 1965) | Proctosedyl Ointment | ointment | Valid (status not confirmed by SAHPRA) |
| H/16.3/199 | MEDI-KEEL A Throat Gargle | solution | Valid |

Showing 5 of 6 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-cinchocaine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both products have valid registrations. Essential Medicines List (EML) inclusion status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-cinchocaine-1 -->

---

## Safety Considerations

- **Contraindications:** Label-based contraindications are not available. Please refer to the SAHPRA-approved Professional Information (PI) for safety information.
- **Drug Interactions:** No interactions were found in the data queried.

Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no registered trials, no publications and no confirmed mechanism for bronchitis. Cinchocaine is not an established inhaled or systemic agent, and the safety data needed for screening are missing.

**To proceed, the following is needed:**
- The SAHPRA Professional Information (warnings and contraindications), as safety screening cannot proceed without it
- Detailed mechanism of action data
- Preclinical or clinical studies that directly address bronchitis
- Assessment of a feasible route of administration for the proposed use, given that current products are topical or rectal

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both products have valid registrations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

