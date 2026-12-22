---
layout: default
title: Pioglitazone Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 426
evidence_level: L5
indication_count: 9
drugbank_id: DB01132
monitor_inn: "Pioglitazone"
predicted_indications: ["opsismodysplasia", "classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-12-22
description: "Pioglitazone Hydrochloride: predicted new indication Opsismodysplasia (evidence level L5). In South Africa: 14 SAHPRA registrations (12 valid)"
---

# Pioglitazone Hydrochloride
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

## Pioglitazone Hydrochloride: Opsismodysplasia
{: .text-alpha }

## One-Sentence Summary

Pioglitazone hydrochloride is an oral PPAR-gamma agonist that modulates insulin signalling and is registered in South Africa.
The TxGNN model predicts it may be relevant to **opsismodysplasia**, a rare skeletal dysplasia.
There are currently **no clinical trials** and **no publications** supporting this prediction, so it rests on the model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Opsismodysplasia |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 12 of 14; 5 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 14 (valid: 12, of which 5 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pioglitazone hydrochloride: "ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue." ([DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c), label version 2025-03-28; accessed 2026-12-21.) Pioglitazone is known as a PPAR-gamma agonist that modulates insulin signalling.

Opsismodysplasia is a rare skeletal dysplasia caused by INPPL1 mutations, which cause SHIP2 deficiency. This is thought to disturb PI3K/AKT signalling in chondrocytes. The only conceptual bridge is that pioglitazone also acts on insulin-related signalling pathways.

This link is speculative. It rests only on the model's prediction, and no study has tested pioglitazone in this condition. Pioglitazone does not correct the underlying genetic defect. The score of 0.9959 is a model output, not evidence of clinical benefit.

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
| 34/21.2/0498 | Actos | tablet | Valid (status not confirmed by SAHPRA) |
| 34/21.2/0499 | Actos | tablet | Valid (status not confirmed by SAHPRA) |
| 43/21.2/0140 | Accord Pioglitazone 15 | tablet | Valid (status not confirmed by SAHPRA) |
| 43/21.2/0141 | Accord Pioglitazone 30 | tablet | Valid (status not confirmed by SAHPRA) |
| 43/21.2/0142 | Accord Pioglitazone 45 | tablet | Valid (status not confirmed by SAHPRA) |

Showing 5 of 14 registrations (valid registrations first).

<!-- licenses:end -->

Pioglitazone is registered in South Africa as oral tablets, in several strengths and from several manufacturers. At least some registrations are valid. Not every licence status could be confirmed in the data compiled for this report. The detailed registration table is provided separately, and Essential Medicines List status is not recorded in the data.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications, so the evidence level is L5 (model prediction only). The proposed mechanistic link to opsismodysplasia is indirect and unproven. The safety and mechanism data in the compiled dataset are also incomplete.

**To proceed, the following is needed:**
- Preclinical or mechanistic studies showing that PPAR-gamma agonism affects SHIP2/INPPL1-related chondrocyte signalling
- Any case reports, registry data or clinical studies of pioglitazone in opsismodysplasia
- Mechanism of action data for pioglitazone from a curated source
- Warnings and contraindications from the SAHPRA Professional Information, to support safety screening
- Expert review of whether a trial is feasible in such a rare paediatric condition, including the safety of PPAR-gamma agonist exposure in growing children

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

