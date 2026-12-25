---
layout: default
title: Clopidogrel
parent: Model Prediction Only (L5)
nav_order: 139
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Clopidogrel: predicted new indication Migraine with brainstem aura (evidence level L5). Approved use: Acute coronary syndrome"
monitor_inn: "Clopidogrel"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "rheumatoid arthritis"]
---

# Clopidogrel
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

## Clopidogrel: From Acute Coronary Syndrome to Migraine with Brainstem Aura
{: .text-alpha }

## One-Sentence Summary

Clopidogrel is an antiplatelet (P2Y12 inhibitor) medicine, originally used for acute coronary syndrome, intracranial embolism and ST-elevation myocardial infarction.
The TxGNN model predicts it may be effective for **migraine disorder** (the top-ranked prediction, migraine with brainstem aura, is a subtype with no dedicated trials). Supporting this direction are **6 registered clinical trials** and **about 20 publications**, including a recent multicentre randomised trial. Most of this evidence comes from patients with patent foramen ovale (PFO) or atrial septal defect (ASD) closure, not from unselected migraine.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acute coronary syndrome; intracranial embolism; ST-elevation myocardial infarction (SAHPRA indication text is not available in the data compiled for this report) |
| Predicted New Indication | Migraine with brainstem aura (rank 1, TxGNN); migraine disorder (rank 2) is evaluated in detail below because it has the strongest evidence |
| TxGNN Prediction Score | 0.9944 (migraine with brainstem aura); 0.9944 (migraine disorder) |
| Evidence Level | L5 (migraine disorder); L3 (migraine with brainstem aura) |
| South Africa Market Status | Marketed (valid licences: 30 of 36) |
| Number of SAHPRA Registrations | 36 (valid: 30) |
| Recommended Decision | Proceed with Guardrails (migraine disorder in PFO-related migraine, research setting only) |

**Other predictions in the top 10.** Osteoarthritis, tendinitis, idiopathic granulomatous myositis, myositis fibrosa, rheumatoid arthritis, osteoarthritis susceptibility, pseudoachondroplasia and fibromyalgia have little or no supporting evidence (L4–L5). All are rated **Hold**. For rheumatoid arthritis, the literature includes reports of clopidogrel-associated inflammatory arthritis, which is a safety signal against use. For osteoarthritis, a propensity-matched study suggests ticagrelor, not clopidogrel, is associated with lower risk.

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for clopidogrel: "Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227), label version 2025-05-30; accessed 2026-11-19.) Clopidogrel is known to be a P2Y12 platelet inhibitor. Its efficacy in preventing thrombotic events in acute coronary syndrome and ischaemic cerebrovascular disease is established.

The migraine link is based on a platelet and right-to-left shunt hypothesis. In people with PFO or a septal device, paradoxical microemboli or platelet-derived vasoactive substances (such as serotonin) may trigger cortical spreading depression. P2Y12 inhibition may reduce platelet activation and so reduce migraine attacks. Preclinical papers also describe P2Y12 receptor involvement in migraine models in mice.

This rationale applies mainly to migraine with aura in patients with PFO. It has not been shown for brainstem aura specifically, and effects in unselected migraine are unproven. Results across studies are heterogeneous.

## Clinical Trial Evidence

