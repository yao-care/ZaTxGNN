---
layout: default
title: Emtricitabine
parent: Model Prediction Only (L5)
nav_order: 211
evidence_level: L5
indication_count: 3
monitor_inn: "EMTRICITABINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Emtricitabine: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease"
---

# Emtricitabine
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

## Emtricitabine: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Emtricitabine is an antiretroviral drug whose relations to HIV infectious disease and AIDS are recorded in the knowledge graph.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, a veterinary disease, with **no registered clinical trials** and **1 publication** (a preclinical/veterinary study of a combination regimen) found for this exact disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease; AIDS (relations recorded in the knowledge graph; the licence records compiled for this report contain no approved indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 77 of 86; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 86 (valid: 77, of which 1 not confirmed by SAHPRA) |
| Number of Approvals | See Number of SAHPRA Registrations above |
| Recommended Decision | Hold |

<!-- review:begin za-lic-20261124-emtricitabine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Number of Approvals / At least 20 SAHPRA registrations (the list may be partial)" Corrected: this row said at least 20 registrations and that the list may be partial; the SAHPRA registration data as of 2026-11-23 are complete for this drug, and the row above (maintained by the site programme) shows the current count. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124-emtricitabine-2 -->

**Note on the evidence level:** The one publication for this disease (PMID 37112803) studies a three-drug combination (dolutegravir, tenofovir, emtricitabine) in FIV-infected cats. Its full text was not reviewed, and it does not isolate emtricitabine's effect. The pre-assigned level was L4, but no cited study directly establishes emtricitabine's effect on this disease, so this report treats the evidence as L5 (model prediction with only indirect support).

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for emtricitabine: "Emtricitabine is an antiretroviral drug. […] FTC, a synthetic nucleoside analog of cytidine, is phosphorylated by cellular enzymes to form emtricitabine 5'-triphosphate (FTC-TP), which inhibits the activity of the HIV-1 reverse transcriptase (RT) by competing with the natural substrate deoxycytidine 5'-triphosphate and by being incorporated into nascent viral DNA resulting in chain termination. FTC-TP is a weak inhibitor of mammalian DNA polymerases α, β, ε, and mitochondrial DNA polymerase γ." ([DailyMed: Emtriva (emtricitabine) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6599395-3944-44f9-97f2-e0424c6b6a1f), label version 2026-11-06; accessed 2026-11-19.) Emtricitabine is generally known as a nucleoside reverse transcriptase inhibitor (NRTI) that terminates the viral DNA chain once it has been phosphorylated inside cells. This general pharmacology is not drawn from the compiled data.

Feline immunodeficiency virus (FIV) is a lentivirus related to HIV, and it causes progressive immune dysfunction in cats. A plausible mechanistic link therefore exists, because lentiviral reverse transcriptases share features. The very high score (0.9992) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is a model prediction, not clinical evidence.

This is a veterinary condition, so its relevance to human drug repurposing in South Africa is limited. The single study in cats tested a combination regimen, so it cannot show what emtricitabine contributes alone.

For context, the second-ranked prediction, simian immunodeficiency virus infection (also a non-human disease), has 20 mainly macaque publications. Several show that emtricitabine plus tenofovir protected macaques from SHIV challenge. These studies mainly support the existing human HIV prevention use and are not a new human indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | Preclinical/veterinary study | Viruses | Evaluated pharmacokinetics and clinical outcomes of a combination regimen (dolutegravir, tenofovir, emtricitabine) in FIV-infected domestic cats; full text not reviewed |

