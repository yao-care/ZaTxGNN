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

<!-- review:begin za-lt-20261225-moxifloxacin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Moxifloxacin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00656747](https://clinicaltrials.gov/study/NCT00656747) | Moxifloxacin Versus Amoxicillin Clavulanic Acid in Treatment of Acute Exacerbation of Chronic Bronchitis | Phase 4 | Completed | 1372 | Port Elizabeth · Bloemfontein · Benoni and 9 more | 2008-03 – 2010-12 |
| [NCT02410772](https://clinicaltrials.gov/study/NCT02410772) | TBTC Study 31: Rifapentine-containing Tuberculosis Treatment Shortening Regimens | Phase 3 | Completed | 2516 | TBTC Site 10/ ACTG Site 31718 TASK Applied Science · TBTC Site 09/ ACTG Site 31792 University of Cape Town Lung Institute (Pty) Ltd · TBTC Site 34 Wits Health Consortium Perinatal HIV Research Unit (PHRU) and 5 more | 2016-01-25 – 2021-05 |
| [NCT00864383](https://clinicaltrials.gov/study/NCT00864383) | Controlled Comparison of Two Moxifloxacin Containing Treatment Shortening Regimens in Pulmonary Tuberculosis | Phase 3 | Completed | 1931 | Madibeng centre for Research, 40 Pienaar Street, · Clinical HIV Research Unit (CHRU) · Centre for TB Research and Innovation, University of Cape Town Lung Institute and 2 more | 2008-01 – 2014-02 |
| [NCT00473460](https://clinicaltrials.gov/study/NCT00473460) | Intermittent Moxifloxacin Therapy For The Prevention Of Acute Exacerbations In Patients With Chronic Bronchitis | Phase 3 | Completed | 1404 | Bloemfontein · Johannesburg · Pretoria and 3 more | 2004-10 – 2007-01 |
| [NCT01968733](https://clinicaltrials.gov/study/NCT01968733) | Efficacy and Safety Study of Intravenous to Oral Solithromycin (CEM-101) Compared to Intravenous to Oral Moxifloxacin in Treatment of Patients With Co… | Phase 3 | Completed | 863 | Benoni · Johannesburg · Krugersdorp and 4 more | 2013-11 – 2015-09 |
| [NCT01756339](https://clinicaltrials.gov/study/NCT01756339) | Efficacy and Safety Study of Oral Solithromycin (CEM-101) Compared to Oral Moxifloxacin in Treatment of Patients With Community-Acquired Bacterial Pne… | Phase 3 | Completed | 860 | Thabazimbi · Halfway House · Middelburg and 9 more | 2012-12 – 2014-10 |
| [NCT02679573](https://clinicaltrials.gov/study/NCT02679573) | Study to Compare Delafloxacin to Moxifloxacin for the Treatment of Adults With Community-acquired Bacterial Pneumonia | Phase 3 | Completed | 860 | Melinta 306 Study Site | 2016-12-14 – 2018-08-07 |
| [NCT06253715](https://clinicaltrials.gov/study/NCT06253715) | Shortened Regimen for Drug-susceptible TB in Children | Phase 3 | Recruiting | 860 | Africa Health Research Institute (AHRI) | 2025-01-15 – 2027-09-30 |
| [NCT00402727](https://clinicaltrials.gov/study/NCT00402727) | Comparison of Sequential IV/PO Moxifloxacin With IV Piperacillin/Tazobactam Followed by PO Amoxicillin/Clavulanic Acid in Patients With a Complicated… | Phase 3 | Completed | 813 | Johannesburg · Pretoria · Cape Town and 1 more | 2006-09 – 2008-06 |
| [NCT00492726](https://clinicaltrials.gov/study/NCT00492726) | Therapy of Complicated Intra-Abdominal Infections With Moxifloxacin or Ertapenem | Phase 3 | Completed | 804 | Cape Town · Pretoria · Somerset West | 2006-07 – 2009-02 |
| [NCT02531438](https://clinicaltrials.gov/study/NCT02531438) | Omadacycline vs Moxifloxacin for the Treatment of CABP (EudraCT #2013-004071-13) | Phase 3 | Completed | 774 | Site 241 · Site 436 · Site 242 and 3 more | 2015-11 – 2017-03-10 |
| [NCT02754765](https://clinicaltrials.gov/study/NCT02754765) | Evaluating Newly Approved Drugs for Multidrug-resistant TB | Phase 3 | Completed | 754 | Medecins Sans Frontieres Belgium | 2016-12 – 2023-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 41 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-moxifloxacin-1 -->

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

<!-- review:begin za-lf-20261225-moxifloxacin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Moxifloxacin the data hold 30 registrations, of which 27 are current and 3 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 14 |
| Dosage form | drops | 4 |
| Dosage form | infusion | 4 |
| Dosage form | Fct | 2 |
| Dosage form | solution | 2 |
| Pharmacological classification | 20.1.1 Broad and medium spectrum antibiotics | 14 |
| Pharmacological classification | 15.1 Ophthalmic preparations with antibiotics and/or sulphonamides | 1 |
| Formulation | Single-ingredient product | 19 |
| Formulation | Combination product | 8 |
| Registration holder | Bayer (Pty) Ltd û Isando | 6 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 3 |
| Registration holder | Dr ReddyÆs Laboratories (Pty) Ltd | 2 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 2 |
| Registration holder | Pharma Dynamics (Pty) Ltd | 2 |
| Registration holder | Other items: 12 | 12 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 27 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-moxifloxacin-1 -->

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
| 2026-12-25 | Registration facts for South Africa (counted over 27 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

