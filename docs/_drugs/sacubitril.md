---
layout: default
title: Sacubitril
parent: Model Prediction Only (L5)
nav_order: 410
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Sacubitril: predicted new indication Brain small vessel disease 1 with or without ocular anomalies (evidence level L5). Approved use: Not available"
monitor_inn: "Sacubitril"
predicted_indications: ["brain small vessel disease 1 with or without ocular anomalies", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "diabetic nephropathy", "rheumatoid arthritis", "hemoglobinopathy"]
---

# Sacubitril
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

## Sacubitril: From an Unspecified Original Indication to brain small vessel disease 1 with or without ocular anomalies (Top TxGNN Prediction)
{: .text-alpha }

## One-Sentence Summary

Sacubitril is a neprilysin inhibitor that is registered in South Africa as fixed-dose combination tablets with valsartan, but the data compiled for this report contain no approved indication text for it.
The TxGNN model's top-ranked prediction is **brain small vessel disease 1 with or without ocular anomalies**, supported by **0 clinical trials** and **1 publication**, and that publication does not address this disease.
The best-supported prediction in the data is **diabetic nephropathy** (rank 3), with **1 clinical trial** and **15 publications**. It is covered in detail below as a more informative alternative.

<!-- review:begin za-lic-20261124b-sacubitril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "that is registered in South Africa as a single-ingredient tablet," Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-sacubitril-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (the SAHPRA registration data contain no approved indication text) |
| Predicted New Indication | Brain small vessel disease 1 with or without ocular anomalies (rank 1) |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 29 of 32) |
| Number of SAHPRA Registrations | 32 (valid: 29) |
| Recommended Decision | Hold |

**Other predictions in the data (top 10 by TxGNN score):**

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|---|---|---|---|---|
| 1 | Brain small vessel disease 1 with or without ocular anomalies | 0.9958 | L5 | Hold |
| 2 | Autosomal dominant familial haematuria-retinal arteriolar tortuosity-contractures syndrome | 0.9957 | L5 | Hold |
| 3 | Diabetic nephropathy | 0.9950 | L3 | Research question |
| 4 | Rheumatoid arthritis | 0.9935 | L5 | Hold |
| 5 | Haemoglobinopathy | 0.9918 | L5 | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sacubitril and valsartan (a combination product containing sacubitril): "Sacubitril and valsartan contains a neprilysin inhibitor, sacubitril, and an angiotensin receptor blocker, valsartan. Sacubitril and valsartan inhibits neprilysin (neutral endopeptidase; NEP) via LBQ657, the active metabolite of the prodrug sacubitril, and blocks the angiotensin II type-1 (AT 1 ) receptor via valsartan." ([DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c), label version 2026-10-30; accessed 2026-11-19.) Sacubitril is a prodrug that inhibits neprilysin, an enzyme that breaks down natriuretic peptides, and it is used together with the angiotensin receptor blocker valsartan. The data compiled for this report do not describe its original approved indication.

**Rank 1 (brain small vessel disease 1):** No direct mechanistic link has been established. The only retrieved paper concerns sacubitril/valsartan in systemic right ventricular failure, not cerebral small vessel disease or COL4A1-related disease. The high score is a computational prediction only. Neprilysin inhibition and angiotensin receptor blockade could theoretically influence cerebrovascular function, but this is speculative.

**Rank 3 (diabetic nephropathy):** This is the one prediction with a plausible mechanism and supporting data.
- Neprilysin inhibition raises natriuretic peptides (ANP/BNP), promoting natriuresis, vasodilation and anti-fibrotic effects. Valsartan blocks the AT1 receptor and reduces pressure within the kidney's filtering units (glomeruli).
- Preclinical studies in diabetic rodent models report reduced oxidative stress, NF-κB-mediated inflammation and fibrosis, plus gut microbiota modulation.
- Heart failure data in patients with diabetes support renal tolerability. However, neprilysin inhibition may also affect the handling of other substrates, so renal outcomes in diabetic kidney disease need confirmation.

