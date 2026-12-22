---
layout: default
title: Quinapril Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 454
evidence_level: L5
indication_count: 4
drugbank_id: DB00881
monitor_inn: "Quinapril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
last_modified_at: 2026-12-22
description: "Quinapril Hydrochloride: predicted new indication Malignant hypertensive renal disease (evidence level L5). In South Africa: 42 SAHPRA registrations (17 valid)"
---

# Quinapril Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Quinapril Hydrochloride: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Quinapril hydrochloride is an ACE inhibitor that is registered and marketed in South Africa. The TxGNN model predicts it may be useful for **malignant hypertensive renal disease**, with a score of 0.9986. No clinical trials or publications were found for this specific prediction, so the support is model-based only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 17 of 42; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 42 (valid: 17, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for quinapril hydrochloride: "Quinapril is deesterified to the principal metabolite, quinaprilat, which is an inhibitor of ACE activity in human subjects and animals. ACE is apeptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor, angiotensin II." ([DailyMed: quinapril prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f33dbbb1-1a4a-42b0-a5c5-3ac905823206), label version 2021-01-01; accessed 2026-12-21.) Quinapril belongs to the ACE inhibitor class. Blocking the renin-angiotensin-aldosterone system (RAAS) lowers angiotensin II, which drives raised pressure inside the kidney's filtering units (glomeruli) and damage to blood vessels in hypertensive kidney injury. This makes the prediction biologically plausible.

However, ACE inhibitors are already standard blood-pressure medicines. The high score may largely reflect the drug's existing class use rather than a genuinely new indication. The mechanistic link has not been checked against curated drug data, and no study specific to this disease was supplied.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for malignant hypertensive renal disease.

## South Africa Market Information

Quinapril is marketed in South Africa. No approved indication text is recorded in the local licence data. Main single-ingredient registrations that are currently valid:

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| A40/7.1.3/0601 | Quinagen 5 Mg | tablet | Valid |
| A40/7.1.3/0602 | Quinagen 10 Mg | tablet | Valid |
| A40/7.1.3/0603 | Quinagen 20 Mg | tablet | Valid |
| A40/7.1.3/0604 | Quinagen 40 Mg | tablet | Valid |
| 38/7.1.3/0210 | Adco-Quinaretic 10/12.5 | tablet | Valid (status not confirmed by SAHPRA) |

Showing 5 of 42 registrations (valid registrations first).

<!-- licenses:end -->

Valid combination products (quinapril with hydrochlorothiazide, for example Kwinco and Quinapril Plus Htz Oethmaan) exist but do not describe how single-ingredient quinapril is approved. Available dosage forms: oral tablet; one injection record (Abic Carboplatin 450) has unconfirmed status and appears to be a different product.

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

## Other Predictions in the Data

These are listed for context only. The main prediction remains malignant hypertensive renal disease.

| Predicted Disease | TxGNN Score | Evidence Level | Note |
|------|------|------|------|
| pulmonary hypertension with unclear multifactorial mechanism | 0.9985 | L5 | No trials or literature |
| pulmonary hypertension owing to lung disease and/or hypoxia | 0.9985 | L5 | One 1996 preclinical study of quinapril in hypoxic pulmonary hypertension ([8873672](https://pubmed.ncbi.nlm.nih.gov/8873672/), Circulation); no human data |
| Braddock syndrome | 0.9979 | L5 | No clear mechanistic link; no trials or literature |

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The main prediction rests on model output alone, with no clinical trials or publications for malignant hypertensive renal disease (evidence level L5). Because ACE inhibitors are already standard antihypertensives, the signal may simply restate existing class use.

**To proceed, the following is needed:**
- Mechanism of action data from a curated source such as DrugBank
- Warnings and contraindications from the SAHPRA package insert
- A literature and trial search specific to ACE inhibitors in malignant hypertensive nephropathy
- Clinical review of whether this is a genuinely new use beyond existing antihypertensive indications

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: quinapril prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f33dbbb1-1a4a-42b0-a5c5-3ac905823206) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

