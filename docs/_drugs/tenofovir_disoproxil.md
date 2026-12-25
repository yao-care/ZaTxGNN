---
layout: default
title: Tenofovir Disoproxil
parent: Model Prediction Only (L5)
nav_order: 441
drugbank_id: DB00300
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "TENOFOVIR DISOPROXIL"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
description: "Tenofovir Disoproxil: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). In South Africa: 137 SAHPRA registrations (107 valid)"
---

# Tenofovir Disoproxil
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

## Tenofovir Disoproxil: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## One-Sentence Summary

Tenofovir disoproxil is an antiviral originally used to treat chronic hepatitis B virus infection and HIV infection/AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome (a veterinary condition)**,
but there are **0 registered clinical trials** and only **1 publication** directly supporting this prediction, so this is a model-level signal rather than a validated human repurposing opportunity.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 107 of 137; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 137 (valid: 107, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for tenofovir disoproxil: "Tenofovir disoproxil fumarate is an antiviral drug. […] Tenofovir disoproxil fumarate is an acyclic nucleoside phosphonate diester analog of adenosine monophosphate. Tenofovir disoproxil fumarate requires initial diester hydrolysis for conversion to tenofovir and subsequent phosphorylations by cellular enzymes to form tenofovir diphosphate (TFV-DP), an obligate chain terminator." ([DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418), label version 2025-02-18; accessed 2026-11-19.) Based on known information, tenofovir is a nucleotide reverse transcriptase inhibitor, and its efficacy in HIV and hepatitis B is established. Feline immunodeficiency virus (FIV) is a lentivirus whose reverse transcriptase is related to that of HIV, so an antiviral effect is mechanistically plausible.

The single supporting paper (PMID 37112803, 2023) tested a combination of dolutegravir, tenofovir and emtricitabine in FIV-infected cats. It is a veterinary study of a combination regimen, so it does not isolate the effect of tenofovir alone.

Importantly, this is a **veterinary indication**. It is not a new human use and has limited relevance to human drug repurposing in South Africa.

**Other predictions reviewed**

- **Simian immunodeficiency virus infection (rank 2, score 0.9995):** Macaque studies show that tenofovir disoproxil fumarate, alone or with emtricitabine, gave partial to full protection against SIV/SHIV challenge. This supports the mechanism and informed HIV PrEP development. SIV is not a human disease, and its human counterpart (HIV) is already an approved use, so this is not a new indication.
- **Neurodevelopmental disorder with ataxic gait, absent speech and decreased cortical white matter (rank 3, score 0.9995):** No mechanistic link, trials or literature.
- **Obsolete familial combined hyperlipidaemia (rank 4, score 0.9960):** No mechanistic link, trials or literature. The disease term is obsolete in the ontology, and tenofovir has no known lipid-lowering benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For the top-ranked prediction (feline acquired immunodeficiency syndrome):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | Preclinical/veterinary study | Viruses | Evaluated the pharmacokinetics and clinical outcomes of combination antiretroviral therapy (dolutegravir, tenofovir, emtricitabine) in FIV-infected domestic cats |

For the related prediction, simian immunodeficiency virus infection, the most relevant publications are listed below (all animal studies or reviews):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16960777](https://pubmed.ncbi.nlm.nih.gov/16960777/) | 2006 | Animal study | J Infect Dis | Tenofovir disoproxil fumarate gave partial protection against repeated SHIV challenges in macaques |
| [26743846](https://pubmed.ncbi.nlm.nih.gov/26743846/) | 2016 | Animal study | J Infect Dis | Emtricitabine/tenofovir disoproxil fumarate prevented vaginal SHIV infection in macaques with Chlamydia and Trichomonas co-infection |
| [24043812](https://pubmed.ncbi.nlm.nih.gov/24043812/) | 2013 | Animal study | PNAS | A tenofovir disoproxil fumarate-eluting intravaginal ring completely protected macaques from repeated vaginal SHIV challenges |
| [16810108](https://pubmed.ncbi.nlm.nih.gov/16810108/) | 2006 | Animal study | J Acquir Immune Defic Syndr | Oral tenofovir disoproxil fumarate and topical tenofovir GS-7340 tested against repeated oral SIV challenges in infant macaques |
| [12404171](https://pubmed.ncbi.nlm.nih.gov/12404171/) | 2002 | Animal study | J Infect Dis | Topical low-dose tenofovir disoproxil fumarate was tested for protecting infant macaques against oral SIV exposures |
| [23633402](https://pubmed.ncbi.nlm.nih.gov/23633402/) | 2013 | Animal study | J Infect Dis | Oral emtricitabine/tenofovir disoproxil fumarate was tested against a tenofovir-resistant SHIV (K65R) in macaques |
| [14557287](https://pubmed.ncbi.nlm.nih.gov/14557287/) | 2003 | Review | Clin Microbiol Rev | Reviews acyclic nucleoside phosphonates (cidofovir, adefovir, tenofovir) against DNA virus and retrovirus infections |
| [20874040](https://pubmed.ncbi.nlm.nih.gov/20874040/) | 2010 | Review | Pharmacotherapy | Reviews systemic pre-exposure prophylaxis for HIV |
| [22964889](https://pubmed.ncbi.nlm.nih.gov/22964889/) | 2012 | Review | Curr Opin HIV AIDS | Reviews lessons from animal models of antiretroviral prophylaxis |
| [21896911](https://pubmed.ncbi.nlm.nih.gov/21896911/) | 2011 | Clinical (human) | Antimicrob Agents Chemother | Pharmacokinetics and safety of single-dose tenofovir disoproxil fumarate and emtricitabine in HIV-infected pregnant women and their infants |

Note: summaries are based mainly on titles and partial abstracts.

<!-- review:begin za-lt-20261225-tenofovir_disoproxil-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tenofovir Disoproxil is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT07006246](https://clinicaltrials.gov/study/NCT07006246) | Utilizing Private Pharmacies to Initiate High-risk Young Individuals on PrEP in South Africa | Phase 4 | Active Not Recruiting | 1900 | Ezintsha, a division of Wits Health Consortium | 2023-05-19 – 2025-11-30 |
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | Wits HIV CRS · Durban Adult HIV CRS | 2005-05 – 2010-05 |
| [NCT01641367](https://clinicaltrials.gov/study/NCT01641367) | A5288/MULTI-OCTAVE: Management Using Latest Technologies to Optimize Combination Therapy After Viral Failure | Phase 4 | Completed | 545 | University of the Witwatersrand Helen Joseph (WITS HJH) CRS (11101) · Family Clinical Research Unit (FAM-CUR) CRS (8950) · Durban Adult HIV CRS (11201) and 1 more | 2013-02-22 – 2018-12-31 |
| [NCT00055120](https://clinicaltrials.gov/study/NCT00055120) | When to Start Anti-HIV Drugs in Patients With Opportunistic Infections | Phase 4 | Completed | 283 | University of Witwatersrand | 2003-03 – 2007-08 |
| [NCT06485154](https://clinicaltrials.gov/study/NCT06485154) | Post-Injectable Cabotegravir Antiretroviral Salvage Strategy Options Trial | Phase 4 | Recruiting | 100 | Ezintsha, a division of Wits Health Consortium · Africa Health Research Institute (AHRI) · Desmond Tutu Health Foundation | 2024-06-01 – 2026-08-31 |
| [NCT01601899](https://clinicaltrials.gov/study/NCT01601899) | Differences Between Stavudine and Tenofovir Each Combined With Lamivudine and Efavirenz in SA HIV-infected Patients | Phase 4 | Terminated | 60 | Themba Lethu Clinic, Helen Joseph Hospital, Auckland Park | 2008-10 – 2010-12 |
| [NCT07071623](https://clinicaltrials.gov/study/NCT07071623) | A Study of MK-8527 to Prevent Human Immunodeficiency Virus Type 1 (HIV-1) (MK-8527-010) | Phase 3 | Recruiting | 4580 | Synergy Biomed Research Institute ( Site 0040) · Foundation For Professional Development ( Site 0031) · Josha Research ( Site 0045) and 18 more | 2025-11-10 – 2027-10-18 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Soweto IMPAACT CRS · Shandukani Research CRS · Durban Paediatric HIV CRS and 2 more | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | Soweto HPTN CRS · Wits Helen Joseph Hospital CRS (Wits HJH CRS) | 2005-02 – 2015-05 |
| [NCT01386294](https://clinicaltrials.gov/study/NCT01386294) | Safety and Effectiveness of Tenofovir Gel in the Prevention of Human Immunodeficiency Virus (HIV-1) Infection in Women and the Effects of Tenofovir Ge… | Phase 3 | Completed | 2059 | MatCH Edendale Research Center · Desmond Tutu HIV Centre / University of Cape Town · Perinatal HIV Research Unit / University of the Witwatersrand and 6 more | 2011-10 – 2014-08 |
| [NCT06250504](https://clinicaltrials.gov/study/NCT06250504) | Long-Acting HIV Pre-Exposure Prophylaxis Integrated With Sexual and Reproductive Health - cRCT | Phase 3 | Recruiting | 2052 | Africa Health Research Institute | 2024-02-27 – 2026-10 |
| [NCT03122262](https://clinicaltrials.gov/study/NCT03122262) | ADVANCE Study of DTG + TAF + FTC vs DTG + TDF + FTC and EFV + TDF+FTC in First-line Antiretroviral Therapy | Phase 3 | Completed | 1110 | Shandukani Research Centre · Charlotte Maxeke Johannesburg Academic Hospital · Sunnyside Office Park and 1 more | 2017-01-16 – 2022-07-29 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 53 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-tenofovir_disoproxil-1 -->

## South Africa Market Information

Tenofovir disoproxil is widely registered in South Africa. Approved indication text is not available in the data compiled for this report. Essential Medicines List (EML) status could not be confirmed from the data compiled for this report.

<!-- review:begin za-lic-20261105-tenofovir_disoproxil-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Tenofovir disoproxil is widely registered in South Africa, with 18 valid registrations (all single-ingredient entries, none cancelled). Approved indication text is not available in the data compiled for this report." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-tenofovir_disoproxil-1 -->

<!-- review:begin za-lic-20261105-tenofovir_disoproxil-2 -->

> **Review correction (2026-11-05)**: Originally stated: "The remaining 13 registrations include Imavec (capsule), Tenemine, Tencitab, Adco emtevir, Tenofovir Winthrop, Ranega, Luvigen, Hetripco, Delstrigo, Milutin, Teevir and Triovir, plus one topical gel entry (Xamiol). These registrations should be verified against the SAHPRA register, because the topical gel entry appears unusual for tenofovir." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-tenofovir_disoproxil-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 43/20.2.8/0181 | Aspen tenofovir | tablet | Valid |
| 44/20.2.8/332 | Adco tenofovir | tablet | Valid |
| 45/20.2.8/0825 | Ricovir | tablet | Valid |
| 46/20.2.8/0019 | Hetero tenofovir | tablet | Valid |
| 46/20.2.8/0040 | Tenofovir Winthrop | Fct | Valid |

Showing 5 of 137 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-tenofovir_disoproxil-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Tenofovir Disoproxil the data hold 137 registrations, of which 107 are current and 30 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 74 |
| Dosage form | Fct | 31 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 74 |
| Formulation | Combination product | 98 |
| Formulation | Single-ingredient product | 9 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 18 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 12 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 12 |
| Registration holder | Adcock Ingram Limited | 9 |
| Registration holder | Cipla Medpro Manufacturing (Pty) Ltd | 6 |
| Registration holder | Other items: 24 | 47 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 107 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-tenofovir_disoproxil-1 -->

## Safety Considerations

Label-based warnings, contraindications and drug interaction data are not available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

The TxGNN knowledge graph links tenofovir disoproxil to the following conditions as contraindication-type associations (these are model-level associations, not label text, and should be confirmed against the PI):

- **Renal:** kidney disease, Fanconi renotubular syndrome, hypophosphataemia, osteomalacia, rickets
- **Hepatic and metabolic:** liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, lactic acidosis, gallbladder disease, hypertriglyceridaemia, obesity
- **Co-infection:** chronic hepatitis C virus infection
- **Cardiac conduction:** long QT syndrome, torsades de pointes
- **Neuropsychiatric:** epilepsy, anxiety disorder, dysthymic disorder, delusional disorder, paranoid schizophrenia

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top predicted indication is a veterinary disease supported by one combination-therapy study in cats and no registered trials. The related SIV evidence is animal-only and reflects HIV, which is already an approved use. No genuinely new human indication is supported by the data compiled for this report.

**To proceed, the following is needed:**
- Retrieve the SAHPRA Professional Information (warnings, contraindications, approved indications), which is a blocking gap for safety screening
- Detailed mechanism of action data, for example from DrugBank
- A clear decision on whether veterinary indications are in scope for this programme; if not, re-screen for human indications
- Review of the lower-ranked predictions for plausible human indications, since ranks 3 and 4 currently have no supporting evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 18 valid registrations (all single-ingredient entries, none cancelled)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "The remaining 13 registrations include Imavec (capsule), Tenemine, Tencitab, Adco emtevir, Tenofovir Winthrop, Ranega, Luvigen, Hetripco, De" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418) |
| 2026-12-25 | Registration facts for South Africa (counted over 107 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

