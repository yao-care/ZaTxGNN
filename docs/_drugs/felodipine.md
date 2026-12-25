---
layout: default
title: Felodipine
parent: Model Prediction Only (L5)
nav_order: 223
evidence_level: L5
indication_count: 5
monitor_inn: "FELODIPINE"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-11-24
description: "Felodipine: predicted new indication Pulmonary hypertension with unclear multifactorial mechanism (evidence level L5). Approved use: Hypertension / hypertensive disorder"
---

# Felodipine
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

## Felodipine: From Hypertension to Pulmonary Hypertension with Unclear Multifactorial Mechanism
{: .text-alpha }

## One-Sentence Summary

Felodipine is a calcium channel blocker whose known use, as recorded in the knowledge graph, is hypertension.
The TxGNN model predicts it may be useful for **pulmonary hypertension with unclear multifactorial mechanism**,
but **no clinical trials and no publications** directly support this prediction, so the evidence rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension / hypertensive disorder (relation recorded in the knowledge graph; the local registration contains no indication text) |
| Predicted New Indication | Pulmonary hypertension with unclear multifactorial mechanism |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 2 of 11) |
| Number of SAHPRA Registrations | 11 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for felodipine: "Felodipine is a member of the dihydropyridine class of calcium channel antagonists (calcium channel blockers). It reversibly competes with nitrendipine and/or other calcium channel blockers for dihydropyridine binding sites, blocks voltage-dependent Ca ++ currents in vascular smooth muscle and cultured rabbit atrial cells, and blocks potassium-induced contracture of the rat portal vein." ([DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115), label version 2024-08-07; accessed 2026-11-19.) Felodipine belongs to the dihydropyridine class of L-type calcium channel blockers, which relax vascular smooth muscle and lower vascular resistance. This is the basis of its use in hypertension.

In theory, the same vasodilation could extend to the pulmonary circulation. However, calcium channel blockers help only a small vasoreactive subset of patients with pulmonary arterial hypertension, and the predicted condition here is poorly defined. The high score (0.9991) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

### Other predictions reviewed

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|
| Pulmonary hypertension owing to lung disease and/or hypoxia | 0.9991 | L5 | Eight preclinical papers (rat, dog and human ex vivo tissue) on hypoxia or anoxia. None studies pulmonary hypertension itself. Vasodilators may worsen ventilation-perfusion matching in lung disease. |
| Malignant hypertensive renal disease | 0.9990 | L5 | No trials or literature. It is largely an extension of the existing hypertension use. |
| Braddock syndrome | 0.9988 | L5 | No clear mechanistic rationale and no studies. |
| Chronic pulmonary heart disease | 0.9919 | L5 | Three older haemodynamic studies or reviews, none of which directly studies chronic pulmonary heart disease as a clinical outcome (see below). |

For chronic pulmonary heart disease, a 1988 study in 11 patients with severe COPD found that felodipine infusion reduced pulmonary vascular resistance by 18% and improved ventricular ejection fractions. This is a short haemodynamic observation in a related condition (COPD), not a study of cor pulmonale outcomes, so the evidence level stays at L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature directly addresses the top predicted indication. The nearest publications are listed below for context. They concern related conditions or mechanisms only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2838319](https://pubmed.ncbi.nlm.nih.gov/2838319/) | 1988 | Clinical haemodynamic study | Eur Respir J | In 11 patients with severe COPD, felodipine infusion lowered pulmonary vascular resistance by 18% and systemic vascular resistance by 33%, and raised cardiac output |
| [2487551](https://pubmed.ncbi.nlm.nih.gov/2487551/) | 1989 | Clinical haemodynamic study | Cardiovasc Drugs Ther | Acute haemodynamic and regional blood flow effects of felodipine in severe congestive heart failure |
| [3154329](https://pubmed.ncbi.nlm.nih.gov/3154329/) | 1988 | Review | Cardiovasc Drugs Ther | Calcium antagonists in hypertension and supraventricular arrhythmias |
| [8584414](https://pubmed.ncbi.nlm.nih.gov/8584414/) | 1995 | Preclinical (rat renal tubules) | Pflugers Arch | Felodipine protected against hypoxic injury through a calcium-independent mechanism |
| [9431863](https://pubmed.ncbi.nlm.nih.gov/9431863/) | 1997 | Preclinical (human atrial muscle, ex vivo) | Int J Cardiol | Felodipine pretreatment protected against hypoxia-reoxygenation dysfunction |
| [3961832](https://pubmed.ncbi.nlm.nih.gov/3961832/) | 1986 | Preclinical (rat) | Stroke | Dihydropyridines depressed the anoxia-induced rise in cerebral blood flow |

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 35/7.1/0231 | Felodipine 10 kiara (was felodipine-hexa | Srt | Valid |
| 36/7.1/0302 | Felodipine 5 kiara (was felodipine-hexal | Srt | Valid |
| 29/7.1/0662 | Plendil 2,5Mg | Srt | Cancelled |
| Y/7.1/294 | Plendil 5Mg | Srt | Cancelled |
| Y/7.1/295 | Plendil 10Mg | Srt | Cancelled |

Showing 5 of 11 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not stated in the data compiled.

<!-- review:begin za-lic-20261105-felodipine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "This single registration is valid, but it is a combination-type product name (2.5 mg/2.5 mg) listed as a single-ingredient record. It should not be used to describe how felodipine alone is approved. Essential Medicines List status is not stated in the data compiled." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-felodipine-1 -->

<!-- review:begin za-lf-20261225-felodipine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Felodipine the data hold 11 registrations, of which 2 are current and 9 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | Srt | 2 |
| Pharmacological classification | 7.1 Vasodilators, hypotensive medicines | 2 |
| Formulation | Single-ingredient product | 2 |
| Registration holder | Kiara Health (Pty) Ltd | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 2 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-felodipine-1 -->

## Safety Considerations

No approved label warnings or contraindications are available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

- **Knowledge-graph contraindication relations** (not label text; verify against the PI): kidney disease, liver disease, gallbladder disease, angioedema (including hereditary and ACE/RAAS-blocker-induced forms), neutropenia and agranulocytosis, aortic stenosis, hypotensive disorder, hypertrophic cardiomyopathy, renal artery obstruction, myocardial infarction, coronary artery disease and atherosclerosis, among others.
- **Drug interactions** (100 recorded; examples from DDInter):
  - Major: dolasetron.
  - Moderate: clarithromycin, cimetidine, aprepitant, bupropion, systemic corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), morphine, acetylsalicylic acid, magnesium sulfate, and SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin).
- **Disease-specific concern:** in hypoxic lung disease, vasodilators can worsen ventilation-perfusion matching.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No clinical trial or publication studies pulmonary hypertension of unclear multifactorial mechanism, so the evidence level is L5. Calcium channel blockers benefit only a small vasoreactive subset of patients, and safety data from the label are missing.

**To proceed, the following is needed:**
- The SAHPRA Professional Information (warnings, contraindications, approved indication), as the registered product is a combination-type listing
- Mechanism of action data
- A clearer definition of the target pulmonary hypertension subgroup, such as vasoreactive pulmonary arterial hypertension
- Controlled clinical evidence in pulmonary hypertension, including haemodynamic safety in patients with hypoxic lung disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "This single registration is valid, but it is a combination-type product name (2.5 mg/2.5 mg) listed as a single-ingredient record. It should" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115) |
| 2026-12-25 | Registration facts for South Africa (counted over 2 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

