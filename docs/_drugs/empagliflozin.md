---
layout: default
title: Empagliflozin
parent: Model Prediction Only (L5)
nav_order: 210
evidence_level: L5
indication_count: 3
monitor_inn: "EMPAGLIFLOZIN"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia"]
last_modified_at: 2026-11-24
description: "Empagliflozin: predicted new indication Classic stiff person syndrome (evidence level L5). Approved use: Type 2 diabetes mellitus"
---

# Empagliflozin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Empagliflozin: From Type 2 Diabetes Mellitus to Classic Stiff Person Syndrome
{: .text-alpha }

## One-Sentence Summary

Empagliflozin is an SGLT2 inhibitor, recorded in the knowledge graph for type 2 diabetes mellitus. The TxGNN model predicts it may be effective for **classic stiff person syndrome**, but **no clinical trials and no publications** were found in the data compiled for this report. The prediction rests on the computational score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus (relation recorded in the knowledge graph; the local licence records contain no indication text) |
| Predicted New Indication | Classic stiff person syndrome |
| TxGNN Prediction Score | 0.9906 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 36 of 36) |
| Number of SAHPRA Registrations | 36 (valid: 36) |
| Recommended Decision | Hold |

Two other predictions have identical evidence status (no trials, no literature, L5, Hold):
- **Focal stiff limb syndrome**: score 0.9906
- **Opsismodysplasia**: score 0.9903

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for empagliflozin: "Empagliflozin is an inhibitor of SGLT2, the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion." ([DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565), label version 2026-11-10; accessed 2026-11-19.) Empagliflozin is generally known as an SGLT2 inhibitor that lowers blood glucose by increasing urinary glucose excretion. This is background knowledge, not something verified in the data compiled here.

Stiff person syndrome is an autoimmune neurological disorder, typically linked to anti-GAD65 antibodies and impaired GABAergic signalling. SGLT2 inhibition does not target these pathways. The only conceivable link is indirect, through the overlap of diabetes and autoimmunity, and this is speculative. No mechanistic link is supported by the data.

The score for focal stiff limb syndrome is identical to that of classic stiff person syndrome. This suggests both scores come from the shared disease-ontology neighbourhood rather than from independent evidence.

