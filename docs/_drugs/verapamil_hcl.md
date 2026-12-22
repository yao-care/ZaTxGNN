---
layout: default
title: Verapamil Hcl
parent: Model Prediction Only (L5)
nav_order: 547
evidence_level: L5
indication_count: 6
drugbank_id: DB00661
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
last_modified_at: 2026-12-22
description: "Verapamil Hcl: predicted new indication Obsolete bundle branch block (evidence level L5). In South Africa: 22 SAHPRA registrations (18 valid)"
---

# Verapamil Hcl
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Verapamil Hcl: Obsolete bundle branch block
{: .text-alpha }

## One-Sentence Summary

Verapamil is a non-dihydropyridine L-type calcium channel blocker that slows conduction through the atrioventricular (AV) node.
The TxGNN model predicts it for **obsolete bundle branch block** with a score of 0.9962, but **no clinical trials and no publications** were found for this prediction.
The disease term is marked obsolete, and the mechanism would be expected to worsen conduction disease rather than treat it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Obsolete bundle branch block |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 18 of 22) |
| Number of SAHPRA Registrations | 22 (valid: 18) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for verapamil hcl: "Essential hypertension: Verapamil exerts antihypertensive effects by decreasing systemic vascular resistance, usually without orthostatic decreases in blood pressure or reflex tachycardia; bradycardia (rate less than 50 beats/min) is uncommon (1.4%). During isometric or dynamic exercise, verapamil hydrochloride does not alter systolic cardiac function in patients with normal ventricular function." ([DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af1249b0-e889-4f02-bdc2-54862de0545e), label version 2026-10-30; accessed 2026-12-21.) Verapamil is a calcium channel blocker that acts mainly on cardiac and vascular smooth muscle. It slows AV nodal conduction.

That action argues against the prediction. Slowing conduction would be expected to worsen conduction disease such as bundle branch block. The high model score therefore has no supporting mechanistic rationale.

The predicted disease term is also marked obsolete, so it is not a well-defined clinical indication. This prediction should be treated as a model output only.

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
| 31/7.1/0637 | Verahexal 240 sr | Srt | Valid |
| H/7.1.4/237 | Vasomil - 40 | tablet | Valid |
| H0646 | Isoptin  40Mg | tablet | Valid |
| M/7.1.4/179 | Vasomil 80 | tablet | Valid |
| Q/7.1.4/161 | Verapamil 40 oethmaan | tablet | Valid |

Showing 5 of 22 registrations (valid registrations first).

<!-- licenses:end -->

Verapamil is marketed in South Africa. Several valid single-ingredient registrations exist, in oral tablet and sustained-release forms. Injectable products are also registered, but their licence records are classified as combinations, so they are not used to describe single-ingredient verapamil. The registration table is added by the site program from the licence records.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

Verapamil's slowing of AV nodal conduction is a particular concern in any patient with an existing conduction abnormality.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone (evidence level L5). No trials or publications address this disease, and the known pharmacology of verapamil points toward possible harm in conduction disease. The disease term is also obsolete.

**To proceed, the following is needed:**
- A current, well-defined disease term to replace the obsolete one, followed by a re-run of the prediction
- Any clinical or mechanistic evidence that directly links verapamil to this condition
- Detailed mechanism-of-action data
- SAHPRA Professional Information warnings and contraindications for a formal safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af1249b0-e889-4f02-bdc2-54862de0545e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

