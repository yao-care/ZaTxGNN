---
layout: default
title: Simvastatin
parent: Model Prediction Only (L5)
nav_order: 420
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "SIMVASTATIN"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Simvastatin: predicted new indication Brain stem infarction (evidence level L5). In South Africa: 107 SAHPRA registrations (82 valid)"
---

# Simvastatin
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

## Simvastatin: Brain stem infarction
{: .text-alpha }

## One-Sentence Summary

Simvastatin is a statin (HMG-CoA reductase inhibitor) originally used for lipid disorders and atherosclerotic or cerebrovascular disease, including homozygous familial hypercholesterolaemia.
The TxGNN model predicts it may be effective for **familial hypercholesterolaemia**, with **8 clinical trials** and **20 publications** compiled for this report.
Because homozygous familial hypercholesterolaemia is already among its original indications, this is an on-label or near-label use rather than true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Brain stem infarction |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 82 of 107; 9 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 107 (valid: 82, of which 9 not confirmed by SAHPRA) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

Simvastatin inhibits HMG-CoA reductase, which reduces cholesterol synthesis in the liver and upregulates LDL receptors. This lowers LDL cholesterol (LDL-C) and is the core mechanism for treating familial hypercholesterolaemia. This explanation draws on established pharmacology. According to the Mechanism of Action section of the US FDA-approved prescribing information for simvastatin: "Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9), label version 2025-03-28; accessed 2026-11-19.)

The original indications already include homozygous familial hypercholesterolaemia, hyperlipoproteinaemia and familial combined hyperlipidaemia. The predicted indication is therefore closely related to existing uses. Efficacy may be reduced in patients with severe LDL receptor defects, which is why combination therapy (for example with ezetimibe) is often needed.

## Clinical Trial Evidence

