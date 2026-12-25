---
layout: default
title: Ezetimibe
parent: Model Prediction Only (L5)
nav_order: 221
evidence_level: L5
indication_count: 1
monitor_inn: "EZETIMIBE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-24
description: "Ezetimibe: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). Approved use: Hyperlipidaemia"
---

# Ezetimibe
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Ezetimibe: From Hyperlipidaemia to Cholesterol-Ester Transfer Protein Deficiency
{: .text-alpha }

## One-Sentence Summary

Ezetimibe is a cholesterol-absorption inhibitor, with relations recorded in the knowledge graph for hyperlipidaemia, familial hypercholesterolaemia and sitosterolemia.
The TxGNN model predicts it may be useful for **cholesterol-ester transfer protein (CETP) deficiency**.
There are **no clinical trials** and **no publications that directly study this disease**, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hyperlipidaemia (relation recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9909 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 83 of 96) |
| Number of SAHPRA Registrations | 96 (valid: 83) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ezetimibe: "Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols." ([DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9), label version 2026-10-08; accessed 2026-11-19.) Based on general pharmacology, ezetimibe inhibits NPC1L1-mediated intestinal cholesterol absorption and lowers LDL-C.

CETP deficiency is a rare condition marked by high HDL-C and reduced CETP-mediated transfer of cholesteryl esters. The only link to ezetimibe is shared lipid-metabolism pathways, which likely explains the high TxGNN score. No direct mechanism ties NPC1L1 inhibition to correcting or treating CETP deficiency.

CETP deficiency is mostly a biochemical phenotype rather than a clearly defined disease with an unmet treatment need, so the clinical rationale is weak. Any benefit would be indirect, for example lowering LDL-C in a patient who also has dyslipidaemia.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Neither publication below studies CETP deficiency with ezetimibe. They are listed as background only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Review | European Heart Journal | Overview of lipid-lowering targets, including LDL-C, triglycerides, apoB and Lp(a), and their role in residual cardiovascular risk |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | Animal study | International Journal of Molecular Sciences | Heterozygous Ldlr-deficient hamster model (functional CETP) for testing a PCSK9 antibody in hyperlipidaemia and atherosclerosis |

---

