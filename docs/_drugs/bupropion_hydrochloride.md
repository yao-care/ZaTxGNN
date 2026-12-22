---
layout: default
title: Bupropion Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 79
evidence_level: L5
indication_count: 10
drugbank_id: DB01156
monitor_inn: "Bupropion"
predicted_indications: ["attention deficit-hyperactivity disorder", "attention deficit hyperactivity disorder, inattentive type", "faciodigitogenital syndrome", "specific developmental disorder", "chondromyxoid fibroma", "proximal 16p11.2 microdeletion syndrome", "hypervitaminosis", "benign paroxysmal torticollis of infancy", "trigeminal nerve neoplasm", "obsolete hypertelorism (disease)"]
last_modified_at: 2026-12-22
description: "Bupropion Hydrochloride: predicted new indication Attention deficit-hyperactivity disorder (evidence level L5). In South Africa: 30 SAHPRA registrations (25 valid)"
---

# Bupropion Hydrochloride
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

## Bupropion Hydrochloride: Attention deficit-hyperactivity disorder
{: .text-alpha }

---

## One-Sentence Summary

Bupropion hydrochloride is a norepinephrine-dopamine reuptake inhibitor (NDRI) with established use in major depressive disorder and smoking cessation.
The current evidence pack contains **no TxGNN repurposing predictions** for this drug, meaning a formal drug repurposing evaluation cannot be completed at this stage.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Attention deficit-hyperactivity disorder |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | Not evaluable |
| South Africa Market Status | Marketed (valid licences: 25 of 30) |
| Number of SAHPRA Registrations | 30 (valid: 25) |
| Recommended Decision | **Hold** |

---

## Why This Evaluation Cannot Proceed

The evidence pack for bupropion hydrochloride was submitted with an **empty predicted indications list**. Without a TxGNN-predicted target indication, there is no mechanistic hypothesis to evaluate, no clinical trial evidence to retrieve, and no literature corpus to assess. The pipeline that generates repurposing candidates did not produce output for this drug — most likely because the DrugBank ID is missing, which is required to anchor the drug to the TxGNN knowledge graph.

From publicly available knowledge, bupropion acts by inhibiting the reuptake of norepinephrine and dopamine and weakly antagonising nicotinic acetylcholine receptors. These mechanisms have driven interest in repurposing bupropion for conditions such as attention-deficit/hyperactivity disorder (ADHD), weight management, and sexual dysfunction — however, **none of these directions can be formally evaluated here** because no TxGNN score or evidence pack was generated.

Two blocking data gaps are formally recorded in the evidence pack:

- **DG001 (Blocking):** Professional Information (PI) warnings and contraindications are missing. This prevents even a basic first-pass safety screen.
- **DG002 (High):** Mechanism of action data was not retrieved from DrugBank. This prevents mechanistic plausibility analysis.

Until these gaps are resolved and the prediction pipeline is re-run with a valid DrugBank ID, this report cannot progress beyond the hold decision.

<!-- review:begin za-lic-20261105-bupropion_hydrochloride-2 -->

> **Review correction (2026-11-05)**: Originally stated: "No SAHPRA registrations were found for bupropion hydrochloride in the current evidence pack (total licences: 0)." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-bupropion_hydrochloride-2 -->

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 41/1.2/0371 | Wellbutrin xl | Srt | Valid |
| 41/1.2/0372 | Wellbutrin xl | Srt | Valid |
| 41/1.2/0373 | Voxra Xl 150 | tablet | Valid |
| 41/1.2/0374 | Voxra Xl 300 | tablet | Valid |
| 43/34/0448 | Nicolift | tablet | Valid |

Showing 5 of 30 registrations (valid registrations first).

<!-- licenses:end -->

> **Important verification note:** This result should be independently confirmed against the [SAHPRA online medicines register](https://www.sahpra.org.za/). Bupropion-containing products such as **Wellbutrin XL** (antidepressant) and **Zyban** (smoking cessation) are known to be available in South Africa under Section 21 authorisations or full registration in other markets.

---

## Safety Considerations

> Please refer to the SAHPRA-approved Professional Information (PI) for complete safety information. Report adverse drug reactions to SAHPRA.
>
> Based on published pharmacological data (not from this evidence pack), clinicians should note the following pending PI confirmation:
> - **Seizure risk:** Bupropion carries a dose-dependent risk of seizures; the incidence increases at doses above 450 mg/day.
> - **Eating disorder contraindication:** Contraindicated in patients with a current or prior diagnosis of anorexia nervosa or bulimia nervosa.
> - **Seizure disorder contraindication:** Contraindicated in patients with a history of seizure disorders.
> - **MAO inhibitor interaction:** Contraindicated with concurrent or recent use of monoamine oxidase inhibitors (MAOIs).
>
> These points require formal verification from the approved PI before any clinical or repurposing decision is made.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No TxGNN repurposing predictions were generated for bupropion hydrochloride in this evidence pack, making a formal drug repurposing evaluation impossible. The absence of a DrugBank ID is the most likely root cause and must be resolved first.

**To proceed, the following is needed:**

- **Resolve DG001 (Blocking):** Retrieve the approved Professional Information (PI) from SAHPRA or a recognised pharmacopoeia source; extract warnings and contraindications.
- **Resolve DG002 (High):** Query DrugBank API using the drug name "bupropion hydrochloride" or its synonyms (bupropion, amfebutamone) to obtain the DrugBank ID (expected: DB01156) and MOA data.
- **Re-run TxGNN pipeline:** With a confirmed DrugBank ID, re-run the TxGNN model (deep learning) prediction to generate repurposing candidates and populate `predicted_indications`.
- **Confirm SAHPRA status:** Manually verify the South African register for current or historical bupropion product registrations.
- **Generate a new evidence pack (v5):** Once the above steps are complete, re-submit for full evaluation.

---

*This report is generated for research reference only and does not constitute medical advice. All drug repurposing candidates require clinical validation before any clinical application. Report adverse drug reactions to SAHPRA.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "and no SAHPRA registration records" | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "No SAHPRA registrations were found for bupropion hydrochloride in the current evidence pack (total licences: 0)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "**Important verification note:** This result should be independently confirmed against the [SAHPRA online medicines register](https://www.sa" | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