Trials below relate to migraine disorder.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05546320](https://clinicaltrials.gov/study/NCT05546320) (COMPETE) | Phase 2 | Completed | 1000 | Anticoagulation vs antiplatelet vs standard migraine medication in migraine with PFO; published as a BMJ trial |
| [NCT00799045](https://clinicaltrials.gov/study/NCT00799045) (CANOA) | Phase 4 | Completed | 220 | Clopidogrel added to aspirin to prevent new-onset migraine after transcatheter ASD closure |
| [NCT02938182](https://clinicaltrials.gov/study/NCT02938182) | Phase 4 | Unknown | 50 | Clopidogrel prophylaxis in migraine with right-to-left shunt; small, status uncertain |
| [NCT04946734](https://clinicaltrials.gov/study/NCT04946734) (SPRING) | Phase 3 | Active, not recruiting | 440 | PFO closure vs medicine for migraine; indirect support only (device trial) |
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | Completed | 664 | PFO closure vs anticoagulants vs antiplatelets for stroke recurrence; migraine is not the primary endpoint |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | N/A | Terminated | 7 | Septal occluder device study, stopped after 7 participants; no clopidogrel-specific evidence |

No trials are registered for migraine with brainstem aura. No SANCTR or PACTR identifiers were found in the data compiled for this report.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42526943](https://pubmed.ncbi.nlm.nih.gov/42526943/) | 2026 | RCT (multicentre, open label) | BMJ | Antithrombotic treatment for migraine prevention in patients with PFO (COMPETE) |
| [26551304](https://pubmed.ncbi.nlm.nih.gov/26551304/) | 2015 | RCT | JAMA | Clopidogrel plus aspirin vs aspirin alone for migraine after transcatheter ASD closure (CANOA) |
| [32965476](https://pubmed.ncbi.nlm.nih.gov/32965476/) | 2021 | RCT follow-up | JAMA Cardiology | One-year CANOA results, including outcomes after clopidogrel was stopped at 3 months |
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | RCT (pilot) | Cephalalgia | Pilot randomised study of clopidogrel as migraine prophylaxis |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | Systematic review | Headache | Reviews the role of antithrombotic drugs in migraine prevention |
| [40144614](https://pubmed.ncbi.nlm.nih.gov/40144614/) | 2025 | Systematic review | Indian J Thorac Cardiovasc Surg | Incidence and management of new-onset headache after transcatheter ASD closure |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | Cohort | J Investig Med | Clopidogrel 75 mg/day added to existing prophylaxis in drug-refractory migraine with PFO |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Retrospective review | Neurology | Off-label thienopyridine therapy in migraineurs with PFO |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | Retrospective review | Cephalalgia | Clopidogrel as primary therapy for migraineurs with right-to-left shunt |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | Cohort | Heart | Clopidogrel reduced migraine with aura after closure of PFO and ASD |

The abstracts available in the data compiled for this report are truncated and do not give effect sizes. Please read the full papers before drawing conclusions about the size or direction of benefit in each study.

<!-- review:begin za-lt-20261225-clopidogrel-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Clopidogrel is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00153062](https://clinicaltrials.gov/study/NCT00153062) | PRoFESS - Prevention Regimen For Effectively Avoiding Second Strokes | Phase 4 | Completed | 20332 | 9.159.2060 Boehringer Ingelheim Investigational Site · 9.159.2056 Boehringer Ingelheim Investigational Site · 9.159.2057 Boehringer Ingelheim Investigational Site and 4 more | 2003-08 |
| [NCT00335452](https://clinicaltrials.gov/study/NCT00335452) | Clopidogrel Optimal Loading Dose Usage to Reduce Recurrent EveNTs/Optimal Antiplatelet Strategy for InterventionS | Phase 3 | Completed | 25086 | Sanofi-Aventis Administrative Office | 2006-06 – 2009-09 |
| [NCT00391872](https://clinicaltrials.gov/study/NCT00391872) | A Comparison of Ticagrelor (AZD6140) and Clopidogrel in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 18624 | Research Site | 2006-10 – 2009-03 |
| [NCT00050817](https://clinicaltrials.gov/study/NCT00050817) | Clopidogrel for High Atherothrombotic Risk and Ischemic Stabilization, Management and Avoidance (CHARISMA) | Phase 3 | Completed | 15603 | Sanofi-aventis Administrative Office | 2002-10 – 2005-08 |
| [NCT00699998](https://clinicaltrials.gov/study/NCT00699998) | A Comparison of Prasugrel and Clopidogrel in Acute Coronary Syndrome Subjects | Phase 3 | Completed | 9326 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-06 – 2012-04 |
| [NCT00249873](https://clinicaltrials.gov/study/NCT00249873) | Atrial Fibrillation Clopidogrel Trial With Irbesartan for Prevention of Vascular Events (ACTIVE A) | Phase 3 | Completed | 7554 | Sanofi-Aventis Administrative Office | 2003-06 – 2009-03 |
| [NCT00243178](https://clinicaltrials.gov/study/NCT00243178) | Atrial Fibrillation Clopidogrel Trial With Irbesartan for Prevention of Vascular Events (ACTIVE W) | Phase 3 | Terminated | 6706 | Sanofi-Aventis Administrative Office | 2003-07 – 2005-09 |
| [NCT00714961](https://clinicaltrials.gov/study/NCT00714961) | Clopidogrel as Adjunctive Reperfusion Therapy - Thrombolysis in Myocardial Infarction | Phase 3 | Completed | 3491 | sanofi-aventis South Africa | 2003-02 – 2005-01 |
| [NCT01830543](https://clinicaltrials.gov/study/NCT01830543) | A Study Exploring Two Strategies of Rivaroxaban (JNJ39039039; BAY-59-7939) and One of Oral Vitamin K Antagonist in Patients With Atrial Fibrillation W… | Phase 3 | Completed | 2124 | Cape Town · Centurion · Linksfield West, Johannesburg and 1 more | 2013-05-10 – 2016-07-28 |
| [NCT00396877](https://clinicaltrials.gov/study/NCT00396877) | Efficacy And Safety Of Clopidogrel In Neonates /Infants With Systemic To Pulmonary Artery Shunt Palliation | Phase 3 | Completed | 906 | Sanofi-Aventis Administrative Office | 2006-11 – 2010-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-clopidogrel-1 -->

## South Africa Market Information

Approved indication text and manufacturer details are not available in the data compiled for this report. Essential Medicines List (EML) status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-clopidogrel-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Three valid single-ingredient registrations are on record. Approved indication text and manufacturer details are not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-clopidogrel-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 41/8.2/0051 | Clopiwin | tablet | Valid |
| 41/8.2/0146 | Mistro | tablet | Valid |
| 42/8.2/0128 | Clopidogrel 75 mg pd | tablet | Valid |
| 42/8.2/0250 | Clopidogrel unicorn | tablet | Valid |
| 42/8.2/1085 | Closolve | tablet | Valid |

Showing 5 of 36 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-clopidogrel-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Clopidogrel the data hold 36 registrations, of which 30 are current and 6 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 24 |
| Dosage form | Fct | 5 |
| Dosage form | capsule | 1 |
| Pharmacological classification | 8.2 Anticoagulants | 20 |
| Formulation | Single-ingredient product | 22 |
| Formulation | Combination product | 8 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 4 |
| Registration holder | Sanofi-Aventis South Africa (Pty) Ltd | 3 |
| Registration holder | Pharma Dynamics (Pty) Ltd | 3 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Zydus Healthcare (Pty) Ltd | 2 |
| Registration holder | Other items: 14 | 16 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 30 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-clopidogrel-1 -->

## Safety Considerations

**Contraindication signals from the knowledge graph (not label text):** acute liver failure, hepatitis, blood coagulation disease, injury, thrombocytopenic purpura, active peptic ulcer disease and intracranial haemorrhage.

**Drug interactions (100 recorded; examples):**
- **Major:** rabeprazole, omeprazole, esomeprazole (proton pump inhibitors, which may reduce clopidogrel activation), pioglitazone, loperamide, repaglinide.
- **Moderate:** acetylsalicylic acid, morphine, bupropion, cimetidine, clarithromycin, lansoprazole, pantoprazole, fenfluramine, dexfenfluramine, sibutramine, opium, eluxadoline.
- **Minor:** dexlansoprazole, glimepiride.

**Context-specific concerns:**
- Bleeding risk must be weighed against a non-life-threatening condition such as migraine.
- The literature includes case reports of bleeding with clopidogrel combinations (haemarthrosis, intracerebral haemorrhage with celecoxib) and of agranulocytosis with metamizole.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails** (migraine disorder in PFO-related migraine, within a research or specialist-supervised setting only). **Hold** for all other predicted indications.

**Rationale:**
- Migraine in patients with PFO or after ASD closure has randomised evidence, including CANOA, a pilot RCT and a recent multicentre trial. Results are heterogeneous, the populations are narrow, and benefit in unselected migraine is unproven.
- The top-ranked prediction, brainstem aura, has no dedicated trials, and the remaining predictions have little or no supporting evidence.
- Bleeding risk, and the fact that the SAHPRA label safety data is missing from the data compiled for this report, call for caution.

**To proceed, the following is needed:**
- SAHPRA package insert warnings, contraindications and approved indications. These are currently missing, and the lack of them blocks formal safety screening.
- Mechanism-of-action data from DrugBank.
- Full-text review of the COMPETE and CANOA trials to confirm effect sizes and bleeding outcomes.
- Defined patient selection criteria (for example, migraine with aura and confirmed PFO) and a bleeding-risk assessment.
- A check of local relevance, including the prevalence of PFO-related migraine in South Africa, and review of any relevant SANCTR or PACTR registrations.
- Guidance on avoiding interacting drugs, especially proton pump inhibitors.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Three valid single-ingredient registrations are on record" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |
| 2026-12-25 | Registration facts for South Africa (counted over 30 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

