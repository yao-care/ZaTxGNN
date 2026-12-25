---
layout: default
title: Lopinavir
parent: Model Prediction Only (L5)
nav_order: 301
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Lopinavir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infection / AIDS"
monitor_inn: "LOPINAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Lopinavir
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

## Lopinavir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Lopinavir is an HIV protease inhibitor, originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, but this is a model prediction only, with **no clinical trials** and **no publications** currently supporting this specific indication.
The top-ranked prediction is also an animal disease, so its relevance to human practice in South Africa is limited.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infection / AIDS (the SAHPRA records compiled for this report contain no approved indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 24 of 29; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 29 (valid: 24, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of lopinavir as: Human immunodeficiency virus type 1 protease inhibitor ([ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729), CC BY-SA 3.0; accessed 2026-11-19.) Lopinavir is a known HIV-1 protease inhibitor. Its efficacy in HIV infection is established, and the reasoning below draws on general pharmacological knowledge rather than the supplied data.

Feline immunodeficiency virus (FIV) is a lentivirus related to HIV-1, so a protease inhibitor is plausible as an antiviral. However, FIV protease differs from HIV-1 protease in substrate specificity and inhibitor sensitivity. Published work suggests HIV-1 protease inhibitors are not reliably active against it. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other two predictions are weaker still:
- **Simian immunodeficiency virus (SIV) infection** (score 0.9990, evidence level L4): SIV is a primate model of HIV and largely duplicates the original indication. It has little standalone value as a human repurposing target. Three preclinical macaque studies exist, listed below.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9990, evidence level L5): No mechanistic link could be established. It is a rare genetic disorder with no known rationale for a protease inhibitor, and there are no trials or publications.

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked predicted indication (feline acquired immunodeficiency syndrome), nor for the other two predicted indications.

## Literature Evidence

No literature is available for the top-ranked indication. The three publications below relate to the second-ranked prediction, SIV infection. All are preclinical studies in nonhuman primates and provide only indirect support.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Preclinical (nonhuman primate) | Journal of Virology | Viral decay in SIV-infected macaques given a 7-day quadruple antiretroviral regimen, used to compare viral dynamics with HIV-1 |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Preclinical (SHIV model construction) | Microbes and Infection | Built a SHIV carrying the HIV-1 protease gene, intended as a tool for testing protease inhibitors in vivo; replication was blocked by a protease inhibitor in cell culture |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Preclinical (nonhuman primate) | Journal of Virological Methods | Oral AZT + 3TC + lopinavir/ritonavir in SHIV 89.6P-infected macaques, assessing effects on the CD8 subset |

<!-- review:begin za-lt-20261225-lopinavir-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Lopinavir is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00342355](https://clinicaltrials.gov/study/NCT00342355) | Antiretroviral Therapy for Advanced HIV Disease in South Africa | Phase 4 | Completed | 1771 | South African Military Health Services (SAMHS) · Umtata Sickbay · 3 Military Hospital and 4 more | 2004-01 – 2008-08 |
| [NCT00931463](https://clinicaltrials.gov/study/NCT00931463) | A Trial of 2 Options for Second Line Combination Antiretroviral Therapy Following Virological Failure of a Standard Non-nucleoside Reverse Transcripta… | Phase 4 | Completed | 558 | Josha Research · Desmond Tutu HIV Foundation · Chris Hani Baragwanath Hospital | 2009-09 – 2013-08 |
| [NCT06337032](https://clinicaltrials.gov/study/NCT06337032) | A Study to Provide Continued Access to Study Drug to Children and Adolescents Who Have Completed Clinical Studies Involving Gilead HIV Treatments | Phase 4 | Recruiting | 350 | University of Stellenbosch · Enhancing Care Foundation · WITS RHI Research Centre and 4 more | 2024-08-27 – 2034-03 |
| [NCT00055120](https://clinicaltrials.gov/study/NCT00055120) | When to Start Anti-HIV Drugs in Patients With Opportunistic Infections | Phase 4 | Completed | 283 | University of Witwatersrand | 2003-03 – 2007-08 |
| [NCT01513122](https://clinicaltrials.gov/study/NCT01513122) | Bone and Body Comp: A Sub Study of the SECOND-LINE Study | Phase 4 | Completed | 210 | JOSHA Research · Desmond Tutu HIV Foundation · Chris Hani Baragwanath Hospital | 2010-02 – 2013-08 |
| [NCT01637558](https://clinicaltrials.gov/study/NCT01637558) | Optimal Dosing of 1st Line Antituberculosis and Antiretroviral Drugs in Children (a Pharmacokinetic Study) | Phase 4 | Completed | 200 | Red Cross Childrens Hospital · KIDCRU, Tygerberg Hospital, Department of Paediatrics and Child Health, Stellenbosch University, South Africa. · Desmond Tutu Centre | 2012-11 – 2017-07-31 |
| [NCT02348177](https://clinicaltrials.gov/study/NCT02348177) | Pharmacokinetics of Lopinavir/Ritonavir Superboosting in Infants and Young Children Co-infected With HIV and TB | Phase 4 | Completed | 96 | The Children's Infectious Disease Clinical Research Unit; University of Stellenbosch · Enhancing Care Foundation; Wendworth Hospital · Perinatal HIV Research Unit and 2 more | 2013-01 – 2016-12 |
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Wits Health Consortium | 2020-03-19 – 2038-09-30 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Soweto IMPAACT CRS · Shandukani Research CRS · Durban Paediatric HIV CRS and 2 more | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | Soweto HPTN CRS · Wits Helen Joseph Hospital CRS (Wits HJH CRS) | 2005-02 – 2015-05 |
| [NCT00640263](https://clinicaltrials.gov/study/NCT00640263) | Comparison of Efficacy and Safety of Infant Peri-exposure Prophylaxis With Lopinavir/Ritonavir Versus Lamivudine to Prevent HIV-1 Transmission by Brea… | Phase 3 | Completed | 1500 | East London Hospital Complex | 2009-12 – 2014-02 |
| [NCT00050895](https://clinicaltrials.gov/study/NCT00050895) | Comparing the Safety, Effectiveness, and Tolerability of Three Anti-HIV Drug Regimens for Treatment-Naive Patients | Phase 3 | Completed | 775 | Durban Adult HIV CRS | 2006-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 32 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-lopinavir-1 -->

## South Africa Market Information

No approved indication text or manufacturer details were available in the data compiled for this report. Essential Medicines List (EML) status was not available in the data.

<!-- review:begin za-lic-20261105-lopinavir-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Lopinavir has 3 valid single-ingredient registrations with SAHPRA. No approved indication text or manufacturer details were available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-lopinavir-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 35/20.2.8/0254 | Kaletra Solution | capsule | Valid (status not confirmed by SAHPRA) |
| 35/20.2.8/0255 | Kaletra | syrup | Valid |
| 41/20.2.8/0217 | Aluvia 200mg/50mg | tablet | Valid |
| 43/20.2.8/0356 | Aluvia 100mg/25mg | tablet | Valid |
| 45/20.2.8/0111 | Rilovia 200mg/50mg | tablet | Valid |

Showing 5 of 29 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-lopinavir-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Lopinavir the data hold 29 registrations, of which 24 are current and 5 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 17 |
| Dosage form | capsule | 3 |
| Dosage form | sachet | 3 |
| Dosage form | syrup | 1 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 19 |
| Formulation | Combination product | 24 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 4 |
| Registration holder | Abbvie (Pty) Ltd | 3 |
| Registration holder | Cipla Medpro Manufacturing (Pty) Ltd | 2 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Novagen Pharma (Pty) Ltd | 2 |
| Registration holder | Other items: 7 | 10 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 24 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-lopinavir-1 -->

## Safety Considerations

**Contraindication-related conditions (from the TxGNN knowledge graph, not label text):**
The knowledge graph links lopinavir to the following conditions as contraindications or cautions. These should be verified against the SAHPRA-approved Professional Information (PI).
- **Cardiac and conduction:** long QT syndrome (including familial), torsades de pointes, sudden cardiac arrest, heart conduction disease, atrioventricular block, myocardial ischaemia, coronary artery disease, cardiomyopathy (including hypertrophic), endomyocardial fibrosis, myocardial disorder
- **Hepatic and biliary:** liver disease, cirrhosis, gallbladder disease, chronic hepatitis B and C infection, hyperbilirubinaemia (including hereditary and Gilbert syndrome)
- **Metabolic:** pancreatitis, hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, hypertriglyceridaemia, familial combined hyperlipidaemia, potassium deficiency
- **Haematological:** haemophilia

**Drug Interactions:** 65 interactions were identified in total; the main ones are listed below (first 20 shown in the data).
- **Major:** dolasetron, papaverine
- **Moderate:** acarbose, bisacodyl, castor oil, dapagliflozin, famotidine, glycerin, lactitol, lactulose, levofloxacin, magnesium citrate, magnesium hydroxide, metformin, mineral oil, ondansetron, palonosetron, phenolphthalein
- **Minor:** cimetidine, clotrimazole

The QT-related conditions and the major and moderate interactions with QT-prolonging agents (dolasetron, ondansetron, palonosetron, levofloxacin) point to cardiac conduction as a key safety theme.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications, as label-based data were not available. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predictions rest on model scores alone. The top-ranked indication is a veterinary disease with no trials or literature, and published work suggests HIV-1 protease inhibitors are not reliably active against FIV protease. The second is an animal model of HIV that duplicates the existing indication, and the third has no plausible mechanism. None represents a credible human repurposing opportunity at present.

**To proceed, the following is needed:**
- SAHPRA package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Preclinical evidence of lopinavir activity against the relevant target, such as FIV protease, if the veterinary direction is pursued
- A target-level hypothesis and preclinical validation for the neurodevelopmental disorder prediction, if it is to be considered
- Review of other TxGNN predictions beyond the top three for human diseases with a stronger mechanistic basis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Lopinavir has 3 valid single-ingredient registrations with SAHPRA" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729) |
| 2026-12-25 | Registration facts for South Africa (counted over 24 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

