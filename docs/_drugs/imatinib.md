---
layout: default
title: Imatinib
parent: Model Prediction Only (L5)
nav_order: 258
drugbank_id: DB00619
evidence_level: L5
indication_count: 10
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
last_modified_at: 2026-11-24
description: "Imatinib: predicted new indication heart fibrosarcoma (evidence level L5). In South Africa: 26 SAHPRA registrations (23 valid)"
---

# Imatinib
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

## Imatinib: tyrosine kinase inhibitor (BCR-ABL, KIT, PDGFR) → heart fibrosarcoma
{: .text-alpha }

## One-Sentence Summary

Imatinib is an oral tyrosine kinase inhibitor that blocks the ABL, KIT and PDGFR kinases and is registered in South Africa as single-ingredient capsules and tablets.
The TxGNN model predicts it may be effective for **heart fibrosarcoma**, with a prediction score of 0.9994.
For this specific disease there are **no registered clinical trials** and only **one general review** in the data compiled for this report, so the prediction rests on model output and indirect biological reasoning.

<!-- review:begin za-lic-20261124b-imatinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "and is registered in South Africa as a single-ingredient capsule." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-imatinib-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | heart fibrosarcoma |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 23 of 26) |
| Number of SAHPRA Registrations | 26 (valid: 23) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for imatinib: "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), label version 2026-07-13; accessed 2026-11-19.) Imatinib is known to inhibit the PDGFR, KIT and ABL kinases.

Some fibroblast-derived tumours, particularly dermatofibrosarcoma protuberans (DFSP) with the COL1A1-PDGFB fusion, depend on PDGFR signalling and respond to imatinib. The reasoning for heart fibrosarcoma is an extrapolation from this biology. There is no direct data on primary cardiac fibrosarcoma, and fibrosarcomas in general do not carry this fusion, so the mechanistic link is uncertain.

The only publication retrieved for this prediction is a 2008 general review of imatinib's expanding indications (*Prescrire International*). It does not study heart fibrosarcoma. No cited study directly addresses this disease, so the evidence level is L5 (model prediction only).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire International | Overview of imatinib's expanding indications, noting that the evidence for several newer uses is not robust. It does not address heart fibrosarcoma. |

<!-- review:begin za-lt-20261225-imatinib-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Imatinib is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00471497](https://clinicaltrials.gov/study/NCT00471497) | A Study of Imatinib Versus Nilotinib in Adult Patients With Newly Diagnosed Philadelphia Chromosome Positive (Ph+) Chronic Myelogenous Leukemia in Chr… | Phase 3 | Completed | 846 | Novartis Investigative Site | 2007-07-31 – 2019-08-21 |
| [NCT00785785](https://clinicaltrials.gov/study/NCT00785785) | A Study of Nilotinib Versus Imatinib in GIST Patients | Phase 3 | Completed | 644 | Novartis Investigative Site | 2009-03 – 2014-10 |
| [NCT02130557](https://clinicaltrials.gov/study/NCT02130557) | A Multicenter Phase 3, Open-Label Study of Bosutinib Versus Imatinib in Adult Patients With Newly Diagnosed Chronic Phase Chronic Myelogenous Leukemia | Phase 3 | Completed | 536 | The Medical Oncology Centre of Rosebank · Department of Medical Oncology, University of Pretoria and Steve Biko · Groenkloof Life hospital. and 1 more | 2014-07-15 – 2020-04-17 |
| [NCT00574873](https://clinicaltrials.gov/study/NCT00574873) | Compare Bosutinib To Imatinib In Subjects With Newly Diagnosed Chronic Phase Philadelphia Chromosome Positive CML | Phase 3 | Completed | 502 | University Witwatersrand and Oncology · Johannesburg Hospital, Department of Medical Oncology · Clinical Haematology Unit - Department of Medicine and 2 more | 2008-02-05 – 2015-05-27 |
| [NCT00982488](https://clinicaltrials.gov/study/NCT00982488) | Long-term Safety of Dasatinib in Patients With Chronic Myelogenous Leukemia or Philadelphia Chromosome Positive Acute Lymphoblastic Leukemia | Phase 2 | Completed | 238 | Local Institution | 2007-10 – 2014-12 |
| [NCT00103844](https://clinicaltrials.gov/study/NCT00103844) | Dasatinib (BMS-354835) Versus Imatinib Mesylate in Subjects With Chronic Myeloid Leukemia | Phase 2 | Completed | 150 | Local Institution | 2005-02 – 2008-03 |
| [NCT01172548](https://clinicaltrials.gov/study/NCT01172548) | Safety and Efficacy Evaluation of Two Year Imatinib Treatment in Adjuvant Gastrointestinal Stromal Tumor (GIST) | Phase 2 | Completed | 132 | Novartis Investigative Site | 2008-08 – 2014-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 7 trials found, 7 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-imatinib-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 38/34/0143 | Gleevec | tablet | Valid |
| 38/34/0144 | Gleevec | tablet | Valid |
| 42/34/0496 | Imavec | capsule | Valid |
| 44/26/0886 | Sunmatin | tablet | Valid |
| 44/26/0887 | Sunmatin | tablet | Valid |

Showing 5 of 26 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-imatinib-1 -->

> **Review correction (2026-11-05)**: Originally stated: "One valid single-ingredient registration is listed. Essential Medicines List status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-imatinib-1 -->

<!-- review:begin za-lf-20261225-imatinib-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Imatinib the data hold 26 registrations, of which 23 are current and 3 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 12 |
| Dosage form | capsule | 4 |
| Dosage form | Fct | 3 |
| Dosage form | tablets | 2 |
| Pharmacological classification | 26. Cytostatic agents | 8 |
| Pharmacological classification | 34 Other | 5 |
| Formulation | Single-ingredient product | 23 |
| Registration holder | Novartis South Africa (Pty) Ltd | 4 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 3 |
| Registration holder | Cipla Medpro (Pty) Ltd | 2 |
| Registration holder | Ranbaxy Pharmaceutical (Pty) Ltd | 2 |
| Registration holder | RX Medicals (Pty) Ltd | 2 |
| Registration holder | Other items: 5 | 10 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 23 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-imatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the Professional Information (PI) warnings and precautions |
| Emetogenicity Classification | Please refer to the Professional Information (PI) warnings and precautions |
| Monitoring Items | Please refer to the PI; haematological parameters (FBC), liver function and renal function are usually reviewed |
| Handling Protection | Please refer to the PI and local cytotoxic drug handling guidance |

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 interacting drugs in total (the first 20 are available here). Two are rated **Major**: eliglustat and naloxegol. Most of the others are rated Moderate, including corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), clarithromycin, cimetidine, aprepitant, morphine, naltrexone, naldemedine, pioglitazone, glimepiride, saxagliptin, lansoprazole, dexlansoprazole and metreleptin.

Package-insert warnings and contraindications were not available for this report. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9994), but no clinical trial or publication directly studies imatinib in heart fibrosarcoma. The mechanistic link is extrapolated from DFSP biology, which does not apply to fibrosarcoma in general.

**To proceed, the following is needed:**
- Direct clinical or preclinical evidence of imatinib activity in cardiac fibrosarcoma (for example case series or tumour molecular profiling for PDGFB/PDGFR dependence)
- Detailed mechanism-of-action data
- Review of the SAHPRA Professional Information for warnings and contraindications
- A safety and interaction-management plan for this patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "One valid single-ingredient registration is listed" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism-of-action data was not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-11-24 | Corrected: "and is registered in South Africa as a single-ingredient capsule." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 23 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 7 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

