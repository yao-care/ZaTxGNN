---
layout: default
title: Metformin
parent: Model Prediction Only (L5)
nav_order: 316
drugbank_id: DB00331
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Metformin: predicted new indication Focal stiff limb syndrome (evidence level L5). Approved use: Type 2 diabetes mellitus"
monitor_inn: "METFORMIN"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
---

# Metformin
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

## Metformin: From Type 2 Diabetes Mellitus to Focal Stiff Limb Syndrome
{: .text-alpha }

## One-Sentence Summary

Metformin is a widely used oral antidiabetic drug, originally indicated for **type 2 diabetes mellitus**.
The TxGNN model predicts it may be effective for **focal stiff limb syndrome** (score 0.9940),
but there are currently **0 clinical trials** and **0 publications** supporting this prediction. It is a model-only prediction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus |
| Predicted New Indication | Focal stiff limb syndrome |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 207 of 224; 7 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 224 (valid: 207, of which 7 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metformin: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574), label version 2026-09-21; accessed 2026-11-19.) Metformin is a biguanide whose efficacy in type 2 diabetes is well established. It is generally understood to act by reducing hepatic glucose production and improving insulin sensitivity, but this comes from general knowledge, not from the data compiled here.

Focal stiff limb syndrome is a rare condition within the stiff-person spectrum, thought to involve impaired GABAergic inhibition and, in many cases, autoimmune or neurological mechanisms. No plausible pathway from metformin's metabolic effects to this pathology can be established from the available evidence.

The related prediction, classic stiff person syndrome, received an identical score (0.9945). The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. This is a hypothesis about why the model made the prediction, not evidence of efficacy.

**Other predicted indications (all L5, Hold, no trials or literature):**

