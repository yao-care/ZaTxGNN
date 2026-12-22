---
layout: default
title: Dihydrocodeine
parent: Model Prediction Only (L5)
nav_order: 178
drugbank_id: DB01551
evidence_level: L5
indication_count: 8
monitor_inn: "Dihydrocodeine"
predicted_indications: ["nasal cavity disease", "allergic urticaria", "papillary conjunctivitis", "faucial diphtheria", "cervical disc degenerative disorder", "headache disorder", "cold urticaria", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-11-24
description: "Dihydrocodeine: predicted new indication nasal cavity disease (evidence level L5). In South Africa: 4 SAHPRA registrations (3 valid)"
---

# Dihydrocodeine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Dihydrocodeine: Opioid analgesic and antitussive → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Dihydrocodeine is an opioid analgesic and cough suppressant that is currently marketed in South Africa.
The TxGNN model predicts it may be relevant to **nasal cavity disease**, but **no clinical trials and no publications** directly support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 3 of 4) |
| Number of SAHPRA Registrations | 4 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of dihydrocodeine as: Mu opioid receptor agonist ([ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266), CC BY-SA 3.0; accessed 2026-12-01.) It is an opioid, and opioids act mainly on central cough and pain pathways. They do not act on nasal tissue pathology.

The high score probably reflects similarity to the nasal and upper-airway conditions that dihydrocodeine-containing products are known to be used for symptomatically. It probably does not reflect a new disease-modifying mechanism. Because the mechanism data is missing, the link between the drug and nasal cavity disease cannot be verified. The prediction should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for nasal cavity disease.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| B0726 | Df 118 | tablet | Valid |
| B0730 | Df 118 1ml | injection | Valid |
| B1041 | Paracodin | syrup | Valid |
| B1040 | Paracodin | Not recorded | Cancelled |

<!-- licenses:end -->

Essential Medicines List (EML) status could not be determined from the data compiled for this report.

<!-- review:begin za-lic-20261105-dihydrocodeine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are single-ingredient products with valid status. Essential Medicines List (EML) status could not be determined from the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-dihydrocodeine-1 -->

## Safety Considerations

**Drug Interactions:** The interaction screen returned 100 interacting drugs. Examples of the interactions listed:
- **Major:** alvimopan, bupropion
- **Moderate:** aprepitant, atropine, cimetidine, dexamethasone, loperamide, glycopyrronium, hyoscyamine and other anticholinergic or antidiarrhoeal agents, as well as granisetron and dolasetron

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The score is very high, but there are no clinical trials or publications for nasal cavity disease, and the mechanism cannot be assessed. As an opioid, dihydrocodeine also carries risks of dependence and respiratory depression, which are hard to justify without evidence of benefit.

**To proceed, the following is needed:**
- Mechanism of action data for dihydrocodeine
- SAHPRA Professional Information (warnings and contraindications), which is currently missing
- Published or registered studies that directly address nasal cavity disease
- Clarification of whether the prediction adds anything beyond the symptomatic use already known in upper-airway conditions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are single-ingredient products with valid status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Detailed mechanism of action data is not currently available for dihydrocodeine" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