Most trials below test simvastatin in combination with another agent or as background therapy. Only the ENHANCE and adolescent ezetimibe trials evaluate simvastatin directly.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) | Phase 3 | Completed | 720 | ENHANCE: ezetimibe + high-dose simvastatin vs simvastatin alone on carotid atherosclerosis progression in heterozygous FH |
| [NCT00129402](https://clinicaltrials.gov/study/NCT00129402) | Phase 3 | Completed | 248 | Ezetimibe with simvastatin vs simvastatin alone in adolescents (10–17 years) with heterozygous FH |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | Completed | 442 | Open-label comparison of renal effects of rosuvastatin and simvastatin in Type IIa/IIb dyslipidaemia, including heterozygous FH |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | Completed | 249 | Alirocumab vs placebo in heterozygous FH on lipid-modifying therapy (simvastatin's role is likely background) |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | Completed | 50 | Ezetimibe added to atorvastatin or simvastatin in homozygous FH |
| [NCT03885921](https://clinicaltrials.gov/study/NCT03885921) | Phase 3 | Completed | 44 | 24-month open-label safety extension of ezetimibe with atorvastatin or simvastatin in homozygous FH |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | Completed | 153 | Alirocumab vs placebo in children and adolescents with heterozygous FH (statin as background) |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Phase 3 | Completed | 18 | Open-label alirocumab in children and adolescents with homozygous FH |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | Phase 2 | Completed | 527 | Dose-ranging study of LY3015014 in primary hypercholesterolaemia on stable statins |

No SANCTR or PACTR identifiers were available in the data compiled for this report.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18376000](https://pubmed.ncbi.nlm.nih.gov/18376000/) | 2008 | Trial report (ENHANCE) | N Engl J Med | Simvastatin with or without ezetimibe in FH, assessing atherosclerosis progression |
| [31696945](https://pubmed.ncbi.nlm.nih.gov/31696945/) | 2019 | Systematic review | Cochrane Database Syst Rev | Statins for children with familial hypercholesterolaemia |
| [28685504](https://pubmed.ncbi.nlm.nih.gov/28685504/) | 2017 | Systematic review | Cochrane Database Syst Rev | Statins for children with familial hypercholesterolaemia |
| [12908847](https://pubmed.ncbi.nlm.nih.gov/12908847/) | 2003 | Review | Drug Safety | Benefits and risks of simvastatin in FH, focusing on long-term safety and tolerability |
| [15794711](https://pubmed.ncbi.nlm.nih.gov/15794711/) | 2005 | Review | Expert Opin Drug Saf | Benefits and risks assessment of simvastatin in FH |
| [41824590](https://pubmed.ncbi.nlm.nih.gov/41824590/) | 2026 | Guideline | J Am Coll Cardiol | 2026 ACC/AHA dyslipidaemia management guideline |
| [41824552](https://pubmed.ncbi.nlm.nih.gov/41824552/) | 2026 | Guideline | Circulation | 2026 ACC/AHA dyslipidaemia management guideline (parallel publication) |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Guideline | Endocr Pract | AACE/ACE guidelines for dyslipidaemia and cardiovascular disease prevention |
| [11383320](https://pubmed.ncbi.nlm.nih.gov/11383320/) | 2001 | Comparative study | Nutr Metab Cardiovasc Dis | Atorvastatin vs simvastatin in heterozygous FH, comparing LDL-C goal attainment |
| [35629051](https://pubmed.ncbi.nlm.nih.gov/35629051/) | 2022 | Cross-sectional study | J Clin Med | Cellular immunity in children with FH treated with 10 mg simvastatin vs diet alone |

<!-- review:begin za-lt-20261225-simvastatin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Simvastatin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT00316095](https://clinicaltrials.gov/study/NCT00316095) | Combination of Telmisartan and Simvastatin in the Treatment of Hypertension and Hypercholesterolemia | Phase 3 | Completed | 1695 | Boehringer Ingelheim Investigational Site | 2006-04 – 2007-08 |
| [NCT00362206](https://clinicaltrials.gov/study/NCT00362206) | Comparison of the Combination of Fenofibrate and Simvastatin Versus Pravastatin | Phase 3 | Completed | 423 | Site 10 · Site 9 · Site 14 and 10 more | 2006-09 – 2008-09 |
| [NCT00256178](https://clinicaltrials.gov/study/NCT00256178) | Efficacy of Lapaquistat Acetate and Simvastatin in Subjects With Primary Dyslipidemia. | Phase 3 | Completed | 411 | Bloemfontein · Cape Town · Johannesburg and 3 more | 2005-10 – 2007-03 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :7100002 | 2018-05-31 – 2022-08-05 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-simvastatin-1 -->

## South Africa Market Information

Indication text, manufacturer, and Essential Medicines List (EML) status were not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-simvastatin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All seven registrations are valid single-ingredient products. Indication text, manufacturer, and Essential Medicines List (EML) status were not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-simvastatin-1 -->

<!-- review:begin za-lic-20261105-simvastatin-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Two further registrations (Simayla Simvastatin 40 and Tryzetor Plus 10/20 mg) are also valid." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-simvastatin-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 35/7.5/0237 | Simvacor | tablet | Valid |
| 35/7.5/0238 | Simvacor | tablet | Valid |
| 35/7.5/0277 | Adco-simvastatin | tablet | Valid |
| 35/7.5/0278 | Adco-simvastatin | tablet | Valid |
| 35/7.5/0279 | Adco-simvastatin | tablet | Valid |

Showing 5 of 107 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-simvastatin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Simvastatin the data hold 107 registrations, of which 82 are current and 25 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 80 |
| Dosage form | Fct | 2 |
| Pharmacological classification | 7.5 Serum-cholesterol reducers and | 50 |
| Pharmacological classification | 7.5 Serum-cholesterol reducers | 3 |
| Formulation | Single-ingredient product | 48 |
| Formulation | Combination product | 34 |
| Registration holder | ASCEND LABORATORIES (PTY) LTD | 8 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 6 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 5 |
| Registration holder | Pharmacare Limited û Woodmead | 4 |
| Registration holder | Cipla Medpro (Pty) Ltd | 4 |
| Registration holder | Other items: 14 | 43 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 82 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-simvastatin-1 -->

## Safety Considerations

Label warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available in the data compiled for this report. Please consult the PI before use.

**Contraindications and cautions from the knowledge graph (not label text):** The knowledge graph links simvastatin to the following conditions, which should be verified against the PI:
- Liver disease, pancreatitis, gallbladder disease
- Myopathy, muscle disease, rhabdomyolysis
- Diabetes mellitus, hyperglycaemia, diabetic ketoacidosis
- Thrombocytopenia, blood coagulation disease
- Acute coronary syndrome, myocardial infarction, coronary artery disease
- Gout, peptic ulcer disease, hypotensive disorder, substance abuse/dependence, hypophosphataemia, and others

**Drug interactions:** The interaction screen returned 100 interacting drugs. The major-level interactions shown include:
- **Amiodarone** (Major)
- **Amlodipine** (Major)
- **Fenofibrate** (Major)

Moderate interactions include nifedipine, omeprazole, paclitaxel, ethanol, zidovudine, aprepitant and apalutamide.

**HIV context:** Protease inhibitors and other CYP3A4 inhibitors raise simvastatin exposure and myopathy risk. Case reports describe rhabdomyolysis in people on antiretroviral therapy. This is especially relevant in South Africa given the HIV burden.

Report adverse drug reactions to SAHPRA.

## Other Predicted Indications (Brief)

| Predicted Indication | Score | Evidence Level | Decision |
|------|------|------|------|
| HIV infectious disease | 0.9922 | L3 | Research question (relevant to managing dyslipidaemia and drug interactions, not antiviral efficacy; one pilot study found no anti-HIV activity) |
| Brain stem infarction | 0.9941 | L5 | Hold (no specific data) |
| CETP deficiency | 0.9939 | L5 | Hold (no mechanistic rationale) |
| ABri amyloidosis | 0.9913 | L5 | Hold |
| Neurodevelopmental disorder with ataxic gait | 0.9910 | L5 | Hold |

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple completed Phase 3 trials (including ENHANCE, with 720 participants) and Cochrane reviews support simvastatin-based therapy in familial hypercholesterolaemia, and the drug is already marketed in South Africa. Because this is essentially an existing indication, the main concerns are safety verification and the missing local label data.

**To proceed, the following is needed:**
- SAHPRA package insert (PI) warnings, contraindications and approved indications, which are currently missing
- Detailed mechanism of action data
- A review of the ENHANCE trial result, which did not show an added carotid benefit from ezetimibe despite greater LDL-C lowering
- Dose limits and monitoring for muscle toxicity and liver enzymes, especially with CYP3A4-inhibiting interacting drugs
- Specific guidance for patients on antiretroviral therapy
- Paediatric dosing guidance, if use in children and adolescents is planned
- Confirmation of EML status and local clinical guideline alignment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All seven registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Two further registrations (Simayla Simvastatin 40 and Tryzetor Plus 10/20 mg) are also valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-20 | "Detailed mechanism of action data was not available in the data compiled for this report, so this explanation draws on established pharmacology" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-25 | Registration facts for South Africa (counted over 82 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

