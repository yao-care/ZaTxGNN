---
layout: default
title: Dexmedetomidine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 166
evidence_level: L5
indication_count: 5
drugbank_id: DB00633
monitor_inn: "Dexmedetomidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-22
description: "Dexmedetomidine Hydrochloride: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). In South Africa: 31 SAHPRA registrations (30 valid)"
---

# Dexmedetomidine Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Dexmedetomidine Hydrochloride: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Dexmedetomidine hydrochloride is a selective alpha-2 adrenergic agonist that is marketed in South Africa as an injectable or infusion product.
The TxGNN model predicts it may be relevant to **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**.
Currently **0 clinical trials** and **0 publications** support this prediction, so it is a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 30 of 31) |
| Number of SAHPRA Registrations | 31 (valid: 30) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dexmedetomidine hydrochloride: "Dexmedetomidine is a central alpha-2 adrenergic receptor agonist. The mechanism of action of IGALMI in the acute treatment of agitation associated with schizophrenia, schizoaffective disorder, or bipolar I or II disorder is thought to be due to activation of presynaptic alpha-2 adrenergic receptors." ([DailyMed: Igalmi (dexmedetomidine) prescribing information, BioXcel Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99476e8c-2527-4cb0-9d67-9f9cd91343c6), label version 2026-11-13; accessed 2026-12-21.) Dexmedetomidine is known as a selective alpha-2 adrenergic agonist. Such agents reduce sympathetic outflow, and this could in theory influence renal water handling.

The biological link to NSIAD is weak. NSIAD is caused by gain-of-function variants in the vasopressin V2 receptor gene (*AVPR2*). The resulting water retention occurs independently of vasopressin, and alpha-2 agonism does not act on this receptor pathway. The high score therefore reflects a pattern found by the model, not a mechanism that has been demonstrated. No clinical or laboratory evidence has been compiled to test it.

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
| 34/2.9/0239 | Precedex concentrated solution vial 2ml | injection | Valid |
| 50/2.9/1064 | Demodinex | injection | Valid |
| 54/2.9/0218 | Dexisun | infusion | Valid |
| 54/2.9/0696 | Sedmedex 100 Μg/Ml | injection | Valid |
| 48/2.9/0969 | Sedalpha 100 Μg/Ml | injection | Valid |

Showing 5 of 31 registrations (valid registrations first).

<!-- licenses:end -->

Dexmedetomidine hydrochloride is marketed in South Africa, and valid SAHPRA registrations exist for single-ingredient products. The products are injectable or infusion presentations (injection, infusion, vial, ampoule and solution forms). The detailed registration table is added by the site program from the licence records.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5), with no registered trials or publications for this disease. The proposed mechanism is also biologically weak, because NSIAD is driven by *AVPR2* gain-of-function variants rather than by pathways that alpha-2 agonists modulate.

**To proceed, the following is needed:**
- Preclinical or mechanistic data showing that alpha-2 agonism can affect free-water excretion or V2-receptor-independent antidiuresis
- Case reports or early clinical observations in patients with NSIAD
- Detailed mechanism of action data for dexmedetomidine
- Safety information from the SAHPRA Professional Information, including warnings and contraindications, which was not available for this report
- Confirmation that an injectable-only drug can be used in a chronic, rare genetic condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Igalmi (dexmedetomidine) prescribing information, BioXcel Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99476e8c-2527-4cb0-9d67-9f9cd91343c6) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

