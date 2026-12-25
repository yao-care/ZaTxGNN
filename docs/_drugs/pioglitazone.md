---
layout: default
title: Pioglitazone
parent: Model Prediction Only (L5)
nav_order: 377
drugbank_id: DB01132
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "PIOGLITAZONE"
predicted_indications: ["opsismodysplasia", "classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
description: "Pioglitazone: predicted new indication Opsismodysplasia (evidence level L5). In South Africa: 14 SAHPRA registrations (12 valid)"
---

# Pioglitazone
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

## Pioglitazone: Opsismodysplasia
{: .text-alpha }

## One-Sentence Summary

Pioglitazone is an oral insulin-sensitising drug originally used to treat type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **Opsismodysplasia**, a rare skeletal dysplasia,
but **no clinical trials and no publications** currently support this prediction. It is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Opsismodysplasia |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 12 of 14; 5 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 14 (valid: 12, of which 5 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pioglitazone: "ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue." ([DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c), label version 2025-03-28; accessed 2026-11-19.) Pioglitazone is generally known as a PPAR-gamma agonist (a thiazolidinedione) that improves insulin sensitivity. Its efficacy in type 2 diabetes is established.

Opsismodysplasia is a rare skeletal dysplasia caused by mutations in *INPPL1* (SHIP2), a phosphoinositide phosphatase that modulates PI3K/insulin signalling. A theoretical link to insulin signalling therefore exists. However, there is no demonstrated effect of pioglitazone on this pathway in skeletal development. The high score (0.9959) reflects model output only and is not backed by trials or literature. At present the link should be regarded as speculative.

Other top-ranked predictions show the same pattern: all are L5 with no trials. They include:
- focal stiff limb syndrome and classic stiff person syndrome (score 0.9950)
- thiamine-responsive dysfunction syndrome (0.9948)
- several localised lipodystrophies (99.18–0.9930)
- pancreatic agenesis (0.9918)

Many of these scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, rather than a therapeutic mechanism. The lipodystrophy predictions have a plausible PPAR-gamma adipogenesis rationale, but it is unproven for localised forms.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for opsismodysplasia.

For context, the seventh-ranked or lower-ranked prediction (pancreatic agenesis) retrieved seven articles, but these concern pioglitazone and other thiazolidinediones in type 2 diabetes and do not address that condition. They are therefore not evidence for any predicted new indication.

<!-- review:begin za-lt-20261225-pioglitazone-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pioglitazone is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00879970](https://clinicaltrials.gov/study/NCT00879970) | Thiazolidinedione Intervention With Vitamin D Evaluation | Phase 4 | Terminated | 1332 | GSK Investigational Site | 2009-05 – 2010-11 |
| [NCT00484198](https://clinicaltrials.gov/study/NCT00484198) | Study of Rivoglitazone in Type 2 Diabetes Mellitus | Phase 3 | Completed | 1912 | Johannesburg · Port Elizabeth | 2007-04-23 – 2009-02-12 |
| [NCT00328627](https://clinicaltrials.gov/study/NCT00328627) | Efficacy and Safety of Alogliptin Combined With Pioglitazone in Treating Subjects With Type 2 Diabetes Mellitus. | Phase 3 | Completed | 1554 | Multiple Cities | 2006-05 – 2008-03 |
| [NCT00676338](https://clinicaltrials.gov/study/NCT00676338) | Safety and Efficacy of Exenatide Once Weekly Injection Versus Metformin, Dipeptidyl Peptidase-4 Inhibitor, or Thiazolidinedione as Monotherapy in Drug… | Phase 3 | Completed | 820 | Research Site | 2008-11 – 2011-01 |
| [NCT00909597](https://clinicaltrials.gov/study/NCT00909597) | A Study of Taspoglutide Versus Pioglitazone in Patients With Type 2 Diabetes | Phase 3 | Completed | 756 | Cape Town | 2009-05 – 2010-11 |
| [NCT00395512](https://clinicaltrials.gov/study/NCT00395512) | Efficacy of Alogliptin With Pioglitazone (Actos®) in Subjects With Type 2 Diabetes Mellitus | Phase 3 | Completed | 655 | Port Elizabeth · Johannesburg · Durban and 3 more | 2006-11 – 2008-02 |
| [NCT00286494](https://clinicaltrials.gov/study/NCT00286494) | Study of Alogliptin Combined With Pioglitazone in Subjects With Type 2 Diabetes Mellitus | Phase 3 | Completed | 493 | Multiple Cities | 2006-02 – 2007-08 |
| [NCT00500331](https://clinicaltrials.gov/study/NCT00500331) | Dose-Ranging Study in Treatment Naive Type 2 Diabetes Mellitus(T2DM) | Phase 2 | Completed | 334 | GSK Investigational Site | 2007-01-23 – 2008-02-14 |
| [NCT01911728](https://clinicaltrials.gov/study/NCT01911728) | Drug-drug Interaction Study With MDV3100 and a Cocktail of Substrates | Phase 1 | Completed | 14 | Parexel · Parexel/Qdot Pharma | 2011-07-25 – 2012-02-21 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 9 trials found, 9 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-pioglitazone-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 34/21.2/0498 | Actos | tablet | Valid (status not confirmed by SAHPRA) |
| 34/21.2/0499 | Actos | tablet | Valid (status not confirmed by SAHPRA) |
| 43/21.2/0140 | Accord Pioglitazone 15 | tablet | Valid (status not confirmed by SAHPRA) |
| 43/21.2/0141 | Accord Pioglitazone 30 | tablet | Valid (status not confirmed by SAHPRA) |
| 43/21.2/0142 | Accord Pioglitazone 45 | tablet | Valid (status not confirmed by SAHPRA) |

Showing 5 of 14 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status could not be determined from the data compiled.

<!-- review:begin za-lic-20261105-pioglitazone-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient oral products. Essential Medicines List (EML) status could not be determined from the data compiled." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-pioglitazone-1 -->

<!-- review:begin za-lf-20261225-pioglitazone-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Pioglitazone the data hold 14 registrations, of which 12 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 12 |
| Pharmacological classification | 21.2 Oral hypoglycaemics | 4 |
| Formulation | Single-ingredient product | 12 |
| Registration holder | Imperial Market Access Healthcare SA (Pty) Ltd | 3 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 2 |
| Registration holder | Cipla Medpro (Pty) Ltd | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 12 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-pioglitazone-1 -->

## Safety Considerations

- **Contraindications (associations, not label text):** Pioglitazone is associated with contraindication in congestive heart failure, kidney disease, liver disease and gallbladder disease. It is also linked to pituitary hormone deficiencies and hypogonadotropic hypogonadism (including Kallmann syndrome), adrenocortical insufficiency (Addison disease), thymus gland disease and infectious disease. These associations should be verified against the approved label.
- **Drug Interactions:** 100 interactions were identified (DDInter). Examples at **Moderate** level include phenylephrine, pseudoephedrine, epinephrine, salbutamol, formoterol, hydrocortisone, acetazolamide, hydrochlorothiazide, ethanol, abiraterone and alpelisib. Examples at **Minor** level include nifedipine, ethinylestradiol and topical corticosteroids.

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) have not been retrieved. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5). There are no trials or literature for opsismodysplasia, and the mechanistic link is speculative. Safety data from the PI are also missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Download and review the SAHPRA PI for warnings and contraindications (blocking gap)
- Mechanism of action data (for example from DrugBank)
- Preclinical evidence on whether pioglitazone affects SHIP2/INPPL1-related signalling or skeletal development
- A literature search specific to opsismodysplasia and other candidate indications
- Consideration of lipodystrophy-related predictions as a more biologically plausible area for further review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient oral products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-25 | Registration facts for South Africa (counted over 12 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 9 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