**Other predictions (ranks 2 and 4-10):** No credible mechanistic link or supporting studies were identified. These predictions are computational only.

## Clinical Trial Evidence

No clinical trials are registered for the rank 1 prediction (brain small vessel disease 1). For the rank 3 prediction (diabetic nephropathy), one trial was identified:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06501651](https://clinicaltrials.gov/study/NCT06501651) | Phase 4 | Unknown | 297 | Hyper-Save: randomised, controlled, multicentre study comparing sacubitril/valsartan with valsartan over 12 weeks in patients with mild to moderate essential hypertension and type 2 diabetic nephropathy. No results are available. |

No SANCTR or PACTR identifiers were found in the data compiled for this report.

## Literature Evidence

**Rank 1 (brain small vessel disease 1):** Only one paper was retrieved, and it does not address this disease.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37169551](https://pubmed.ncbi.nlm.nih.gov/37169551/) | 2023 | Cohort | Heart | Tolerability and effects of sacubitril/valsartan in adults with systemic right ventricular failure. This is not about cerebral small vessel disease. |

**Rank 3 (diabetic nephropathy), selected publications:**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37549515](https://pubmed.ncbi.nlm.nih.gov/37549515/) | 2023 | Clinical study (randomised groups; design not confirmed) | Int Immunopharmacol | Nifedipine controlled-release plus sacubitril/valsartan versus plus valsartan in 112 diabetic nephropathy patients with hypertension. |
| [29661699](https://pubmed.ncbi.nlm.nih.gov/29661699/) | 2018 | Secondary analysis of RCT (PARADIGM-HF) | Lancet Diabetes Endocrinol | Effect of neprilysin inhibition on renal function in patients with type 2 diabetes and chronic heart failure. |
| [40416927](https://pubmed.ncbi.nlm.nih.gov/40416927/) | 2025 | Clinical study | Diabetes Metab Syndr Obes | BOLD-MRI evaluation of renal effects of sacubitril/valsartan in type 2 diabetes. |
| [34734359](https://pubmed.ncbi.nlm.nih.gov/34734359/) | 2023 | Review | Heart Fail Rev | Disease-modifying drugs in diabetic patients with heart failure with reduced ejection fraction. |
| [37625003](https://pubmed.ncbi.nlm.nih.gov/37625003/) | 2023 | Review | Diabetes Care | Update on the pillars of therapy that slow diabetic nephropathy progression. |
| [35992034](https://pubmed.ncbi.nlm.nih.gov/35992034/) | 2022 | Preclinical (rat) | Diabetes Metab Syndr Obes | Sacubitril/valsartan slowed early diabetic nephropathy in rats via inhibition of the NLRP3 inflammasome pathway. |
| [36589853](https://pubmed.ncbi.nlm.nih.gov/36589853/) | 2022 | Preclinical (mouse) | Front Endocrinol | Improved diabetic kidney disease and modulated gut microbiota in mice. |
| [33870733](https://pubmed.ncbi.nlm.nih.gov/33870733/) | 2021 | Preclinical (mouse) | Am J Physiol Renal Physiol | Differential effects versus valsartan in db/db and KKAy mice. |
| [32596035](https://pubmed.ncbi.nlm.nih.gov/32596035/) | 2020 | Preclinical (rat) | PeerJ | LCZ696 reduced oxidative stress, NF-κB-mediated inflammation and glomerulosclerosis in diabetic rats. |
| [30909895](https://pubmed.ncbi.nlm.nih.gov/30909895/) | 2019 | Preclinical (rat) | Cardiovasc Diabetol | Sacubitril plus valsartan attenuated glomerular and tubular injury in the Zucker obese rat. |

A further 5 publications on this prediction were retrieved but are not listed here. Rheumatoid arthritis (rank 4) has one retrieved paper, a case report on golimumab-associated myocarditis that does not evaluate sacubitril.

<!-- review:begin za-lt-20261225-sacubitril-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Sacubitril is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT02924727](https://clinicaltrials.gov/study/NCT02924727) | Prospective ARNI vs ACE Inhibitor Trial to DetermIne Superiority in Reducing Heart Failure Events After MI | Phase 3 | Completed | 5669 | Novartis Investigative Site | 2016-12-09 – 2021-02-26 |
| [NCT03785405](https://clinicaltrials.gov/study/NCT03785405) | Open-label Extension Study to Evaluate Long-term Safety of Sacubitril/Valsartan in Pediatric Patients With HF | Phase 3 | Completed | 216 | Novartis Investigative Site | 2019-05-02 – 2023-12-29 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-sacubitril-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 50/7.6/1019 | Vymada 50 Mg | tablet | Valid |
| 50/7.6/1020 | Vymada 100 Mg | tablet | Valid |
| 50/7.6/1021 | Vymada 200 Mg | tablet | Valid |
| 56/7.6/1116.1113 | Sacuvan 24 Mg/26 Mg | Fct | Valid |
| 56/7.6/1117.1114 | Sacuvan 49 Mg/51 Mg | Fct | Valid |

Showing 5 of 32 registrations (valid registrations first).

<!-- licenses:end -->

No information on Essential Medicines List (EML) inclusion was available in the data compiled for this report.

<!-- review:begin za-lic-20261124-sacubitril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Status: valid, single-ingredient product. No information on Essential Medicines List (EML) inclusion was available in the data compiled for this report." Removed: it described the product as single-ingredient; every SAHPRA registration for this drug is a sacubitril–valsartan combination (checked against the active-ingredient field of each registration, data as of 2026-11-23). The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124-sacubitril-1 -->

<!-- review:begin za-lf-20261225-sacubitril-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Sacubitril the data hold 32 registrations, of which 29 are current and 3 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 26 |
| Dosage form | Fct | 3 |
| Pharmacological classification | 7.6 Others | 3 |
| Formulation | Combination product | 26 |
| Formulation | Single-ingredient product | 3 |
| Registration holder | Viatris South Africa (Pty) Ltd | 9 |
| Registration holder | Zydus Healthcare (Pty) Ltd | 6 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 5 |
| Registration holder | Novartis South Africa (Pty) Ltd | 3 |
| Registration holder | Cipla Medpro (Pty) Ltd | 3 |
| Registration holder | Other items: 1 | 3 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 29 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-sacubitril-1 -->

## Safety Considerations

**Drug Interactions** (6 moderate-level interactions identified in the DDInter database):
- Nitisinone
- Rosuvastatin
- Simvastatin
- Cobicistat
- Revefenacin
- Alpelisib

Statin co-prescription is particularly relevant in patients with diabetes or cardiovascular disease.

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available in the data compiled for this report. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold** (for the top-ranked prediction, brain small vessel disease 1)

**Rationale:**
- The rank 1 prediction has no relevant clinical trials, only one unrelated publication and no identified mechanism, so it rests on the model score alone (L5).
- Diabetic nephropathy (L3) is the only prediction with a plausible mechanism and supporting data. It is best treated as a research question, because the sole trial is Phase 4 with unknown status and no results, and most supporting studies are preclinical.

**To proceed, the following is needed:**
- The SAHPRA Professional Information, to establish the approved indication, warnings and contraindications. This is a blocking gap for safety screening.
- Mechanism of action data from DrugBank.
- Results from NCT06501651, and ideally a Phase 3 RCT of sacubitril/valsartan in diabetic kidney disease with renal outcomes.
- Renal and potassium safety monitoring plans for patients with diabetes and chronic kidney disease.
- A review of the interactions with statins and other co-medications.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available for sacubitril in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c) |
| 2026-11-24 | Removed: "Status: valid, single-ingredient product." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "that is registered in South Africa as a single-ingredient tablet," | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 29 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

