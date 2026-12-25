---
layout: default
title: Stavudine
parent: Model Prediction Only (L5)
nav_order: 428
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "STAVUDINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Stavudine: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). In South Africa: 35 SAHPRA registrations (12 valid)"
---

# Stavudine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Stavudine: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## One-Sentence Summary

Stavudine is a nucleoside reverse transcriptase inhibitor (NRTI) originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, but **no clinical trials and no publications** directly support this prediction.
The prediction is a computational signal only, and the condition is a veterinary disease rather than a human indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9955 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 12 of 35; 4 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 35 (valid: 12, of which 4 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of stavudine as: Human immunodeficiency virus type 1 reverse transcriptase inhibitor ([ChEMBL CHEMBL991 (stavudine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL991), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, stavudine is a thymidine analogue NRTI. After phosphorylation inside cells to stavudine triphosphate, it terminates viral DNA chain elongation. Its efficacy in HIV-1 is established.

Feline immunodeficiency virus (FIV) is a lentivirus, and its reverse transcriptase is related to that of HIV. A mechanistic rationale therefore exists. However, the high score reflects a network-based prediction only, and no direct evidence was found for this condition.

Stavudine is also being phased out of human use because of mitochondrial toxicity (lipodystrophy, peripheral neuropathy, pancreatitis, lactic acidosis). This limits its appeal for veterinary repurposing. Feline AIDS is also not a human clinical indication, so the relevance to South African human healthcare is limited.

*Other predictions in the data (lower priority):*
- **Simian immunodeficiency virus (SIV) infection** (score 0.9955, evidence level L4): only preclinical or in vitro studies are available (see below).
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9951, evidence level L5): no clear mechanistic link was identified. Stavudine's known neurotoxicity argues against use in a neurological condition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

There is no literature for the top-ranked prediction (feline AIDS). The table below lists the publications compiled for the second-ranked prediction, SIV infection, as indirect supporting evidence. All are non-human or in vitro studies.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22013040](https://pubmed.ncbi.nlm.nih.gov/22013040/) | 2012 | Animal study (macaque) | J Virol | Fatal pancreatitis in SIVmac251-infected macaques treated with didanosine and stavudine after CTLA-4 and IDO blockade. This is a safety signal. |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro susceptibility study | Antivir Ther | Antiviral activity of 16 approved drugs was evaluated against HIV-2, SIV and SHIV strains, to guide treatment and post-exposure prophylaxis. |
| [11435599](https://pubmed.ncbi.nlm.nih.gov/11435599/) | 2001 | In vitro study (related retrovirus) | J Virol | Susceptibility of human foamy virus to dideoxynucleosides. Only zidovudine was as effective as against HIV-1. |
| [9021177](https://pubmed.ncbi.nlm.nih.gov/9021177/) | 1997 | In vitro study (different compound) | Antimicrob Agents Chemother | Concerns the macrolide SRR-SB3, not stavudine. Limited relevance. |

<!-- review:begin za-lt-20261225-stavudine-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Stavudine is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00342355](https://clinicaltrials.gov/study/NCT00342355) | Antiretroviral Therapy for Advanced HIV Disease in South Africa | Phase 4 | Completed | 1771 | South African Military Health Services (SAMHS) · Umtata Sickbay · 3 Military Hospital and 4 more | 2004-01 – 2008-08 |
| [NCT00055120](https://clinicaltrials.gov/study/NCT00055120) | When to Start Anti-HIV Drugs in Patients With Opportunistic Infections | Phase 4 | Completed | 283 | University of Witwatersrand | 2003-03 – 2007-08 |
| [NCT01601899](https://clinicaltrials.gov/study/NCT01601899) | Differences Between Stavudine and Tenofovir Each Combined With Lamivudine and Efavirenz in SA HIV-infected Patients | Phase 4 | Terminated | 60 | Themba Lethu Clinic, Helen Joseph Hospital, Auckland Park | 2008-10 – 2010-12 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | Soweto HPTN CRS · Wits Helen Joseph Hospital CRS (Wits HJH CRS) | 2005-02 – 2015-05 |
| [NCT02670772](https://clinicaltrials.gov/study/NCT02670772) | Dose Optimisation of Stavudine for the Treatment of HIV Infection | Phase 3 | Completed | 1077 | Charlotte Maxeke Johannesburg Academic Hospital | 2012-07 – 2015-12 |
| [NCT00116298](https://clinicaltrials.gov/study/NCT00116298) | Rollover Study for Zerit (Stavudine) ER Studies (-096, -099) | Phase 3 | Completed | 900 | Local Institution | 2001-01 – 2005-01 |
| [NCT00050895](https://clinicaltrials.gov/study/NCT00050895) | Comparing the Safety, Effectiveness, and Tolerability of Three Anti-HIV Drug Regimens for Treatment-Naive Patients | Phase 3 | Completed | 775 | Durban Adult HIV CRS | 2006-03 |
| [NCT00005918](https://clinicaltrials.gov/study/NCT00005918) | Effectiveness and Safety of Two Forms of Stavudine in HIV-Infected Patients | Phase 3 | Completed | 730 | Tygerberg Hosp · Chris Hani Baragwanath Hosp · Innovir Institute / Saffer House and 2 more | 2000-06 – 2002-04 |
| [NCT00004583](https://clinicaltrials.gov/study/NCT00004583) | A Phase III Study Comparing Two Different Anti-HIV Drug Combinations in HIV-Positive Patients Without Previous Anti-HIV Drug Therapy | Phase 3 | Completed | 660 | Miller · Cyrildene · Wits Medical School | 1999-03 |
| [NCT01146873](https://clinicaltrials.gov/study/NCT01146873) | Treatment Options for Protease Inhibitor-exposed Children | Phase 3 | Completed | 300 | Rahima Moosa Mother and Child Hospital | 2010-07 – 2014-12 |
| [NCT00036452](https://clinicaltrials.gov/study/NCT00036452) | A Study to Compare Anti-HIV Drugs Given Twice a Day or Once a Day, With or Without Direct Observation | Phase 2 | Completed | 402 | Wits HIV CRS | 2006-01 |
| [NCT00017992](https://clinicaltrials.gov/study/NCT00017992) | Emtricitabine Given Once A Day With Other Anti-HIV Drugs in Children With HIV | Phase 2 | Unknown | 100 | Perinatal HIV Research UNIT · Infectious Diseases Clinincal Trial Unit | – |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 14 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-stavudine-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 36/20.2.8/0300 | Stavir-30 | capsule | Valid (status not confirmed by SAHPRA) |
| 36/20.2.8/0301 | Stavir-40 | capsule | Valid (status not confirmed by SAHPRA) |
| 37/20.2.8/0110 | Aspen Stavudine | capsule | Valid |
| 37/20.2.8/0111 | Aspen stavudine | capsule | Valid |
| 37/20.2.8/0112 | Aspen Stavudine 30 Mg | capsule | Valid |

Showing 5 of 35 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report do not state Essential Medicines List (EML) status.

<!-- review:begin za-lic-20261105-stavudine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are currently valid, and both are oral tablets. The data compiled for this report do not state Essential Medicines List (EML) status." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-stavudine-1 -->

<!-- review:begin za-lf-20261225-stavudine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Stavudine the data hold 35 registrations, of which 12 are current and 23 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 6 |
| Dosage form | tablet | 5 |
| Dosage form | solution | 1 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 8 |
| Formulation | Single-ingredient product | 7 |
| Formulation | Combination product | 5 |
| Registration holder | Pharmacare Limited û Woodmead | 8 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 12 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-stavudine-1 -->

## Safety Considerations

**Knowledge-graph contraindications.** These come from drug-disease contraindication links in the TxGNN knowledge graph, not from label text. They include:
- Liver and metabolic: liver disease, fatty liver disease, non-alcoholic steatohepatitis, lactic acidosis
- Pancreas, gallbladder and kidney: pancreatitis, gallbladder disease, kidney disease, pyoureter
- Glucose and weight: hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, obesity disorder, monogenic obesity
- Nervous system and other: peripheral nervous system disease, peripheral neuropathy, substance abuse/dependence

**Drug interactions.** A screen returned 100 interacting drugs in total. Those with a Moderate level are:
- Metronidazole
- Naltrexone
- Orlistat
- Rosuvastatin
- Simvastatin
- Tinidazole

Other listed interactions have an unknown severity level, including metformin, omeprazole, pantoprazole, lansoprazole, prednisone, morphine, vancomycin, doxycycline and sulfasalazine.

**Animal safety signal.** Fatal pancreatitis was reported in SIV-infected macaques given a dideoxynucleoside regimen that included stavudine.

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available for this report. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (evidence level L5). No clinical trials or publications support feline AIDS. The related SIV literature is preclinical and includes a pancreatitis safety signal. Stavudine's mitochondrial toxicity profile and its phase-out from human use further weaken the case. Feline AIDS is a veterinary condition, so it falls outside human drug repurposing.

**To proceed, the following is needed:**
- Mechanism of action data for stavudine
- The SAHPRA Professional Information (PI) warnings and contraindications, which are currently missing and block safety screening
- Direct evidence for the predicted indication, such as veterinary studies of FIV antiviral activity
- A decision on whether a veterinary indication is within the scope of this programme

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are currently valid, and both are oral tablets" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL991 (stavudine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL991) |
| 2026-12-25 | Registration facts for South Africa (counted over 12 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

