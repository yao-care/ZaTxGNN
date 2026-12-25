---
layout: default
title: Atazanavir
parent: Model Prediction Only (L5)
nav_order: 48
evidence_level: L5
indication_count: 4
monitor_inn: "ATAZANAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-11-24
description: "Atazanavir: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV infection and AIDS"
---

# Atazanavir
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

## Atazanavir: From HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Atazanavir is an HIV-1 protease inhibitor, recorded in the knowledge graph for HIV infection and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus (SIV) infection**, but there are **0 clinical trials** and only **1 publication** (a 2010 macaque study of combination antiretroviral therapy). This is an animal-model finding, not a new human indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infection and AIDS (relation recorded in the knowledge graph; SAHPRA licence indication text is not available) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 14 of 35) |
| Number of SAHPRA Registrations | 35 (valid: 14) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Atazanavir is an HIV-1 protease inhibitor. According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for atazanavir: "Atazanavir is an HIV-1 antiretroviral drug. […] Atazanavir (ATV) is an azapeptide HIV-1 protease inhibitor (PI). The compound selectively inhibits the virus-specific processing of viral Gag and Gag-Pol polyproteins in HIV-1-infected cells, thus preventing formation of mature virions." ([DailyMed: Reyataz (atazanavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=165cff62-b284-4a27-a65d-9ec8a5bfcdd8), label version 2024-12-05; accessed 2026-11-19.) The drug class is well known. Protease inhibitors block cleavage of viral polyproteins, which prevents the production of mature, infectious virus particles.

SIV is a lentivirus closely related to HIV and has a homologous protease, so antiretroviral activity is biologically plausible. SIV infection in macaques is a standard animal model of HIV. The prediction therefore largely reflects the drug's existing HIV use rather than a genuinely new human indication.

The only cited study (PMID 20497048) tested combination antiretroviral therapy (HAART) in SIV-infected macaques. Atazanavir was likely one component, and its independent contribution cannot be separated. The study does not directly establish atazanavir's effect on SIV, so the evidence level is capped at L5 under the rules (a study that directly tests the drug against the predicted disease is required for L4 or above).

Other predictions in the list are weaker:
- **Feline acquired immunodeficiency syndrome** (score 0.9998): a veterinary indication with no trials or literature. HIV and FIV proteases differ in substrate specificity and respond differently to HIV protease inhibitors.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9998): no mechanistic link and no evidence. Likely a TxGNN model (deep learning) artifact.
- **Obsolete familial combined hyperlipidemia** (score 0.9982): the ontology term is obsolete, and atazanavir is not known to treat hyperlipidemia. It should be treated as a computational artifact.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20497048](https://pubmed.ncbi.nlm.nih.gov/20497048/) | 2010 | Animal study (non-human primate) | The Journal of Infectious Diseases | In SIV-infected macaques given HAART, central nervous system viral replication and inflammation were reduced, but viral DNA persisted. The drug's individual contribution is not separable. |

---

<!-- review:begin za-lt-20261225-atazanavir-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Atazanavir is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | Wits HIV CRS · Durban Adult HIV CRS | 2005-05 – 2010-05 |
| [NCT01691794](https://clinicaltrials.gov/study/NCT01691794) | Safety Sudy of Atazanavir Boosted With Ritonavir in the Treatment of HIV Infection in Pediatric Patients | Phase 4 | Completed | 108 | Local Institution | 2012-11-30 – 2017-02-20 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | Soweto HPTN CRS · Wits Helen Joseph Hospital CRS (Wits HJH CRS) | 2005-02 – 2015-05 |
| [NCT01003990](https://clinicaltrials.gov/study/NCT01003990) | Roll-Over Protocol To Provide Atv And/Or Truvada For Extended Access | Phase 3 | Completed | 710 | Local Institution | 2002-10 – 2016-02 |
| [NCT01910402](https://clinicaltrials.gov/study/NCT01910402) | A Study to Determine Safety and Efficacy of Dolutegravir/Abacavir/Lamivudine (DTG/ABC/3TC) in Human Immunodeficiency Virus (HIV)-1 Infected Antiretrov… | Phase 3 | Completed | 499 | GSK Investigational Site | 2013-08-22 – 2022-08-18 |
| [NCT01335698](https://clinicaltrials.gov/study/NCT01335698) | Phase IIIB Study Evaluating the Effects of Atazanavir Powder With Ritonavir in HIV-infected Pediatric Patients | Phase 3 | Completed | 160 | Local Institution | 2011-05-27 – 2018-01-22 |
| [NCT01099579](https://clinicaltrials.gov/study/NCT01099579) | PRINCE: Study of Atazanavir (ATV)/Ritonavir (RTV) | Phase 3 | Completed | 82 | Local Institution | 2010-10-13 – 2017-09-11 |
| [NCT00013897](https://clinicaltrials.gov/study/NCT00013897) | A Comparison of BMS-232632 With Efavirenz, Each in Combination With Zidovudine-Lamivudine | Phase 3 | Completed | – | Brooklyn Med Ctr · Tygerberg Hosp · Chris Hani Baragwanath Hosp and 1 more | 2001-02 – 2003-04 |
| [NCT01255371](https://clinicaltrials.gov/study/NCT01255371) | A Multicentre Trial of Second-line Antiretroviral Treatment Strategies in African Adults Using Atazanavir or Lopinavir/Ritonavir | Phase 3 | Withdrawn | 0 | Tshepang clinic, Limpopo University | 2012-03 – 2014-12 |
| [NCT01384734](https://clinicaltrials.gov/study/NCT01384734) | HIV Attachment Inhibitor to Treat Human Immunodeficiency Virus 1 (HIV-1) Infections | Phase 2 | Completed | 254 | GSK Investigational Site | 2011-07-26 – 2017-05-12 |
| [NCT02386098](https://clinicaltrials.gov/study/NCT02386098) | Strategy-confirming Study of BMS-955176 to Treat HIV-1 Infected Treatment-experienced Adults | Phase 2 | Terminated | 86 | GSK Investigational Site | 2015-07-08 – 2017-06-07 |
| [NCT00896051](https://clinicaltrials.gov/study/NCT00896051) | TMC125-TiDP2-C238: An Exploratory Pharmacokinetics, Safety and Anti-HIV Activity Study of Etravirine (ETR) When Given With Boosted Atazanavir (ATV/Rtv… | Phase 2 | Completed | 50 | Bloemfontein · Cape Town · George | 2009-08 – 2012-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-atazanavir-1 -->

## South Africa Market Information

Essential Medicines List status is not available in the data compiled for this report. Approved indication text is not available for either registration.

<!-- review:begin za-lic-20261105-atazanavir-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are single-ingredient products. Essential Medicines List status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-atazanavir-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 49/20.2.8/0195 | Zorovir 200Mg | capsule | Valid |
| 49/20.2.8/0196 | Zorovir 300Mg | capsule | Valid |
| 45/20.2.8/0925 | Zatonav | Fct | Valid |
| 48/20.2.8/1247 | Ritoataz | Fct | Valid |
| 48/20.2.8/1248 | Riatem | Fct | Valid |

Showing 5 of 35 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-atazanavir-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Atazanavir the data hold 35 registrations, of which 14 are current and 21 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 7 |
| Dosage form | Fct | 3 |
| Dosage form | tablet | 3 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 9 |
| Formulation | Single-ingredient product | 8 |
| Formulation | Combination product | 6 |
| Registration holder | Aurobindo Pharma (Pty) Ltd | 3 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 3 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 2 |
| Registration holder | Emcure- Pharmaceutical South Africa (Pty) Ltd | 1 |
| Registration holder | Innovata Pharmaceuticals | 1 |
| Registration holder | Other items: 4 | 4 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 14 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-atazanavir-1 -->

## Safety Considerations

SAHPRA package insert warnings and contraindications are not available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

**Contraindication-related relations recorded in the knowledge graph** (not label text, and to be verified against the PI): liver failure, liver disease, gallbladder disease, hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, chronic hepatitis B and C virus infection, haemophilia, hyperbilirubinaemia (including hereditary forms and Gilbert syndrome), nephrolithiasis, acute urate nephropathy, atrioventricular block and lactic acidosis.

**Drug interactions** (100 interactions found; examples below, from the DDInter database):

| Level | Interacting Drugs |
|------|------|
| Major | Famotidine, ranitidine, rabeprazole, omeprazole (acid-suppressing agents), loperamide, triamcinolone, budesonide |
| Moderate | Acarbose, metformin, pioglitazone, alogliptin, albiglutide, acetohexamide, hydrocortisone, betamethasone, alosetron, aprepitant, aluminium hydroxide, calcium carbonate |

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction rests on a single macaque study of combination therapy, with no clinical trials. SIV infection is an animal model of HIV, not a human indication, so the finding mostly restates atazanavir's existing HIV use. It is not true repurposing, and the evidence level is L5.

**To proceed, the following is needed:**
- Review of the SAHPRA Professional Information for atazanavir (approved indications, warnings and contraindications), which is currently a blocking gap for safety screening
- Detailed mechanism of action data from DrugBank
- Evidence that tests atazanavir alone against the predicted disease, if any is pursued
- Human-relevant candidate indications beyond HIV, as the other predictions (feline AIDS, rare neurodevelopmental disorder, obsolete hyperlipidaemia term) have no supporting evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Reyataz (atazanavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=165cff62-b284-4a27-a65d-9ec8a5bfcdd8) |
| 2026-12-25 | Registration facts for South Africa (counted over 14 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

