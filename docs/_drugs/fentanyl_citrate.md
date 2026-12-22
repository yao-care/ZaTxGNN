---
layout: default
title: Fentanyl Citrate
parent: Model Prediction Only (L5)
nav_order: 232
evidence_level: L5
indication_count: 2
drugbank_id: DB00813
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
last_modified_at: 2026-12-22
description: "Fentanyl Citrate: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). In South Africa: 33 SAHPRA registrations (21 valid)"
---

# Fentanyl Citrate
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

## Fentanyl Citrate: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Fentanyl citrate is a potent, short-acting opioid analgesic marketed in South Africa as injections, transdermal patches and (previously) effervescent buccal tablets.
The TxGNN model predicts it may be relevant to **nephrogenic syndrome of inappropriate antidiuresis**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 21 of 33; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 33 (valid: 21, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fentanyl citrate: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), label version 2026-10-23; accessed 2026-12-21.) Fentanyl is generally known as a mu-opioid receptor agonist, but this could not be checked against curated mechanism data here.

Nephrogenic syndrome of inappropriate antidiuresis is caused by gain-of-function variants in the vasopressin V2 receptor (AVPR2), or in some cases GNAS-related signalling. These variants cause water retention even though vasopressin is suppressed. Opioids can influence vasopressin release in the brain and can contribute to SIADH-like states. That effect acts upstream of the receptor, while the defect in this disease is receptor-intrinsic and downstream.

No plausible mechanism is evident by which fentanyl would correct a constitutively active V2 receptor. Opioid-associated antidiuresis could in principle worsen hyponatraemia. The link is therefore a computational signal only, and the mechanistic case is weak.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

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

## Safety Considerations

No label-based warnings, contraindications or drug interaction data were available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

Fentanyl is a potent opioid with known risks of respiratory depression, tolerance, dependence and abuse. Any use in a new population would need careful risk assessment against these class risks, particularly given the possible worsening of hyponatraemia noted above.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (evidence level L5). No clinical trials or publications address this disease, and the mechanism argues against benefit. Fentanyl's risk profile is also unfavourable for this use.

**To proceed, the following is needed:**
- Mechanism of action data and a mechanistic rationale showing how a mu-opioid agonist could affect a receptor-intrinsic V2 defect
- Preclinical or clinical data directly studying nephrogenic syndrome of inappropriate antidiuresis
- Safety information from the SAHPRA Professional Information (warnings, contraindications, interactions), with attention to effects on water balance and sodium

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