<!-- review:begin za-lt-20261225-ezetimibe-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ezetimibe is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT01516879](https://clinicaltrials.gov/study/NCT01516879) | Durable Effect of PCSK9 Antibody CompARed wiTh placEbo Study | Phase 3 | Completed | 905 | Research Site | 2012-01-05 – 2013-10-14 |
| [NCT01644188](https://clinicaltrials.gov/study/NCT01644188) | Efficacy and Safety of Alirocumab (SAR236553/REGN727) Versus Ezetimibe on Top of Statin in High Cardiovascular Risk Patients With Hypercholesterolemia… | Phase 3 | Completed | 720 | Investigational Site Number 710917 · Investigational Site Number 710909 · Investigational Site Number 710914 and 5 more | 2012-08 – 2015-07 |
| [NCT01763827](https://clinicaltrials.gov/study/NCT01763827) | Monoclonal Antibody Against PCSK9 to Reduce Elevated LDL-C in Subjects Currently Not Receiving Drug Therapy for Easing Lipid Levels-2 | Phase 3 | Completed | 615 | Research Site | 2013-01-21 – 2013-10-29 |
| [NCT01984424](https://clinicaltrials.gov/study/NCT01984424) | Goal Achievement After Utilizing an Anti-PCSK9 Antibody in Statin Intolerant Subjects-3 | Phase 3 | Completed | 511 | Research Site | 2013-12-10 – 2017-11-21 |
| [NCT01763905](https://clinicaltrials.gov/study/NCT01763905) | Goal Achievement After Utilizing an Anti-PCSK9 Antibody in Statin Intolerant Subjects -2 | Phase 3 | Completed | 307 | Research Site | 2013-01-24 – 2013-11-19 |
| [NCT06317051](https://clinicaltrials.gov/study/NCT06317051) | Optimising Metabolic Management for People With Human Immunodeficiency Virus (HIV) on Integrase Based Antiretroviral Therapy (ART) | Phase 3 | Active Not Recruiting | 300 | Desmond Tutu Health Foundation | 2024-12-16 – 2027-12 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :7100002 | 2018-05-31 – 2022-08-05 |
| [NCT02890992](https://clinicaltrials.gov/study/NCT02890992) | An 8-Week Dose-Finding Study to Evaluate the Efficacy and Safety of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterol… | Phase 2 | Completed | 42 | Investigational Site Number 7100001 | 2016-09-15 – 2019-02-22 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 9 trials found, 9 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-ezetimibe-1 -->

## South Africa Market Information

The approved indication text is not available in the records compiled for this report. Essential Medicines List status is not available.

<!-- review:begin za-lic-20261124-ezetimibe-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Six single-ingredient registrations are recorded. The approved indication text is not available in the records compiled for this report." Removed: it described the number of single-ingredient registrations in a way that did not match the SAHPRA registration data as of 2026-11-23 (checked against the active-ingredient field of each registration). The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124-ezetimibe-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 37/7.5/0413 | Ezetrol | tablet | Valid |
| 47/7.5/0174 | Ezetimibe 10 Unicorn | tablet | Valid |
| 47/7.5/0175 | Tactus 10Mg | tablet | Valid |
| 48/7.5/0637 | Mezibe 10 | tablet | Valid |
| 49/7.5/0797 | Trezecol 10Mg | Tabs | Valid |

Showing 5 of 96 registrations (valid registrations first).

<!-- licenses:end -->

A sixth registration, Liptruzet 10/40 (50/7.5/1173, film-coated tablet), is also recorded.

---

<!-- review:begin za-lf-20261225-ezetimibe-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Ezetimibe the data hold 96 registrations, of which 83 are current and 13 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 74 |
| Dosage form | Fct | 8 |
| Dosage form | Tabs | 1 |
| Pharmacological classification | 7.5 Serum-cholesterol reducers and | 15 |
| Pharmacological classification | 7.5 Serum-cholesterol reducers | 5 |
| Formulation | Combination product | 53 |
| Formulation | Single-ingredient product | 30 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 10 |
| Registration holder | Organon South Africa (Pty) Ltd | 8 |
| Registration holder | Adcock Ingram Limited | 8 |
| Registration holder | ASCEND LABORATORIES (PTY) LTD | 8 |
| Registration holder | Pharmacare Limited û Woodmead | 7 |
| Registration holder | Other items: 13 | 39 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 83 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-ezetimibe-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** contraindication links to pancreatitis, liver disease, gallbladder disease, myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, substance abuse/dependence, rhabdomyolysis and nodular fasciitis. These must be checked against the SAHPRA-approved Professional Information (PI).
- **Drug interactions (100 recorded; main ones listed):**
  - Moderate: chenodeoxycholic acid, eluxadoline, rosuvastatin, simvastatin.
  - Severity not classified: calcitriol, pantoprazole, glimepiride, mesalazine, doxycycline, clotrimazole, acarbose, morphine, metformin, omeprazole, palonosetron, rosiglitazone, lansoprazole, cimetidine, vancomycin, lactulose.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score and a shared lipid-metabolism link. No trial or publication directly studies ezetimibe in CETP deficiency, and the condition has no clear unmet treatment need.

**To proceed, the following is needed:**
- Mechanism-of-action data from DrugBank
- SAHPRA Professional Information, including indications, warnings and contraindications
- Evidence that CETP deficiency is a clinical condition needing treatment
- Any study of ezetimibe in patients with CETP deficiency
- Review of the muscle, liver and gallbladder safety relations against the PI

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |
| 2026-11-24 | Removed: "Six single-ingredient registrations are recorded." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 83 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 9 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

