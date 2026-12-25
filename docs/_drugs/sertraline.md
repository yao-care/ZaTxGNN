---
layout: default
title: Sertraline
parent: Model Prediction Only (L5)
nav_order: 416
drugbank_id: DB01104
evidence_level: L5
indication_count: 7
monitor_inn: "SERTRALINE"
predicted_indications: ["paranoid personality disorder", "schizotypal personality disorder", "histrionic personality disorder (disease)", "schizoid personality disorder", "benign paroxysmal torticollis of infancy", "dependent personality disorder", "narcissistic personality disorder"]
last_modified_at: 2026-11-24
description: "Sertraline: predicted new indication Paranoid personality disorder (evidence level L5). In South Africa: 36 SAHPRA registrations (32 valid)"
---

# Sertraline
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Sertraline: Paranoid personality disorder
{: .text-alpha }

## One-Sentence Summary

Sertraline is a selective serotonin reuptake inhibitor (SSRI) antidepressant marketed in South Africa.
The TxGNN model predicts it may be effective for **paranoid personality disorder**, but **no clinical trials** and **no publications that directly study this disease** were found; the available literature concerns other personality disorders and depression.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Paranoid personality disorder |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 32 of 36; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 36 (valid: 32, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sertraline: "Sertraline potentiates serotonergic activity in the central nervous system through inhibition of neuronal reuptake of serotonin (5-HT)." ([DailyMed: Zoloft (sertraline hydrochloride) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda754f6-d0f3-4dce-a17a-927d64f912f7), label version 2023-08-08; accessed 2026-11-19.) Sertraline is an SSRI, a class that increases serotonergic signalling. Serotonergic modulation may influence impulsivity, affective instability, irritability and comorbid depression or anxiety.

The link to paranoid personality disorder is indirect. The retrieved literature concerns borderline personality disorder and personality-disorder comorbidity in major depression, not paranoid personality disorder. Serotonergic effects on comorbid mood or anxiety symptoms do not establish efficacy for paranoid traits. The very high score (0.9993) is shared by several other personality disorders. This pattern suggests a class-level computational signal rather than disease-specific biology.

## Clinical Trial Evidence

Currently no related clinical trials registered.

<!-- review:begin za-lic-20261105-sertraline-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All four registrations are single-ingredient products and all are valid." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-sertraline-1 -->

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9817625](https://pubmed.ncbi.nlm.nih.gov/9817625/) | 1998 | RCT (secondary analysis) | Int Clin Psychopharmacol | 308 primary-care patients with major depression, treated with sertraline or citalopram for 24 weeks; examined personality-disorder comorbidity and the effect of treatment on personality-disorder diagnoses. Not specific to paranoid personality disorder. |
| [18848360](https://pubmed.ncbi.nlm.nih.gov/18848360/) | 2008 | Clinical trial | Psychiatry Res | Aripiprazole augmentation in 21 sertraline-resistant patients with borderline personality disorder; concerns a different personality disorder. |
| [36853245](https://pubmed.ncbi.nlm.nih.gov/36853245/) | 2023 | Review | JAMA | General review of borderline personality disorder; not specific to sertraline or paranoid personality disorder. |
| [11686052](https://pubmed.ncbi.nlm.nih.gov/11686052/) | 2001 | Review | L'Encephale | Psychiatric complications of alpha-interferon; low relevance. |

<!-- review:begin za-lt-20261225-sertraline-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Sertraline is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00693849](https://clinicaltrials.gov/study/NCT00693849) | International Study to Predict Optimised Treatment - in Depression | Phase 4 | Unknown | 2688 | Brain Health Lab | 2008-09 – 2019-12 |
| [NCT02497287](https://clinicaltrials.gov/study/NCT02497287) | A Long-term, Safety and Efficacy Study of Intranasal Esketamine in Treatment-resistant Depression | Phase 3 | Completed | 802 | Cape Town · Garsfontein · Pretoria | 2015-09-30 – 2017-10-28 |
| [NCT00351910](https://clinicaltrials.gov/study/NCT00351910) | Efficacy of Seroquel SR in Combination With an Antidepressant in Treatment of Major Depressive Disorder | Phase 3 | Completed | 494 | Research Site | 2006-05 – 2007-04 |
| [NCT02422186](https://clinicaltrials.gov/study/NCT02422186) | A Study to Evaluate the Efficacy, Safety, and Tolerability of Intranasal Esketamine Plus an Oral Antidepressant in Elderly Participants With Treatment… | Phase 3 | Completed | 139 | Cape Town · Garsfontein · Pretoria | 2015-08-20 – 2017-08-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-sertraline-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 32/1.2/0381 | Zoloft | tablet | Valid |
| 36/1.2/0272 | Serlife | tablet | Valid |
| 36/1.2/0273 | Serlife | tablet | Valid |
| 36/1.2/0274 | Tralidep | tablet | Valid |
| 36/1.2/0275 | Tralidep | tablet | Valid |

Showing 5 of 36 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-sertraline-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Sertraline the data hold 36 registrations, of which 32 are current and 4 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 31 |
| Dosage form | Fct | 1 |
| Pharmacological classification | 1.2 Psychoanaleptics (antidepressants) | 29 |
| Formulation | Single-ingredient product | 32 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 4 |
| Registration holder | MERCK GENERICS RSA (PTY) LTD | 4 |
| Registration holder | Ranbaxy (SA) (Pty) Ltd | 2 |
| Registration holder | Arya Pharma (Pty) Ltd | 2 |
| Registration holder | Cipla Medpro (Pty) Ltd | 2 |
| Registration holder | Other items: 9 | 15 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 32 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-sertraline-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 interacting drugs in total. Major-level interactions include bupropion, lorcaserin, diethylpropion, dolasetron, eliglustat, palonosetron and phentermine. Moderate-level interactions include famotidine, loperamide, morphine, acetylsalicylic acid, clarithromycin, and the sulfonylureas chlorpropamide and glimepiride, as well as insulin aspart.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial and no publication directly studies sertraline in paranoid personality disorder. The prediction rests on a computational score that is identical across several personality disorders, so the evidence level is L5.

**To proceed, the following is needed:**
- Studies that directly assess sertraline in paranoid personality disorder
- Detailed mechanism-of-action data
- Review of the SAHPRA Professional Information for warnings and contraindications
- A safety review of the major drug interactions, especially with other serotonergic agents

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All four registrations are single-ingredient products and all are valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zoloft (sertraline hydrochloride) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda754f6-d0f3-4dce-a17a-927d64f912f7) |
| 2026-12-25 | Registration facts for South Africa (counted over 32 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

