---
layout: default
title: Rivaroxaban
parent: Model Prediction Only (L5)
nav_order: 406
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Rivaroxaban: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Not available"
monitor_inn: "Rivaroxaban"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
---

# Rivaroxaban
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Rivaroxaban: From Anticoagulation (Indication Not Listed in Registration Data) to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Rivaroxaban is a direct Factor Xa inhibitor and an oral anticoagulant. The registration data compiled for this report do not state its approved indication.
The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but there are **no registered clinical trials** and only **4 publications** (reviews, a cohort study and a case report), none of which show that rivaroxaban treats the disease.
This prediction is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (the approved indication text in the SAHPRA registrations is empty) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 109 of 119; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 119 (valid: 109, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

<!-- review:begin za-lic-20261124b-rivaroxaban-1 -->

> **Review correction (2026-11-24)**: Originally stated: "(the approved indication text in both SAHPRA registrations is empty)" Corrected: the number of registrations stated in this cell did not match the SAHPRA registration data as of 2026-11-23; the number was removed (the product description was checked against every registration). The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-rivaroxaban-1 -->

## Why is This Prediction Reasonable?

Rivaroxaban is a direct Factor Xa inhibitor. It blocks a key step in the coagulation cascade and thereby reduces thrombin generation. This description is based on the drug's known class. According to the Mechanism of Action section of the US FDA-approved prescribing information for rivaroxaban: "XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610), label version 2026-09-10; accessed 2026-11-19.)

Rheumatoid arthritis involves chronic inflammation and a prothrombotic state, with increased thrombin generation and a higher risk of venous thromboembolism (VTE). This gives a plausible but **indirect** link to anticoagulation. Rivaroxaban might address the thrombotic comorbidity, but there is no evidence it would treat the underlying autoimmune disease. The very high TxGNN score is a computational prediction and is not supported by clinical data.

## Clinical Trial Evidence

Currently no related clinical trials registered for rheumatoid arthritis.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | Review of lower extremity VTE diagnosis and treatment. Recurrent VTE occurs in 20% to 36% of patients within 10 years. It is not specific to rheumatoid arthritis. |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Review | La Revue de medecine interne | Thrombin generation assay can detect hypercoagulability in autoimmune diseases. It supports the thrombotic-risk link and does not evaluate rivaroxaban. |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohort | PloS one | Adherence to rivaroxaban vs apixaban in non-valvular atrial fibrillation. Not relevant to rheumatoid arthritis. |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Case report | Cureus | An 88-year-old woman with rheumatoid arthritis on oral steroids had recurrent embolic events despite anticoagulation for atrial fibrillation. It is a comorbidity report, not evidence of efficacy. |

<!-- review:begin za-lt-20261225-rivaroxaban-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Rivaroxaban is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01776424](https://clinicaltrials.gov/study/NCT01776424) | Rivaroxaban for the Prevention of Major Cardiovascular Events in Coronary or Peripheral Artery Disease | Phase 3 | Completed | 27395 | Pinelands · Port Elizabeth · Bloemfontein and 5 more | 2013-02-28 – 2021-06-15 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Bloemfontein Free State · Bloemfontein Orange Free State · Cape Town and 10 more | 2006-12 – 2010-09 |
| [NCT02111564](https://clinicaltrials.gov/study/NCT02111564) | A Study of Rivaroxaban (JNJ-39039039) on the Venous Thromboembolic Risk in Post-Hospital Discharge Patients | Phase 3 | Completed | 12024 | Bellville · Bloemfontein · Cape Town and 11 more | 2014-01-07 – 2018-05-03 |
| [NCT00571649](https://clinicaltrials.gov/study/NCT00571649) | Venous Thromboembolic Event (VTE) Prophylaxis in Medically Ill Patients | Phase 3 | Completed | 8101 | Bloemfontein · Johannesburg · Kempton Park and 7 more | 2007-12 – 2010-11 |
| [NCT02313909](https://clinicaltrials.gov/study/NCT02313909) | Rivaroxaban Versus Aspirin in Secondary Prevention of Stroke and Prevention of Systemic Embolism in Patients With Recent Embolic Stroke of Undetermine… | Phase 3 | Terminated | 7213 | Cape Town · Somerset West · Durban | 2014-12-23 – 2018-02-15 |
| [NCT04324463](https://clinicaltrials.gov/study/NCT04324463) | Anti-Coronavirus Therapies to Prevent Progression of Coronavirus Disease 2019 (COVID-19) Trial | Phase 3 | Completed | 6667 | Tiervlei Trial Centre · University of Cape Town- Groote Schuur Hospital · TASK Eden | 2020-04-21 – 2022-12-30 |
| [NCT01877915](https://clinicaltrials.gov/study/NCT01877915) | A Study to Assess the Effectiveness and Safety of Rivaroxaban in Reducing the Risk of Death, Myocardial Infarction or Stroke in Participants With Hear… | Phase 3 | Completed | 5081 | Bloemfontein · Cape Town · Centurion and 4 more | 2013-09-10 – 2018-04-19 |
| [NCT00439777](https://clinicaltrials.gov/study/NCT00439777) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Pulmonary Embolism - The EINSTEIN PE Study | Phase 3 | Completed | 4833 | Johannesburg · Pretoria · Roodepoort and 3 more | 2007-03 – 2011-12 |
| [NCT02832544](https://clinicaltrials.gov/study/NCT02832544) | INVestIgation of rheumatiC AF Treatment Using Vitamin K Antagonists, Rivaroxaban or Aspirin Studies, Non-Inferiority | Phase 3 | Completed | 4565 | Nelson Mandela Academic Hospital · Charlotte Maxeke Academic Hospital · Sefako Makgatho Health Sciences University and 5 more | 2016-08-22 – 2022-08-18 |
| [NCT00329628](https://clinicaltrials.gov/study/NCT00329628) | Rivaroxaban (10mg) Given Once Daily in Patients Undergoing Total Hip Replacement Compared to Enoxaparin | Phase 3 | Completed | 4541 | Pretoria · Somerset West · Worcester | 2006-02 – 2007-03 |
| [NCT00440193](https://clinicaltrials.gov/study/NCT00440193) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Deep Vein Thrombosis - The EINSTEIN DVT Study | Phase 3 | Completed | 3449 | Cape Town · Johannesburg · Pretoria and 2 more | 2007-03 – 2010-04 |
| [NCT02064439](https://clinicaltrials.gov/study/NCT02064439) | Reduced-dosed Rivaroxaban in the Long-term Prevention of Recurrent Symptomatic VTE(Venous Thromboembolism) | Phase 3 | Completed | 3365 | Johannesburg · Pretoria · Pretoria West and 3 more | 2014-03-05 – 2016-11-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 20 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-rivaroxaban-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 42/8.2/1046 | Xarelto | tablet | Valid |
| 46/8.2/0111 | Xarelto | tablet | Valid |
| 46/8.2/0112 | Xarelto | tablet | Valid |
| 50/8.2/2019 | Ixarola 20 | Fct | Valid |
| 50/8.2/9017 | Ixarola 10 | Fct | Valid (status not confirmed by SAHPRA) |

Showing 5 of 119 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status could not be determined from the data compiled for this report.

<!-- review:begin za-lf-20261225-rivaroxaban-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Rivaroxaban the data hold 119 registrations, of which 109 are current and 10 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 64 |
| Dosage form | Fct | 45 |
| Pharmacological classification | 8.2 Anticoagulants | 27 |
| Formulation | Single-ingredient product | 109 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 12 |
| Registration holder | Viatris South Africa (Pty) Ltd | 9 |
| Registration holder | Cipla Medpro (Pty) Ltd | 8 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 6 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 6 |
| Registration holder | Other items: 16 | 66 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 109 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-rivaroxaban-1 -->

## Safety Considerations

**Knowledge-graph contraindication signals** (from drug-disease edges in the TxGNN knowledge graph, not from label text): liver failure, kidney disease, pyoureter, liver disease, gallbladder disease and blood coagulation disease.

**Drug Interactions**: 100 interactions were recorded. Those listed below are from the first 20 reviewed.
- **Major**: acetylsalicylic acid (aspirin), cobicistat, deferasirox, ibritumomab tiuxetan, tositumomab (I-131).
- **Moderate**: aprepitant, dexamethasone, cimetidine, clarithromycin, eliglustat, miconazole, clotrimazole, dexfenfluramine, fenfluramine, rolapitant, sibutramine, troglitazone, iodide I-131, iodide I-123, sugammadex.

Patients with rheumatoid arthritis often take corticosteroids and NSAIDs or aspirin, so bleeding risk with concomitant use needs particular attention.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for rheumatoid arthritis is supported only by the model score (L5). There are no registered trials, and the literature does not show disease-modifying benefit. The only plausible role is managing thrombotic comorbidity, which is already covered by existing anticoagulant indications.

**To proceed, the following is needed:**
- SAHPRA Professional Information (approved indications, warnings and contraindications), which is currently missing
- Mechanism-of-action data
- Clinical or preclinical evidence of benefit in rheumatoid arthritis, beyond thrombosis prevention
- A bleeding-risk assessment for patients on concomitant corticosteroids, NSAIDs or aspirin

---

### Note on Other Predicted Indications

Other predictions for this drug were also reviewed and all are recommended as **Hold**:

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|
| Gout | 0.9951 | L5 | No credible mechanistic link. The retrieved literature is unrelated. |
| HIV infectious disease | 0.9917 | L4 | Literature covers rivaroxaban as an anticoagulant in people with HIV and its interactions with ritonavir- or cobicistat-boosted antiretrovirals. There is no evidence of antiviral activity. The one registered trial (NCT00786422) is a VTE study, not an HIV study. This is highly relevant to South Africa because of HIV prevalence, and it is a safety concern, not a repurposing signal. |
| Brachydactyly-syndactyly syndrome | 0.9910 | L5 | No data. |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "The data compiled for this report contain no detailed mechanism-of-action entry, so this description is based on the drug's known class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610) |
| 2026-11-24 | Corrected: "(the approved indication text in both SAHPRA registrations is empty)" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 109 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

