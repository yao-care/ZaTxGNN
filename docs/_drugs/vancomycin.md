---
layout: default
title: Vancomycin
parent: Model Prediction Only (L5)
nav_order: 469
drugbank_id: DB00512
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Vancomycin: predicted new indication Diffuse scleroderma (evidence level L5). Approved use: Clostridium difficile colitis, staphylococcal infections, endocarditis"
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
---

# Vancomycin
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

## Vancomycin: From Clostridium difficile Colitis to Diffuse Scleroderma
{: .text-alpha }

## One-Sentence Summary

Vancomycin is a glycopeptide antibiotic, originally used for Gram-positive infections such as *Clostridium difficile* colitis, staphylococcal infections and endocarditis.
The TxGNN model predicts it may be effective for **diffuse scleroderma**, but **no clinical trials** and only **1 unrelated case report** support this direction. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Clostridium difficile colitis, staphylococcal infections, endocarditis (SAHPRA licence indication text is not available) |
| Predicted New Indication | Diffuse scleroderma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 24 of 30; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 30 (valid: 24, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for vancomycin: "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), label version 2026-08-19; accessed 2026-11-19.) From general pharmacology, vancomycin inhibits cell wall synthesis in Gram-positive bacteria, and its efficacy in Gram-positive infections is well established.

Diffuse scleroderma (systemic sclerosis) is an autoimmune fibrotic disease, not a bacterial infection. There is no plausible mechanistic link between a cell wall–inhibiting antibiotic and this condition. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The only retrieved paper describes an erythroderma and sepsis case and does not address scleroderma treatment.

**Other predictions reviewed**

| Predicted Indication | TxGNN Score | Evidence Level | Assessment |
|------|------|------|------|
| Streptococcal pneumonia | 0.9960 | L4 | The only mechanistically plausible prediction. Vancomycin is already used for penicillin-resistant pneumococcal infections. This extends existing use and is not novel repurposing. Support is indirect (older reviews, no registered trials). |
| Paratyphoid fever, salmonellosis, typhoid fever | 99.75–0.9985 | L5 | Gram-negative organisms. The outer membrane blocks vancomycin, so no intrinsic activity is expected. |
| Congenital analbuminemia, polyclonal hyperviscosity syndrome, hyperamylasemia, blood group incompatibility, premalignant haematological disease | 99.54–0.9979 | L5 | No mechanistic rationale and no supporting evidence. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | Case report | The American Journal of Case Reports | Erythroderma with sepsis and eosinophilia in a 56-year-old man. It does not address scleroderma or vancomycin efficacy. |

<!-- review:begin za-lt-20261225-vancomycin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Vancomycin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00084266](https://clinicaltrials.gov/study/NCT00084266) | Nosocomial Pneumonia With Suspected Or Proven Methicillin-Resistant Staphylococcus Aureus (MRSA) | Phase 4 | Completed | 1225 | Pfizer Investigational Site | 2004-10 – 2010-03 |
| [NCT00087490](https://clinicaltrials.gov/study/NCT00087490) | Skin Structure Infections With Suspected or Proven Methicillin-Resistant Staphylococcus Aureus (MRSA) | Phase 4 | Completed | 1077 | Pfizer Investigational Site | 2004-10 – 2007-07 |
| [NCT01499277](https://clinicaltrials.gov/study/NCT01499277) | Evaluation of Ceftaroline Fosamil Versus Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections | Phase 3 | Completed | 802 | Research Site | 2012-05 – 2015-01 |
| [NCT01431339](https://clinicaltrials.gov/study/NCT01431339) | Efficacy and Safety of Dalbavancin for the Treatment of Acute Bacterial Skin and Skin Structure Infections | Phase 3 | Completed | 739 | Durata Study Site · Durata Clinical Site | 2011-07 – 2012-12 |
| [NCT02814916](https://clinicaltrials.gov/study/NCT02814916) | Dalbavancin for the Treatment of Acute Bacterial Skin and Skin Structure Infections in Children, Known or Suspected to be Caused by Susceptible Gram-p… | Phase 3 | Completed | 199 | Peermed Clinical Trial Centre /ID# 235514 · Mzansi Ethical Research Center /ID# 236480 | 2017-03-30 – 2024-01-01 |
| [NCT01400867](https://clinicaltrials.gov/study/NCT01400867) | Safety and Efficacy Study of Ceftaroline Versus a Comparator in Pediatric Subjects With Complicated Skin Infections | Phase 2/3 | Completed | 163 | Investigational Site - Cape Town 1 · Investigational Site - Cape Town 2 · Investigational Site - Cape Town 3 and 1 more | 2011-12 – 2014-07 |
| [NCT02202135](https://clinicaltrials.gov/study/NCT02202135) | Evaluation of Ceftaroline Fosamil vs Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections. | Phase 3 | Terminated | 4 | Research site | 2014-06 – 2015-01 |
| [NCT03723551](https://clinicaltrials.gov/study/NCT03723551) | Study to Assess Safety, Tolerability and Efficacy of Afabicin in The Treatment of Participants With Bone or Joint Infection Due to Staphylococcus | Phase 2 | Terminated | 67 | Worthwhile Clinical Trials, Lakeview Hospital · Clinical Research Unit, University of Pretoria · Global Clinical Trials (Pty) Ltd | 2019-02-20 – 2025-04-23 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 8 trials found, 8 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-vancomycin-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/20.1.1/0675 | Vancomycin- Faulding 1G | injection | Valid |
| 42/20.1.1/0971 | Gulf vancomycin powder for injection 10m | injection | Valid |
| 42/20.1.1/0972 | Gulf vancomycin powder for injection 20 | injection | Valid |
| 53/20.1.1/0584 | Comavyn 125 | capsule | Valid (status not confirmed by SAHPRA) |
| 54/20.1.1/0295 | Cytovan 1G Iv | infusion | Valid |

Showing 5 of 30 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-vancomycin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 3 registrations are valid single-ingredient products. Essential Medicines List (EML) status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-vancomycin-1 -->

<!-- review:begin za-lf-20261225-vancomycin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Vancomycin the data hold 30 registrations, of which 24 are current and 6 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | vial | 12 |
| Dosage form | injection | 10 |
| Dosage form | capsule | 1 |
| Dosage form | infusion | 1 |
| Pharmacological classification | 20.1.1 Broad and medium spectrum antibiotics | 16 |
| Formulation | Single-ingredient product | 21 |
| Formulation | Combination product | 3 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 6 |
| Registration holder | Pfizer Laboratories (Pty) Ltd | 4 |
| Registration holder | Gulf Drug Company (Pty) Ltd | 2 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 2 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Other items: 3 | 6 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 24 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-vancomycin-1 -->

## Safety Considerations

**Contraindication-related diseases (from the knowledge graph, not label text):** kidney disease, pyoureter, neutropenia, agranulocytosis, hearing disorder, auditory system disease.

**Drug Interactions** (100 interactions identified; 20 shown in the data compiled for this report):
- **Major:** human immunoglobulin G (intravenous), human botulinum neurotoxin A/B immune globulin, live *Vibrio cholerae* CVD 103-HgR vaccine.
- **Moderate (examples):**
  - Nephrotoxic or ototoxic agents: amphotericin B (including the lipid complex), amikacin, capreomycin, carboplatin, bacitracin.
  - NSAIDs: ketorolac, ibuprofen, diclofenac, celecoxib.
  - Others: metformin, estradiol, ethinylestradiol, mesalazine, balsalazide, ibandronate, cholestyramine.

SAHPRA package insert warnings and contraindications were not available. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN prediction for diffuse scleroderma has no mechanistic basis, no clinical trials and no relevant literature (Evidence Level L5). Pursuing it is not justified. Among the other predictions, only streptococcal pneumonia is plausible, and it is an extension of established use rather than a new indication.

**To proceed, the following is needed:**
- SAHPRA package insert (warnings, contraindications and approved indications) to complete safety screening
- Mechanism of action data from DrugBank
- If any direction is pursued, streptococcal pneumonia (resistant organisms) is the only candidate. It would need a targeted literature review and a check against local antimicrobial stewardship guidance.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 3 registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-25 | Registration facts for South Africa (counted over 24 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 8 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