<!-- review:begin za-lt-20261225-emtricitabine-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Emtricitabine is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT07006246](https://clinicaltrials.gov/study/NCT07006246) | Utilizing Private Pharmacies to Initiate High-risk Young Individuals on PrEP in South Africa | Phase 4 | Active Not Recruiting | 1900 | Ezintsha, a division of Wits Health Consortium | 2023-05-19 – 2025-11-30 |
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | Wits HIV CRS · Durban Adult HIV CRS | 2005-05 – 2010-05 |
| [NCT01641367](https://clinicaltrials.gov/study/NCT01641367) | A5288/MULTI-OCTAVE: Management Using Latest Technologies to Optimize Combination Therapy After Viral Failure | Phase 4 | Completed | 545 | University of the Witwatersrand Helen Joseph (WITS HJH) CRS (11101) · Family Clinical Research Unit (FAM-CUR) CRS (8950) · Durban Adult HIV CRS (11201) and 1 more | 2013-02-22 – 2018-12-31 |
| [NCT00055120](https://clinicaltrials.gov/study/NCT00055120) | When to Start Anti-HIV Drugs in Patients With Opportunistic Infections | Phase 4 | Completed | 283 | University of Witwatersrand | 2003-03 – 2007-08 |
| [NCT07071623](https://clinicaltrials.gov/study/NCT07071623) | A Study of MK-8527 to Prevent Human Immunodeficiency Virus Type 1 (HIV-1) (MK-8527-010) | Phase 3 | Recruiting | 4580 | Synergy Biomed Research Institute ( Site 0040) · Foundation For Professional Development ( Site 0031) · Josha Research ( Site 0045) and 18 more | 2025-11-10 – 2027-10-18 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Soweto IMPAACT CRS · Shandukani Research CRS · Durban Paediatric HIV CRS and 2 more | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | Soweto HPTN CRS · Wits Helen Joseph Hospital CRS (Wits HJH CRS) | 2005-02 – 2015-05 |
| [NCT06250504](https://clinicaltrials.gov/study/NCT06250504) | Long-Acting HIV Pre-Exposure Prophylaxis Integrated With Sexual and Reproductive Health - cRCT | Phase 3 | Recruiting | 2052 | Africa Health Research Institute | 2024-02-27 – 2026-10 |
| [NCT00272779](https://clinicaltrials.gov/study/NCT00272779) | BMS-Reyataz Study in Treatment in Naive Subjects to Compare the Efficacy and Safety Between Boosted Reyataz and Kaletra When in Combination With Fixed… | Phase 3 | Completed | 1057 | Local Institution | 2005-11 – 2008-10 |
| [NCT00089505](https://clinicaltrials.gov/study/NCT00089505) | NNRTI vs PI Regimens for HIV Infected Women After They Have Taken Nevirapine to Prevent Mother-To-Child HIV Transmission | Phase 3 | Completed | 745 | University of KwaZulu Natal · Chris Hani Baragwanath Hospital, Johannesburg · University of Witwatersrand | 2006-11 – 2011-02 |
| [NCT02831673](https://clinicaltrials.gov/study/NCT02831673) | An Efficacy, Safety, and Tolerability Study Comparing Dolutegravir Plus Lamivudine With Dolutegravir Plus Tenofovir/Emtricitabine in Treatment naïve H… | Phase 3 | Completed | 719 | GSK Investigational Site | 2016-07-21 – 2022-08-15 |
| [NCT01003990](https://clinicaltrials.gov/study/NCT01003990) | Roll-Over Protocol To Provide Atv And/Or Truvada For Extended Access | Phase 3 | Completed | 710 | Local Institution | 2002-10 – 2016-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 36 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-emtricitabine-1 -->

## South Africa Market Information

The records compiled for this report contain no approved indication text and no Essential Medicines List (EML) information.

<!-- review:begin za-lic-20261105-emtricitabine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All are single-ingredient records with valid status. The records compiled for this report contain no approved indication text and no Essential Medicines List (EML) information." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-emtricitabine-1 -->

<!-- review:begin za-lic-20261124-emtricitabine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Listed below are 5 of the at least 20 registrations found; the list may be partial. The records compiled for this report contain no approved indication text and no Essential Medicines List (EML) information." Removed: it described the table below as a partial list of at least 20 registrations, which no longer matches the programmatically generated table and the SAHPRA registration data as of 2026-11-23. The table under South Africa Market Information shows the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124-emtricitabine-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 43/20.2.8/0130 | Tencitab | tablet | Valid |
| 44/20.2.8/0086 | Tyricten 200/300mg | tablet | Valid |
| 44/20.2.8/0446 | Didivir 200/300mg | tablet | Valid |
| 44/20.2.8/0779 | Odimune | tablet | Valid |
| 44/20.2.8/0780 | Trenvir | tablet | Valid |

Showing 5 of 86 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-emtricitabine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Emtricitabine the data hold 86 registrations, of which 77 are current and 9 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 54 |
| Dosage form | Fct | 20 |
| Dosage form | capsule | 1 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 42 |
| Formulation | Combination product | 76 |
| Formulation | Single-ingredient product | 1 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 15 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 10 |
| Registration holder | Adcock Ingram Limited | 6 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 6 |
| Registration holder | Cipla Medpro (Pty) Ltd | 6 |
| Registration holder | Other items: 15 | 33 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 77 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-emtricitabine-1 -->

## Safety Considerations

Safety relations recorded in the knowledge graph (not label text) list the following conditions as contraindications: long QT syndrome, torsades de pointes, liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, chronic hepatitis B and C virus infection, kidney disease, Fanconi renotubular syndrome, lactic acidosis, hypophosphatemia, osteomalacia, rickets, hypertriglyceridemia, epilepsy, anxiety disorder, and several other psychiatric conditions. Because these come from a knowledge graph, they must be verified against the approved label.

**Drug interactions** (20 recorded; main ones):
- **Major:** leflunomide, teriflunomide
- **Moderate:** cobicistat, methotrexate, cladribine, clofarabine, epirubicin, idelalisib, tioguanine, trabectedin, cabozantinib, brentuximab vedotin, asparaginase, pegaspargase, orlistat, naltrexone, and interferon beta products
- **Minor:** eribulin

The SAHPRA package insert warnings and contraindications could not be obtained for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication is a veterinary disease. It has no registered clinical trials, and the only study found tested a combination regimen in cats without isolating emtricitabine. The high score (0.9992) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or new clinical evidence. The other predictions in the data are weaker: simian immunodeficiency virus infection has only animal-model support, and the rare neurodevelopmental disorder has no studies and no mechanistic link.

**To proceed, the following is needed:**
- Mechanism-of-action data for emtricitabine
- The SAHPRA package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text for the SAHPRA registrations
- Review of the full text of the FIV study and, if the veterinary direction is pursued, studies that isolate emtricitabine's effect in cats
- Veterinary regulatory and clinical expertise, as this prediction is outside the scope of human medicine regulation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All are single-ingredient records with valid status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Emtriva (emtricitabine) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6599395-3944-44f9-97f2-e0424c6b6a1f) |
| 2026-11-24 | Removed: "Listed below are 5 of the at least 20 registrations found; the list may be partial." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "At least 20 SAHPRA registrations (the list may be partial)" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 77 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

