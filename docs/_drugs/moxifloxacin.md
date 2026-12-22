---
layout: default
title: Moxifloxacin
parent: Model Prediction Only (L5)
nav_order: 333
drugbank_id: DB00218
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "MOXIFLOXACIN"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
description: "Moxifloxacin: predicted new indication Hyperamylasemia (evidence level L5). In South Africa: 30 SAHPRA registrations (27 valid)"
---

# Moxifloxacin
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

## Moxifloxacin: Hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Moxifloxacin is a fluoroquinolone antibiotic, originally used for bacterial infections such as streptococcal infection, bacterial pneumonia and peritonitis.
The TxGNN model predicts it may be effective for **hyperamylasemia** (raised serum amylase), but **no clinical trials and no publications** currently support this prediction.
It is a computational signal only, and no plausible mechanism has been identified.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hyperamylasemia |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 27 of 30) |
| Number of SAHPRA Registrations | 30 (valid: 27) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for moxifloxacin: "Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5), label version 2026-11-06; accessed 2026-11-19.) Moxifloxacin belongs to the fluoroquinolone class, which inhibits bacterial DNA gyrase and topoisomerase IV. Its efficacy in bacterial respiratory, abdominal and plague infections is established.

For hyperamylasemia, **no mechanistic link could be identified**. Hyperamylasemia is a laboratory finding, usually caused by pancreatic, salivary gland or renal conditions. An antibacterial has no known role in lowering serum amylase. The high TxGNN score (rank 236 among all predictions) appears to be a model artefact, not a pharmacological signal.

The other predictions for this drug show the same pattern. Most also have no supporting data, and some point toward safety concerns instead. For example, fluoroquinolones carry a known risk of peripheral neuropathy and dysglycaemia.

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
| 34/20.1.1/0008 | Avelon Tabs 10S | tablet | Valid |
| 41/20.1.1/0777 | Ran-Moxifloxacin | tablet | Valid |
| 42/20.1.1/0142 | Litares | tablet | Valid |
| 42/20.1.1/0442 | Drl moxifloxacin | tablet | Valid |
| 42/20.1.1/0593 | Moxibay | tablet | Valid |

Showing 5 of 30 registrations (valid registrations first).

<!-- licenses:end -->

Both oral and intravenous routes are therefore available locally.

<!-- review:begin za-lic-20261105-moxifloxacin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient products. No combination products and no cancelled registrations were found. Both oral and intravenous routes are therefore available locally." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-moxifloxacin-1 -->

---

## Safety Considerations

- **Contraindications and risk conditions (TxGNN model (deep learning) output, not label text):** The drug is linked to the following conditions. These links come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
  - Cardiac: long QT syndrome (including familial), torsades de pointes, sudden cardiac arrest, heart conduction disease, myocardial ischaemia, coronary artery disease.
  - Neurological and neuromuscular: epilepsy, myasthenia gravis (including adult-onset), neuromuscular junction disease, peripheral neuropathy and other peripheral nervous system disease.
  - Tendon and joint: tendinitis, periarthritis, exostosis.
  - Hepatic: cirrhosis of the liver, drug-induced liver injury.
  - Gastrointestinal: *Clostridium difficile* colitis, perinatal necrotising enterocolitis.
  - Metabolic: potassium deficiency disease.
- **Drug interactions:** 100 interactions were identified. Those listed first are:
  - **Major:** hydrocortisone, dexamethasone, betamethasone, triamcinolone (corticosteroids, which raise tendon-injury risk), bupropion, and chlorpropamide.
  - **Moderate:** several antidiabetic agents (acarbose, metformin, pioglitazone, alogliptin, albiglutide, canagliflozin), famotidine, loperamide, acetylsalicylic acid, balsalazide, bisacodyl, and calcium and potassium salts. Fluoroquinolones can cause dysglycaemia, so combining them with antidiabetic drugs needs care.

Label warnings from the SAHPRA package insert were not available. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- Hyperamylasemia has a high model score but no trials, no literature and no plausible mechanism, so the evidence level is L5.
- The drug's known safety profile does not support exploring this use without a rationale.

**To proceed, the following is needed:**
- A credible mechanistic hypothesis linking moxifloxacin to amylase regulation, which is not currently available.
- The SAHPRA package insert (warnings, contraindications and approved indications), which should be obtained and reviewed before any safety screening.
- Detailed mechanism of action data from DrugBank.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient products. No combination products and no cancelled registrations were found" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