For opsismodysplasia, a rare skeletal dysplasia caused by INPPL1 (SHIP2) mutations, there is a speculative connection to insulin/PI3K signalling. Empagliflozin has no established action on SHIP2 or skeletal development. SGLT2 inhibitors also raise a theoretical concern for bone and mineral metabolism in growing children.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin za-lt-20261225-empagliflozin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Empagliflozin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Wits Health Consortium | 2020-03-19 – 2038-09-30 |
| [NCT07064473](https://clinicaltrials.gov/study/NCT07064473) | EASi-PROTKT™ - A Study to Test Vicadrostat (BI 690517) Taken Together With Empagliflozin in People With Type 2 Diabetes, High Blood Pressure, and Card… | Phase 3 | Recruiting | 11800 | Lakeview Hospital · Iatros International · TREAD Research and 23 more | 2025-07-22 – 2029-12-21 |
| [NCT01131676](https://clinicaltrials.gov/study/NCT01131676) | BI 10773 (Empagliflozin) Cardiovascular Outcome Event Trial in Type 2 Diabetes Mellitus Patients (EMPA-REG OUTCOME). | Phase 3 | Completed | 7064 | 1245.25.76007 Boehringer Ingelheim Investigational Site · 1245.25.76002 Boehringer Ingelheim Investigational Site · 1245.25.76009 Boehringer Ingelheim Investigational Site and 18 more | 2010-07 – 2015-04 |
| [NCT06424288](https://clinicaltrials.gov/study/NCT06424288) | A Study to Test Whether Vicadrostat in Combination With Empagliflozin Helps People With Heart Failure | Phase 3 | Recruiting | 6712 | Iatros International · Josha Research Centre · TREAD Research and 5 more | 2024-06-17 – 2028-05-22 |
| [NCT03057951](https://clinicaltrials.gov/study/NCT03057951) | EMPagliflozin outcomE tRial in Patients With chrOnic heaRt Failure With Preserved Ejection Fraction (EMPEROR-Preserved) | Phase 3 | Completed | 5988 | Cardiology Clinical Research · Iatros International · Universitas Hospital Cardiology Research and 10 more | 2017-03-02 – 2021-04-26 |
| [NCT01167881](https://clinicaltrials.gov/study/NCT01167881) | Efficacy and Safety of Empagliflozin (BI 10773) With Metformin in Patients With Type 2 Diabetes | Phase 3 | Completed | 1549 | 1245.28.76019 Boehringer Ingelheim Investigational Site · 1245.28.76018 Boehringer Ingelheim Investigational Site · 1245.28.76016 Boehringer Ingelheim Investigational Site and 7 more | 2010-08 – 2015-08 |
| [NCT02580591](https://clinicaltrials.gov/study/NCT02580591) | Empagliflozin as Adjunctive to Insulin Therapy Over 26 Weeks in Patients With T1DM (EASE-3) | Phase 3 | Completed | 977 | LCS Clinical Research Unit · TREAD Research · Dr Hilton Kaplan and 3 more | 2015-12-22 – 2017-09-20 |
| [NCT01164501](https://clinicaltrials.gov/study/NCT01164501) | Efficacy and Safety of Empagliflozin (BI 10773) in Patients With Type 2 Diabetes and Renal Impairment | Phase 3 | Completed | 741 | 1245.36.76021 Boehringer Ingelheim Investigational Site · 1245.36.76020 Boehringer Ingelheim Investigational Site · 1245.36.76022 Boehringer Ingelheim Investigational Site | 2010-07 – 2012-07 |
| [NCT01649297](https://clinicaltrials.gov/study/NCT01649297) | A 16 Weeks Study on Efficacy and Safety of Two Doses of Empagliflozin (BI 10773) (Once Daily Versus Twice Daily) in Patients With Type 2 Diabetes Mell… | Phase 2 | Completed | 983 | 1276.10.27004 Boehringer Ingelheim Investigational Site · 1276.10.27003 Boehringer Ingelheim Investigational Site · 1276.10.27006 Boehringer Ingelheim Investigational Site and 3 more | 2012-10 – 2013-12 |
| [NCT05182840](https://clinicaltrials.gov/study/NCT05182840) | A Study to Test Whether Different Doses of BI 690517 Alone or in Combination With Empagliflozin Improve Kidney Function in People With Chronic Kidney… | Phase 2 | Completed | 714 | Iatros International · Synexus Helderberg Clinical Research Centre · TREAD Research and 5 more | 2022-01-11 – 2023-07-10 |
| [NCT03152552](https://clinicaltrials.gov/study/NCT03152552) | A Dose Finding Study to Assess the Effect of LIK066 Compared to Placebo or Empagliflozin in Patients With Type 2 Diabetes Mellitus and Heart Failure | Phase 2 | Terminated | 125 | Novartis Investigative Site | 2017-07-25 – 2018-06-06 |
| [NCT02121483](https://clinicaltrials.gov/study/NCT02121483) | Pharmacokinetic Single Dose Trial of Empagliflozin in Children and Adolescents With Type 2 Diabetes Mellitus | Phase 1 | Completed | 27 | 1245.87.27003 Boehringer Ingelheim Investigational Site · 1245.87.27002 Boehringer Ingelheim Investigational Site | 2014-06 – 2016-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 12 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-empagliflozin-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 48/21.2/0411 | Jardiance | tablet | Valid |
| 48/21.2/1380 | Jardiance | tablet | Valid |
| 56/21.2/0280 | Stenit 10 | Fct | Valid |
| 56/21.2/0281 | Stenit 25 | Fct | Valid |
| 56/21.2/0700 | Empagliflozin 10 Unicorn | Fct | Valid |

Showing 5 of 36 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-empagliflozin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Essential Medicines List (EML) inclusion status is not available in the data compiled for this report. All three registrations are valid and oral tablets. The Synjardy registration is listed in the records as a single-ingredient entry, but the product name suggests a fixed-dose combination. It should therefore not be used to describe empagliflozin alone." Removed: it described the products as single-ingredient or combination products in a way that did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-empagliflozin-1 -->

<!-- review:begin za-lf-20261225-empagliflozin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Empagliflozin the data hold 36 registrations, of which 36 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 29 |
| Dosage form | Fct | 4 |
| Dosage form | tablaet | 1 |
| Pharmacological classification | 21.2 Oral hypoglycaemics | 4 |
| Pharmacological classification | 20.2 Other than antibiotics | 2 |
| Formulation | Single-ingredient product | 30 |
| Formulation | Combination product | 6 |
| Registration holder | Ingelheim Pharmaceuticals (Pty) Ltd û Ferndale | 10 |
| Registration holder | Zydus Healthcare (Pty) Ltd | 4 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 4 |
| Registration holder | Cipla Medpro (Pty) Ltd | 2 |
| Registration holder | Unicorn Pharmaceuticals (Pty) Ltd | 2 |
| Registration holder | Other items: 7 | 14 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 36 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-empagliflozin-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 records, and 20 are shown in the data compiled. Most are rated Moderate, and a few are Minor. Examples of Moderate interactions:
  - Sympathomimetics and bronchodilators: phenylephrine, pseudoephedrine, epinephrine, salbutamol, formoterol
  - Cardiovascular and diuretic agents: acebutolol, nifedipine, fosinopril, furosemide, acetazolamide
  - Hormones and corticosteroids: ethinylestradiol, hydrocortisone
  - Others: ethanol, fosamprenavir, fosphenytoin, fostamatinib, fostemsavir, gemifloxacin
- **Minor interactions**: topical hydrocortisone and topical alclometasone.

Warning and contraindication text from the SAHPRA-approved Professional Information (PI) was not available. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a computational score. There are no clinical trials, no publications and no plausible mechanistic link. The same holds for the two other predicted diseases.

**To proceed, the following is needed:**
- Retrieve the SAHPRA Professional Information (indications, warnings, contraindications), which is currently a blocking gap for safety screening
- Obtain mechanism of action data
- Run a systematic literature and trial registry search (including SANCTR and PACTR) for empagliflozin in stiff person spectrum disorders
- Test the mechanistic hypothesis preclinically before any clinical consideration
- For opsismodysplasia, assess paediatric bone and mineral safety separately

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are valid and oral tablets. The Synjardy registration is listed in the records as a single-ingredient entry, but the" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565) |
| 2026-12-25 | Registration facts for South Africa (counted over 36 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

