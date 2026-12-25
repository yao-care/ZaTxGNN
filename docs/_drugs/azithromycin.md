---
layout: default
title: Azithromycin
parent: Model Prediction Only (L5)
nav_order: 57
drugbank_id: DB00207
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Azithromycin: predicted new indication Hyperamylasemia (evidence level L5). Approved use: Streptococcal infection, bacterial pneumonia…"
monitor_inn: "Azithromycin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
---

# Azithromycin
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

## Azithromycin: From Bacterial Infections to Hyperamylasemia (Top-Ranked Prediction)
{: .text-alpha }

## One-Sentence Summary

Azithromycin is a macrolide antibiotic originally used for streptococcal and staphylococcal infections, bacterial pneumonia, conjunctivitis, chancroid and several other infections.
The TxGNN model ranks **hyperamylasemia** as its top predicted new indication, but **no clinical trials or publications** currently support this prediction.
The more evidence-supported direction among the ten predictions is **congenital hematological disorder (sickle cell disease)**, although both trials there were withdrawn before enrolling any patients.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Streptococcal infection, bacterial pneumonia, staphylococcal infection, conjunctivitis, chancroid and others (the SAHPRA registrations in the data compiled for this report carry no indication text) |
| Predicted New Indication | Hyperamylasemia |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 35 of 42; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 42 (valid: 35, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

**Overview of all ten predictions**

| Rank | Predicted Indication | Score | Evidence Level | Recommendation |
|---|---|---|---|---|
| 1 | Hyperamylasemia | 0.9981 | L5 | Hold |
| 2 | Polyclonal hyperviscosity syndrome | 0.9981 | L5 | Hold |
| 3 | Congenital analbuminemia | 0.9979 | L5 | Hold |
| 4 | Punctate epithelial keratoconjunctivitis | 0.9978 | L5 | Hold |
| 5 | Blood group incompatibility | 0.9970 | L5 | Hold |
| 6 | Premalignant haematological system disease | 0.9964 | L5 | Hold |
| 7 | Monoclonal gammopathy | 0.9961 | L5 | Research Question |
| 8 | Haematological disease associated with acquired peripheral neuropathy | 0.9956 | L5 | Hold |
| 9 | Septicaemic plague | 0.9952 | L5 | Research Question |
| 10 | Congenital haematological disorder | 0.9940 | L5 | Research Question |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for azithromycin: "Azithromycin is a macrolide antibacterial drug. […] Azithromycin acts by binding to the 23S rRNA of the 50S ribosomal subunit of susceptible microorganisms inhibiting bacterial protein synthesis and impeding the assembly of the 50S ribosomal subunit." ([DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a), label version 2026-09-09; accessed 2026-11-19.) Based on known information, azithromycin is a macrolide antibiotic, its efficacy in bacterial respiratory, genital and ocular infections is established, and its anti-inflammatory and immunomodulatory properties are the likely basis for any non-infectious applications.

For the top-ranked prediction, **hyperamylasemia**, no mechanistic link can be identified. It is a laboratory finding rather than a disease with an antimicrobial or immunomodulatory target. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not backed by trials or publications. The same applies to polyclonal hyperviscosity syndrome, congenital analbuminemia, blood group incompatibility and the other L5 predictions.

Three lower-ranked predictions have some plausibility:
- **Congenital hematological disorder (sickle cell disease):** azithromycin's anti-inflammatory effects and activity against atypical respiratory pathogens could reduce acute chest syndrome and improve lung function. This is rationale only, as no efficacy data exist.
- **Monoclonal gammopathy:** preclinical work shows macrolides block autophagy flux and sensitise myeloma cells to bortezomib, an indirect link to plasma cell disorders.
- **Septicaemic plague:** azithromycin has in vitro activity against some pathogens, but in one study it showed poor activity against *Yersinia pestis*. Established first-line agents exist.

## Clinical Trial Evidence

No clinical trials are registered for the top-ranked prediction (hyperamylasemia). The only trials in the data are for the rank 10 prediction, congenital hematological disorder:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02960503](https://clinicaltrials.gov/study/NCT02960503) | Phase 1/2 | Withdrawn | 0 | Macrolide therapy to improve FEV1 in adults with sickle cell disease; no data generated |
| [NCT02630394](https://clinicaltrials.gov/study/NCT02630394) | Phase 1 | Withdrawn | 0 | Pilot of azithromycin prophylaxis for acute chest syndrome in sickle cell disease; no data generated |
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | Recruiting | 5000 | General paediatric pharmacokinetics and safety study of understudied drugs; not disease-specific |

No SANCTR or PACTR identifiers are available in the data compiled for this report.

## Literature Evidence

No publications are available for hyperamylasemia. The most relevant publications for the other predictions are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26408070](https://pubmed.ncbi.nlm.nih.gov/26408070/) | 2015 | Systematic review | Cochrane Database Syst Rev | Antibiotic prophylaxis for lower respiratory tract infections in high-risk children (context for sickle cell prediction) |
| [23546223](https://pubmed.ncbi.nlm.nih.gov/23546223/) | 2013 | Preclinical study | Int J Oncol | Macrolides including azithromycin block autophagy flux and enhance bortezomib cytotoxicity in myeloma cell lines |
| [8540736](https://pubmed.ncbi.nlm.nih.gov/8540736/) | 1995 | In vitro study | Antimicrob Agents Chemother | Azithromycin showed poor activity against 78 *Yersinia pestis* strains |
| [12698575](https://pubmed.ncbi.nlm.nih.gov/12698575/) | 2002 | Animal study | Antibiot Khimioter | Azithromycin was the most active agent in experimental brucellosis |
| [32826651](https://pubmed.ncbi.nlm.nih.gov/32826651/) | 2021 | Case report | Cornea | Microsporidial keratoconjunctivitis diagnosis; does not test azithromycin |
| [22825522](https://pubmed.ncbi.nlm.nih.gov/22825522/) | 2012 | Case report | Tumori | Osteonecrosis of the jaw treated with ozone gas insufflation, with azithromycin given alongside |

<!-- review:begin za-lt-20261225-azithromycin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Azithromycin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Wits Health Consortium | 2020-03-19 – 2038-09-30 |
| [NCT05580666](https://clinicaltrials.gov/study/NCT05580666) | Reducing Mortality in Adults With Advanced HIV Disease (REVIVE) | Phase 3 | Recruiting | 8000 | Desmond Tutu Health Foundation · Groote Schuur Hospital -New main building, Infectious Disease Clinic G26 · New Somerset Hospital and 12 more | 2023-05-08 – 2029-05-31 |
| [NCT03959527](https://clinicaltrials.gov/study/NCT03959527) | Zoliflodacin in Uncomplicated Gonorrhoea | Phase 3 | Completed | 1011 | SAMRC Botha's Hill Clinical Research Site · Masiphumelele Research Site · Ndlovu Research Centre and 3 more | 2019-11-06 – 2023-09-18 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-azithromycin-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 31/20.1.1/0045 | Zithromax | tablet | Valid |
| 33/20.1.1/0269 | Clamelle | capsule | Valid |
| 36/20.1.1/0164 | Varimax | capsule | Valid |
| 36/20.1.1/0190 | Zithromax iv pow f/sol f/infusion | injection | Valid |
| 37/20.1.1/0222 | Aspen azithromycin | tablet | Valid |

Showing 5 of 42 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-azithromycin-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient products. Essential Medicines List status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-azithromycin-2 -->

<!-- review:begin za-lf-20261225-azithromycin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Azithromycin the data hold 42 registrations, of which 35 are current and 7 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 18 |
| Dosage form | suspension | 8 |
| Dosage form | capsule | 4 |
| Dosage form | Fct | 2 |
| Dosage form | injection | 1 |
| Dosage form | infusion | 1 |
| Dosage form | vial | 1 |
| Pharmacological classification | 20.1.1 Broad and medium spectrum antibiotics | 21 |
| Formulation | Single-ingredient product | 30 |
| Formulation | Combination product | 5 |
| Registration holder | Pfizer Laboratories (Pty) Ltd | 4 |
| Registration holder | Pharmacare Limited û Woodmead | 3 |
| Registration holder | Cipla Medpro (Pty) Ltd | 3 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 3 |
| Registration holder | Dezzo Trading 392 (Pty) Ltd | 2 |
| Registration holder | Other items: 12 | 17 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 35 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-azithromycin-1 -->

## Safety Considerations

**Contraindications and conditions of concern (from knowledge graph, not label text):** long QT syndrome (including familial), torsades de pointes, liver disease, gallbladder disease, *Clostridium difficile* colitis, perinatal necrotising enterocolitis, myasthenia gravis, neuromuscular junction disease, and hearing or auditory system disorders.

**Drug interactions:** 100 interactions were identified. Examples from the first 20 listed:
- **Major:** cisapride, dolasetron (QT-prolongation concern)
- **Moderate:** famotidine, loperamide, clarithromycin, levofloxacin, granisetron, aluminium hydroxide, magnesium-containing antacids, and several laxatives
- **Minor:** amoxicillin, metronidazole

Please refer to the SAHPRA-approved Professional Information (PI) for label warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, hyperamylasemia, has no trials, no literature and no plausible mechanism, so it is a model prediction only (L5).

<!-- review:begin za-lic-20261031-azithromycin-1 -->

> **Review correction (2026-10-31)**: Originally stated: "The top-ranked prediction, hyperamylasemia, has no trials, no literature and no plausible mechanism, so it is a model prediction only (L5). The highest-evidence direction, sickle cell disease (L3), is supported only by two withdrawn trials with zero enrollment." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-10-31. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261031-azithromycin-1 -->

**To proceed, the following is needed:**
- Retrieve the SAHPRA Professional Information to confirm approved indications, warnings and contraindications (blocking gap for safety screening)
- Obtain mechanism of action data from DrugBank
- For sickle cell disease: a new, adequately powered trial of azithromycin for acute chest syndrome or lung function, as both existing trials were withdrawn
- For monoclonal gammopathy: confirmatory preclinical work before any clinical consideration
- Review QT-prolongation risk and interacting drugs before any new use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-10-31 | Removed: "The highest-evidence direction, sickle cell disease (L3), is supported only by two withdrawn trials with zero enrollment" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a) |
| 2026-12-25 | Registration facts for South Africa (counted over 35 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