| Rank | Predicted Indication | TxGNN Score | Comment |
|------|------|------|------|
| 2 | Classic stiff person syndrome | 0.9945 | Possible link via shared diabetes/GAD autoimmunity; no therapeutic rationale |
| 3 | Opsismodysplasia | 0.9940 | Speculative link via insulin/PI3K signalling (INPPL1/SHIP2); benefit unlikely for a congenital structural disease |
| 4 | Thiamine-responsive dysfunction syndrome | 0.9940 | Defect is thiamine transport; standard treatment is thiamine supplementation |
| 5 | Drug-induced localized lipodystrophy | 0.9906 | Plausible insulin-sensitising rationale, but localized injection-related lipodystrophy is a different process |

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin za-lt-20261225-metformin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Metformin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01528254](https://clinicaltrials.gov/study/NCT01528254) | VERIFY:A Study to Compare Combination Regimen With Vildagliptin & Metformin Versus Metformin in Treatment-naïve Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 2004 | Novartis Investigative Site | 2012-03-30 – 2019-04-04 |
| [NCT01864174](https://clinicaltrials.gov/study/NCT01864174) | Phase 4: Investigational Study to Evaluate Metformin XR Monotherapy Versus Metformin IR Monotherapy in Subjects With Type 2 Diabetes | Phase 4 | Completed | 1736 | Local Institution | 2013-06-20 – 2016-06-01 |
| [NCT00469092](https://clinicaltrials.gov/study/NCT00469092) | Comparison of Biphasic Insulin Aspart 30 Versus Insulin Glargine Both in Combination With Metformin and Glimepiride in Subjects With Type 2 Diabetes | Phase 4 | Completed | 480 | Novo Nordisk Investigational Site | 2007-05 – 2008-04 |
| [NCT01068652](https://clinicaltrials.gov/study/NCT01068652) | Effect of Different Insulin Administrations, All in Combination With Metformin, on Glycaemic Control in Subjects With Type 2 Diabetes Inadequately Con… | Phase 4 | Completed | 403 | Novo Nordisk Investigational Site | 2010-03 – 2012-05 |
| [NCT01917656](https://clinicaltrials.gov/study/NCT01917656) | Efficacy and Safety of Liraglutide Versus Sulphonylurea Both in Combination With Metformin During Ramadan in Subjects With Type 2 Diabetes | Phase 4 | Completed | 343 | Novo Nordisk Investigational Site | 2014-01-09 – 2014-09-04 |
| [NCT00624364](https://clinicaltrials.gov/study/NCT00624364) | Efficacy and Safety of Biphasic Insulin Aspart 30 With Metformin in Type 2 Diabetes | Phase 4 | Completed | 140 | Novo Nordisk Investigational Site | 2004-05 – 2005-05 |
| [NCT00856284](https://clinicaltrials.gov/study/NCT00856284) | Efficacy and Safety of Alogliptin Plus Metformin Compared to Glipizide Plus Metformin in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 2639 | Port Elizabeth · Johannesburg · Pretoria and 3 more | 2009-03 – 2012-10 |
| [NCT01606007](https://clinicaltrials.gov/study/NCT01606007) | Safety and Efficacy of Combination Saxagliptin & Dapagliflozin Added to Metformin to Treat Subjects With Type 2 Diabetes | Phase 3 | Completed | 1282 | Local Institution | 2012-07 – 2014-01 |
| [NCT00660907](https://clinicaltrials.gov/study/NCT00660907) | Efficacy and Safety of Dapagliflozin in Combination With Metformin in Type 2 Diabetes Patients | Phase 3 | Completed | 1217 | Research Site | 2008-03 – 2013-01 |
| [NCT01809327](https://clinicaltrials.gov/study/NCT01809327) | A Study to Evaluate the Effectiveness, Safety, and Tolerability of Canagliflozin in Combination With Metformin in the Treatment of Patients With Type… | Phase 3 | Completed | 1186 | Cape Town · Durban · Halfway and 3 more | 2013-06-04 – 2014-12-02 |
| [NCT02058147](https://clinicaltrials.gov/study/NCT02058147) | Efficacy and Safety of Insulin Glargine/ Lixisenatide Fixed Ratio Combination Compared to Insulin Glargine Alone and Lixisenatide Alone on Top of Metf… | Phase 3 | Completed | 1170 | Investigational Site Number 710002 · Investigational Site Number 710003 · Investigational Site Number 710005 and 4 more | 2014-02 – 2015-06 |
| [NCT00318461](https://clinicaltrials.gov/study/NCT00318461) | To Compare the Effect of Liraglutide When Given Together With Metformin With the Effect of Metformin Given Alone and With the Effect of Glimepiride an… | Phase 3 | Completed | 1091 | Novo Nordisk Investigational Site | 2006-05 – 2008-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 35 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-metformin-1 -->

## South Africa Market Information

Metformin is marketed in South Africa. The approved indication text was not available for these registrations. Essential Medicines List (EML) status was not available in the data compiled for this report. Five main registrations are shown below.

<!-- review:begin za-lic-20261105-metformin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Metformin is marketed in South Africa with 16 valid SAHPRA registrations (all single-entity records, none cancelled). The approved indication text was not available for these registrations." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-metformin-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/21.2/0046 | Metformin hcl 500 fc kiara (was sandoz m | tablet | Valid |
| 28/21.2/0047 | Metformin hcl 850 fc kiara (was sandoz m | tablet | Valid |
| 33/21.2/0204 | Mylan metformin | tablet | Valid |
| 33/21.2/0205 | Mylan metformin | tablet | Valid |
| 35/21.2/0093 | Metformin 500 Biotech | tablet | Valid |

Showing 5 of 224 registrations (valid registrations first).

<!-- licenses:end -->

The remaining registrations include fixed-dose combinations with other antidiabetic agents (for example Janumet, Synjardy, Xigduo XR and Amaryl Combi).

---

<!-- review:begin za-lf-20261225-metformin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Metformin the data hold 224 registrations, of which 207 are current and 17 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 177 |
| Dosage form | Fct | 16 |
| Dosage form | Ert | 2 |
| Dosage form | Srt | 1 |
| Pharmacological classification | 21.2 Oral hypoglycaemics | 76 |
| Pharmacological classification | 21.1 Insulin preparations | 2 |
| Pharmacological classification | A 2102, ORAL HYPOGLYCAEMICS | 1 |
| Formulation | Single-ingredient product | 122 |
| Formulation | Combination product | 85 |
| Registration holder | Zydus Healthcare (Pty) Ltd | 14 |
| Registration holder | Merck (Pty) Ltd | 13 |
| Registration holder | Cipla Medpro (Pty) Ltd | 12 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 12 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 11 |
| Registration holder | Other items: 32 | 138 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 207 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-metformin-1 -->

## Safety Considerations

- **Contraindications (TxGNN model output, not label text):** The TxGNN model (deep learning) links metformin to liver failure, liver disease, kidney disease, congestive heart failure, pancreatitis, gallbladder disease, pyoureter, adrenocortical insufficiency, thymus gland disease, and a range of pituitary deficiency and hypogonadotropic hypogonadism conditions. These links may reflect similarities the model learned between related diseases, not biological evidence, and should be verified against the approved label.
- **Drug Interactions:** 100 interactions were identified in total; the 20 reviewed include:
  - **Major:** Acetazolamide, ethanol
  - **Moderate:** Dolutegravir, abemaciclib, phenylephrine, ranitidine, formoterol, pseudoephedrine, ketorolac, nifedipine, epinephrine, ibuprofen, ethinylestradiol, hydrocortisone, salbutamol, hydrochlorothiazide, acetohexamide
  - **Minor:** Acarbose, topical hydrocortisone, topical alclometasone

SAHPRA-approved Professional Information (PI) warnings and contraindications were not available, so please consult the PI before any clinical consideration. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score, with no clinical trials, no literature and no supportable mechanistic link to focal stiff limb syndrome (Evidence Level L5). The high score may reflect similarities the model learned between related diseases, not biological evidence or a therapeutic effect.

**To proceed, the following is needed:**
- SAHPRA package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for metformin (for example from DrugBank)
- A systematic literature search for metformin in stiff-person spectrum disorders
- Preclinical or mechanistic evidence linking metformin to GABAergic or autoimmune pathways in this condition
- Review of the major interactions (acetazolamide, ethanol) and the listed contraindications for the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 16 valid SAHPRA registrations (all single-entity records, none cancelled)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |
| 2026-12-25 | Registration facts for South Africa (counted over 207 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

