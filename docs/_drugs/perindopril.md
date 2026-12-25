---
layout: default
title: Perindopril
parent: Model Prediction Only (L5)
nav_order: 366
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
monitor_inn: "PERINDOPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Perindopril: predicted new indication Malignant hypertensive renal disease (evidence level L5). In South Africa: 134 SAHPRA registrations (128 valid)"
---

# Perindopril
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

## Perindopril: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Perindopril is an ACE inhibitor originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**, but there are currently **0 clinical trials** and only **1 publication** (not directly relevant) supporting this direction. The prediction rests on model inference alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 (preclinical or mechanistic reasoning only; no relevant clinical studies) |
| South Africa Market Status | Marketed (valid licences: 128 of 134; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 134 (valid: 128, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for perindopril: "Perindopril erbumine is a pro-drug for perindoprilat, which inhibits ACE in human subjects and animals. The mechanism through which perindoprilat lowers blood pressure is believed to be primarily inhibition of ACE activity." ([DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef), label version 2024-03-13; accessed 2026-12-01.) Based on known pharmacology, perindopril is an ACE inhibitor. It blocks the renin-angiotensin-aldosterone system (RAAS), lowering blood pressure and reducing pressure within the kidney's filtering units (intraglomerular pressure). This is biologically plausible for hypertensive kidney injury.

Malignant hypertensive renal disease is a severe form of hypertension, which is already perindopril's established indication. The high TxGNN score (0.9977) largely reflects this closeness to the approved indication rather than independent evidence. The single publication retrieved (functional state of a solitary kidney after nephrectomy for renal cancer) does not study perindopril or malignant hypertensive nephropathy.

Other predictions in the list are weaker:
- **Malignant renovascular hypertension** (0.9977, L5): ACE inhibition is mechanistically relevant, but ACE inhibitors can precipitate acute renal failure in bilateral renal artery stenosis or stenosis of a solitary kidney. No trials or literature were found.
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (0.9975, L4): Animal studies in hypoxic rats (e.g. PMID 11282121 and PMID 10602319) give a preclinical signal. Most other retrieved papers are irrelevant keyword matches.
- **Pulmonary hypertension with unclear multifactorial mechanism** (0.9975, L5) and **Braddock syndrome** (0.9966, L5): no supporting evidence and no identifiable mechanistic link.

## Clinical Trial Evidence

Currently no related clinical trials registered for the top predicted indication. No SANCTR or PACTR entries were identified in the data compiled for this report.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36382821](https://pubmed.ncbi.nlm.nih.gov/36382821/) | 2022 | Other (not drug-specific) | Urologiia | Renal function of a solitary kidney after nephrectomy for renal cancer; does not address perindopril or malignant hypertensive nephropathy |

For the pulmonary hypertension prediction (rank 3), the most relevant item is preclinical:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11282121](https://pubmed.ncbi.nlm.nih.gov/11282121/) | 2001 | Animal study | Eur J Pharmacol | In hypoxic rats, amlodipine plus perindopril fully prevented pulmonary artery medial thickening, versus partial effect with amlodipine alone |
| [10602319](https://pubmed.ncbi.nlm.nih.gov/10602319/) | 1999 | Animal study | Br J Pharmacol | Perindopril reduced pulmonary artery pressure by 18% in hypoxic pulmonary hypertensive rats |

## South Africa Market Information

Perindopril is marketed in South Africa. Approved indication text is not available for any of the registrations. Essential Medicines List (EML) status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-perindopril-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Four further registrations are valid: Cosyrel 5/5 (film-coated tablet), Pearinda, Preterax 2mg/0.625mg, and Spec-perindopril plus 4mg/1.25mg (all tablets)." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-perindopril-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 34/7.1.3/0480 | Vectoryl | tablet | Valid |
| 36/7.1.3/0020 | Prexum | tablet | Valid |
| 36/7.1.3/0021 | Perdotor (was circator) | tablet | Valid |
| 37/7.1.3/0021 | Perindopril unicorn | tablet | Valid |
| 38/7.1.3/0116 | Vectoryl | tablet | Valid |

Showing 5 of 134 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-perindopril-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Perindopril the data hold 134 registrations, of which 128 are current and 6 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 101 |
| Dosage form | Fct | 22 |
| Dosage form | film-coated tablet | 1 |
| Pharmacological classification | 7.1.3 Other hypotensives | 74 |
| Formulation | Combination product | 82 |
| Formulation | Single-ingredient product | 46 |
| Registration holder | Servier Laboratories South Africa (Pty) Ltd | 69 |
| Registration holder | Pharma Dynamics (Pty) Ltd | 14 |
| Registration holder | LHC Pharmaceuticals (Pty) Ltd | 8 |
| Registration holder | Teva Pharmaceuticals (Pty) Ltd | 6 |
| Registration holder | Specpharm (Pty) Ltd | 5 |
| Registration holder | Other items: 9 | 23 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 128 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-perindopril-1 -->

## Safety Considerations

**Contraindication-related disease associations** (from a knowledge graph, not label text): kidney disease, liver disease, gallbladder disease, angioedema (including acquired, hereditary, and RAAS-blocker-induced forms), neutropenia, agranulocytosis, hypotensive disorder, connective tissue disease, bone disease, cartilage disease, renal artery obstruction, and pyoureter.

Two points deserve emphasis for the predicted indications:
- Renal artery obstruction and kidney disease appear on this list, which is directly relevant to renal and renovascular predictions.
- ACE-inhibitor angioedema can be life-threatening. Case reports describe late-onset airway angioedema with perindopril (PMID 37678466) and a case needing ECMO (PMID 40365500).

**Drug interactions** (100 recorded; examples):
- **Major:** potassium citrate, potassium bicarbonate (risk of hyperkalaemia)
- **Moderate:** metformin, alogliptin, canagliflozin, dapagliflozin, empagliflozin, saxagliptin, chlorpropamide, acetylsalicylic acid, hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide, morphine, bupropion, dronabinol, picosulfuric acid, polyethylene glycol with electrolytes

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high TxGNN score reflects proximity to the existing hypertension indication, not independent evidence. No relevant clinical trials exist, and the only retrieved publication does not address perindopril in this condition. Renal safety concerns (renal artery obstruction, kidney disease) add caution.

**To proceed, the following is needed:**
- SAHPRA Professional Information (PI) warnings, contraindications and approved indication text, which is currently a blocking gap for safety screening
- Detailed mechanism of action data (e.g. from DrugBank)
- Clinical studies or guideline evidence on ACE inhibitors in malignant hypertensive nephropathy
- A renal safety monitoring plan (renal function, potassium) for patients with severe hypertension and renal impairment
- Clarification of whether this is a distinct new indication or already covered within the approved hypertension indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Four further registrations are valid: Cosyrel 5/5 (film-coated tablet), Pearinda, Preterax 2mg/0.625mg, and Spec-perindopril plus 4mg/1.25mg" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef) |
| 2026-12-25 | Registration facts for South Africa (counted over 128 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

