---
layout: default
title: Dextromethorphan
parent: Model Prediction Only (L5)
nav_order: 171
drugbank_id: DB00514
evidence_level: L5
indication_count: 5
monitor_inn: "DEXTROMETHORPHAN"
predicted_indications: ["nasal cavity disease", "faucial diphtheria", "trigeminal autonomic cephalalgia", "cervical disc degenerative disorder", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Dextromethorphan: predicted new indication nasal cavity disease (evidence level L5). In South Africa: 40 SAHPRA registrations (23 valid)"
---

# Dextromethorphan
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

## Dextromethorphan: NMDA receptor antagonist and sigma-1 agonist antitussive → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Dextromethorphan is an antitussive used in cough and cold products in South Africa. The TxGNN model predicts it may be relevant for **nasal cavity disease**, but **no clinical trials and no publications** were found to support this direction, so it rests on model prediction alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 23 of 40; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 40 (valid: 23, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dextromethorphan hydrobromide, bupropion hydrochloride (a combination product containing dextromethorphan): "Dextromethorphan is an uncompetitive antagonist of the NMDA receptor (an ionotropic glutamate receptor) and a sigma-1 receptor agonist. The mechanism of dextromethorphan in the treatment of MDD and agitation associated with dementia due to Alzheimer’s disease is unclear." ([DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79), label version 2026-08-17; accessed 2026-11-19.) Dextromethorphan is generally described as an antitussive acting as an NMDA receptor antagonist and sigma-1 receptor agonist. These actions relieve cough, but they do not directly address disease of the nasal cavity.

The high prediction score most likely reflects overlap with upper-respiratory symptom uses (such as rhinitis and common cold products) rather than a new mechanism. Combination cold and flu products in which dextromethorphan sits alongside other ingredients may also play a role, because the other components, not dextromethorphan, provide nasal symptom relief. No trial or publication was supplied that studies nasal cavity disease directly. The mechanistic reasoning is therefore limited and hypothetical.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

Approved indication text is not recorded in the local data for any of them. Essential Medicines List (EML) status was not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-dextromethorphan-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 5 SAHPRA registrations found are valid single-ingredient products. Approved indication text is not recorded in the local data for any of them." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-dextromethorphan-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/10.1/0002 | Benylin Dmd | syrup | Valid |
| 27/10.1/0553 | Flusin dm | syrup | Valid |
| 27/5.8/0286 | Sinustat flu | syrup | Valid |
| 28/5.8/0231 | Flustat | syrup | Valid |
| 28/5.8/0304 | Kiddyflu | syrup | Valid (status not confirmed by SAHPRA) |

Showing 5 of 40 registrations (valid registrations first).

<!-- licenses:end -->

---

## Safety Considerations

**Drug Interactions** (100 interactions were found; the main ones are listed):
- **Major:** dexfenfluramine, dolasetron, fenfluramine, granisetron, lorcaserin, ondansetron, palonosetron, sibutramine. Several of these are serotonergic agents or 5-HT3 antagonists, so serotonergic effects and QT-related risk should be considered.
- **Moderate:** bupropion, morphine (including liposomal), cimetidine, dronabinol, eliglustat, glycerol phenylbutyrate, mazindol, metoclopramide, nabilone, opium, phentermine.

Label warnings and contraindications from the SAHPRA Professional Information (PI) were not available in the data compiled for this report. Please refer to the SAHPRA-approved PI for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction (score 0.9998) has no supporting clinical trials or publications for nasal cavity disease. The evidence level is L5, and the mechanism is unclear. The safety label data is also missing.

**To proceed, the following is needed:**
- A targeted literature and trial registry search (including SANCTR and PACTR) for dextromethorphan in nasal cavity disease
- Mechanism of action data to clarify the link to nasal conditions
- SAHPRA Professional Information (warnings, contraindications and approved indications) for the registered products
- A review of the interaction profile, especially with serotonergic agents and 5-HT3 antagonists, before any new use is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 5 SAHPRA registrations found are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

