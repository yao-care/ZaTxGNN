---
layout: default
title: Insulin Detemir
parent: Model Prediction Only (L5)
nav_order: 264
evidence_level: L5
indication_count: 9
monitor_inn: "INSULIN DETEMIR"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
last_modified_at: 2026-11-20
description: "Insulin Detemir: predicted new indication autoimmune oophoritis (evidence level L5). In South Africa: 1 SAHPRA registration (1 valid)"
---

# Insulin Detemir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Insulin Detemir: Long-acting basal insulin analogue → autoimmune oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin detemir is a long-acting basal insulin analogue.
The TxGNN model predicts it may be relevant to **autoimmune oophoritis**, with a score of 0.9967.
There are currently **no clinical trials and no publications** supporting this prediction, so it rests on the model alone.

<!-- review:begin za-lic-20261201s-insulin_detemir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Insulin detemir is a long-acting basal insulin analogue that is registered and marketed in South Africa." Removed fixed licence counts or status (review 2026-12-01): they change with the weekly SAHPRA registration data. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData).

<!-- review:end za-lic-20261201s-insulin_detemir-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | autoimmune oophoritis |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 1 of 1) |
| Number of SAHPRA Registrations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin detemir: "The primary activity of insulin, including LEVEMIR, is regulation of glucose metabolism. Insulins and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Levemir (insulin detemir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82192527-99aa-4b53-8ce9-9173668d309c), label version 2024-10-09; accessed 2026-11-19.) Insulin detemir is a basal insulin analogue, and insulin analogues act by binding the insulin receptor to lower blood glucose.

The data compiled for this report do not show a clear mechanistic reason for a basal insulin to treat an autoimmune ovarian condition. The only plausible link is indirect: autoimmune endocrine conditions often cluster with type 1 diabetes, which may be why the model associates the two. This is a statistical association, not evidence that insulin detemir acts on the ovarian autoimmune process. The prediction should therefore be regarded as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 38/21.1/0084 | Levemir flexpen prefilled 3ml | injection | Valid |

<!-- licenses:end -->

The data compiled for this report do not state whether the product is on the Essential Medicines List.

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 records. Those in the sample reviewed are mostly of moderate severity. Examples include:
  - Other glucose-lowering agents: metformin, pioglitazone, alogliptin, albiglutide (additive hypoglycaemia risk)
  - Beta-agonists and sympathomimetics: salbutamol, formoterol, epinephrine, phenylephrine, pseudoephedrine (may alter glycaemic control)
  - Corticosteroids: hydrocortisone (moderate), and topical hydrocortisone and alclometasone (minor)
  - Others: acebutolol, acetazolamide, doxycycline, ethinylestradiol, estradiol, hydrochlorothiazide, alpelisib, ethanol

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9967) but no supporting trials or publications, and no clear mechanism links a basal insulin to autoimmune oophoritis. No study directly addresses this disease, so the evidence level is L5.

**To proceed, the following is needed:**
- Published or registered studies that directly address insulin detemir in autoimmune oophoritis
- A defined mechanistic rationale, including detailed mechanism of action data
- The SAHPRA Professional Information, to complete the safety review
- A clinical need assessment for this rare condition in the South African setting

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Levemir (insulin detemir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82192527-99aa-4b53-8ce9-9173668d309c) |
| 2026-12-01 | “…registered and marketed in South Africa” → status statement removed | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

