---
layout: default
title: Cefazolin
parent: Model Prediction Only (L5)
nav_order: 102
evidence_level: L5
indication_count: 8
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-11-20
description: "Cefazolin: predicted new indication infectious otitis media (evidence level L5). In South Africa: 29 SAHPRA registrations (24 valid)"
---

# Cefazolin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Cefazolin: first-generation cephalosporin (cell wall synthesis inhibitor) → infectious otitis media (infectious otitis media)
{: .text-alpha }

Note: the page language is English, so the main prediction name is written once, without parentheses: infectious otitis media.

## One-Sentence Summary

Cefazolin is a first-generation cephalosporin antibiotic that inhibits bacterial cell wall synthesis.
The TxGNN model predicts it may be useful for **infectious otitis media**,
but **no clinical trials** and only **2 loosely related publications** (a review and a case report) are currently available, and neither directly tests cefazolin for this disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | infectious otitis media |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 24 of 29; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 29 (valid: 24, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for cefazolin: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), label version 2026-08-31; accessed 2026-11-19.) Cefazolin is a first-generation cephalosporin. Drugs of this class bind penicillin-binding proteins and block bacterial cell wall synthesis. They are active against gram-positive cocci such as streptococci and methicillin-susceptible *Staphylococcus aureus* (MSSA), which are plausible pathogens in otitis media.

The prediction is best read as a class-level extension of cefazolin's antibacterial activity. It has important limits. Cefazolin has poor activity against *Haemophilus influenzae* and *Moraxella catarrhalis*, two of the most common otitis media pathogens. It is also available only as an injection, with no oral form, which makes it a poor fit as a standard otitis media agent.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Case report | Ann Otol Rhinol Laryngol | Ceftazidime-cefazolin empiric therapy in a child with Gradenigo syndrome, a rare complication of acute otitis media (petrous apicitis). This concerns a complication, not otitis media itself. |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Review | Clin Pharm | Stevens-Johnson syndrome case and literature review. Otitis media appears only as a background illness in the patient and cefazolin is not evaluated for it. |

Neither publication tests cefazolin for infectious otitis media itself, so this evidence is indirect.

<!-- review:begin za-lt-20261225-cefazolin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Cefazolin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT05137119](https://clinicaltrials.gov/study/NCT05137119) | Staphylococcus Aureus Network Adaptive Platform Trial | Phase 4 | Recruiting | 8000 | Charlotte Maxeke Johannesburg Academic Hospital · Helen Joseph Hospital · Rahima Moosa Mother and Child Hospital | 2022-02-16 – 2030-12-31 |
| [NCT01479283](https://clinicaltrials.gov/study/NCT01479283) | Prophylactic Antibiotic Regimens in Tumor Surgery (PARITY) | Phase 3 | Completed | 602 | Grey's Hospital | 2013-01 – 2021-03 |
| [NCT01400867](https://clinicaltrials.gov/study/NCT01400867) | Safety and Efficacy Study of Ceftaroline Versus a Comparator in Pediatric Subjects With Complicated Skin Infections | Phase 2/3 | Completed | 163 | Investigational Site - Cape Town 1 · Investigational Site - Cape Town 2 · Investigational Site - Cape Town 3 and 1 more | 2011-12 – 2014-07 |
| [NCT03723551](https://clinicaltrials.gov/study/NCT03723551) | Study to Assess Safety, Tolerability and Efficacy of Afabicin in The Treatment of Participants With Bone or Joint Infection Due to Staphylococcus | Phase 2 | Terminated | 67 | Worthwhile Clinical Trials, Lakeview Hospital · Clinical Research Unit, University of Pretoria · Global Clinical Trials (Pty) Ltd | 2019-02-20 – 2025-04-23 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-cefazolin-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 30/20.1.1/0332 | Ranzol 500 Injection | injection | Valid |
| 31/20.1.1/0675 | Cefazolin 500Mg Oethmaan | injection | Valid |
| 31/20.1.1/0676 | Cefazolin 1G Oethmaan | injection | Valid |
| 36/20.1.1/0259 | Sabax cefazolin powder for injection | injection | Valid |
| 36/20.1.1/0260 | Sabax Cefazolin 1G Injection | powder | Valid |

Showing 5 of 29 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-cefazolin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Cefazolin the data hold 29 registrations, of which 24 are current and 5 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | vial | 12 |
| Dosage form | injection | 11 |
| Dosage form | powder | 1 |
| Pharmacological classification | 20.1.1 Broad and medium spectrum antibiotics | 22 |
| Formulation | Single-ingredient product | 22 |
| Formulation | Combination product | 2 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 6 |
| Registration holder | Oethmaan Biosims (Pty) Ltd | 2 |
| Registration holder | Adcock Ingram Critical Care (Pty) Ltd | 2 |
| Registration holder | ACINO PHARMA (PTY) LTD | 2 |
| Registration holder | Fresenius Kabi South Africa (Pty) Ltd | 2 |
| Registration holder | Other items: 5 | 8 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 24 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-cefazolin-1 -->

## Safety Considerations

- **Drug Interactions**: Interaction screening returned 100 records. Moderate-level interactions include the aminoglycosides kanamycin, neomycin and streptomycin, and picosulfuric acid. Other listed interactions (for example amphotericin B, mannitol, acetylsalicylic acid, metformin and morphine) have no severity grading.

Label-based warnings and contraindications were not available. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is high (0.9944), but no clinical trial or publication directly studies cefazolin in infectious otitis media, so evidence stays at L5. Cefazolin's spectrum misses key otitis media pathogens and it has no oral form, so the clinical fit is weak.

**To proceed, the following is needed:**
- Direct clinical or microbiological data on cefazolin in infectious otitis media, including local susceptibility data from South Africa
- Mechanism-of-action data and a review of the SAHPRA Professional Information for warnings and contraindications
- A clear clinical niche (for example, severe or complicated infection needing intravenous therapy) where cefazolin would add value over current standard agents

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-25 | Registration facts for South Africa (counted over 24 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

