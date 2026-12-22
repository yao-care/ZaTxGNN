---
layout: default
title: Fenoterol
parent: Model Prediction Only (L5)
nav_order: 225
drugbank_id: DB01288
evidence_level: L5
indication_count: 8
monitor_inn: "Fenoterol"
predicted_indications: ["multiple system atrophy", "postural orthostatic tachycardia syndrome", "variably protease-sensitive prionopathy", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "sinoatrial block", "sinoatrial node disease"]
last_modified_at: 2026-11-24
description: "Fenoterol: predicted new indication multiple system atrophy (evidence level L5). In South Africa: 13 SAHPRA registrations (6 valid)"
---

# Fenoterol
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

## Fenoterol: Beta-2 adrenergic agonist → Multiple system atrophy (multiple system atrophy)
{: .text-alpha }

Note: because the page language is English, the main prediction name is written once without parentheses: **multiple system atrophy**.

## One-Sentence Summary

Fenoterol is a beta-adrenergic agonist that is marketed in South Africa in several products.
The TxGNN model predicts it may be relevant for **multiple system atrophy**, but **no clinical trials and no publications** were found to support this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | multiple system atrophy |
| TxGNN Prediction Score | 0.9970 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 6 of 13; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 13 (valid: 6, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of fenoterol as: Beta-2 adrenergic receptor agonist ([ChEMBL CHEMBL32800 (fenoterol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL32800), CC BY-SA 3.0; accessed 2026-11-19.) Fenoterol is known as a beta-2 adrenergic agonist, and pharmacology records show activity at beta-1, beta-2 and beta-3 adrenoceptors. It has been described as a bronchodilator and as an agent used to suppress premature labour.

A theoretical link to multiple system atrophy (MSA), which involves autonomic failure and orthostatic hypotension, is conceivable through cardiovascular effects. However, beta-2 mediated vasodilation would more likely worsen orthostatic hypotension than relieve it. The prediction therefore rests on the model score alone and is mechanistically questionable.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 33/10.2.1/ 0194 | Adco-fenoterol | vial | Valid |
| 33/10.2.1/0195 | Adco-fenoterol | vial | Valid |
| 35/10.2.1/0004 | Adco-nebrafen 4ml | vial | Valid (status not confirmed by SAHPRA) |
| A40/10.2/0624 | Fenovent | syrup | Valid |
| 59/10.2.1/0642 | Ipratropium Fenoterol Glenmark | metered dose | Valid |

Showing 5 of 13 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not recorded in the data compiled for this report.

<!-- review:begin za-lic-20261105-fenoterol-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All four registrations are currently valid. Essential Medicines List status is not recorded in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fenoterol-1 -->

## Safety Considerations

- **Drug Interactions / Pharmacology**: Fenoterol acts on beta-1, beta-2 and beta-3 adrenoceptors. No drug–drug interaction records with named co-medications were available.
- **Mechanism-related concerns for the predicted use**: Beta-2 agonism can cause tachycardia, tremor, peripheral vasodilation and hypokalaemia. In a condition characterised by orthostatic hypotension, vasodilation could be harmful.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for multiple system atrophy has no supporting clinical trials or publications (evidence level L5), and the known pharmacology of beta-2 agonists suggests possible harm rather than benefit in orthostatic hypotension.

**To proceed, the following is needed:**
- Mechanism-of-action data and a plausible biological rationale linking beta-2 agonism to multiple system atrophy
- Preclinical or clinical studies that directly address this disease
- SAHPRA Professional Information review for warnings and contraindications
- A cardiovascular and autonomic safety assessment in patients with autonomic failure

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All four registrations are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL32800 (fenoterol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL32800) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

