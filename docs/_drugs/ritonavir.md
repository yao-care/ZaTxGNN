---
layout: default
title: Ritonavir
parent: Model Prediction Only (L5)
nav_order: 404
evidence_level: L5
indication_count: 3
monitor_inn: "RITONAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-22
description: "Ritonavir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease, AIDS, and hepatitis C virus infection"
---

# Ritonavir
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

## Ritonavir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Ritonavir is an HIV protease inhibitor, with hepatitis C virus infection, HIV infectious disease and AIDS listed as its original uses.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, but there are **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease, AIDS, and hepatitis C virus infection (relations recorded in the knowledge graph; no approved-indication text is available from the local licences) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 50 of 60; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 60 (valid: 50, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for ritonavir: "Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles." ([DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3), label version 2026-07-23; accessed 2026-11-19.) Ritonavir is known as an HIV protease inhibitor, and HIV infection and AIDS are among its listed uses.

Feline immunodeficiency virus (FIV) is a lentivirus whose aspartyl protease is related to HIV-1 protease, so a mechanistic rationale exists. However, FIV protease differs from HIV-1 protease in substrate specificity and inhibitor sensitivity, so activity cannot be assumed. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is a prediction only.

Note that this is a veterinary disease. It is not a human treatment indication, so its value for human repurposing is limited.

Two other predictions were also generated:
- **Simian immunodeficiency virus (SIV) infection** (score 0.9992): this has preclinical support (see below), but it is an animal model, not a human indication.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9992): no mechanistic link could be established, and no trials or literature were found.

## Clinical Trial Evidence

Currently no related clinical trials registered for feline acquired immunodeficiency syndrome. No trials were found for the other two predicted indications either.

## Literature Evidence

Currently no related literature available for feline acquired immunodeficiency syndrome.

For context, the closely related SIV prediction (rank 2) has preclinical publications, none of which study the feline disease:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12709355](https://pubmed.ncbi.nlm.nih.gov/12709355/) | 2003 | In vitro | Antimicrob Agents Chemother | SIVmac239 was inhibited by ritonavir (EC50 about 13 nM), comparable to HIV-1 (about 25 nM) |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro | Antivir Ther | Antiviral activity of approved anti-HIV-1 drugs tested against HIV-2, SIV and SHIV strains |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Animal study | J Virol Methods | Oral HAART including lopinavir/ritonavir in two SHIV-infected macaques; effect on the CD8 subset |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Animal study | PLoS Pathog | Intensified multidrug ART gave long-term viral suppression in SIV-infected macaques; ritonavir's role not confirmed |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Animal study | J Virol | Rapid viral decay in SIV-infected macaques on quadruple ART; ritonavir's role not confirmed |

<!-- review:begin za-lt-20261225-ritonavir-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ritonavir is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00342355](https://clinicaltrials.gov/study/NCT00342355) | Antiretroviral Therapy for Advanced HIV Disease in South Africa | Phase 4 | Completed | 1771 | South African Military Health Services (SAMHS) · Umtata Sickbay · 3 Military Hospital and 4 more | 2004-01 – 2008-08 |
| [NCT03017872](https://clinicaltrials.gov/study/NCT03017872) | Dolutegravir and Darunavir Evaluation in Adults Failing Therapy | Phase 4 | Unknown | 831 | Desmond Tutu HIV Foundation · Clinical HIV Research Unit (CHRU), Wits Health Consotium (Pty) Ltd · Perinatal HIV Research Unit (PHRU), Chris Hani Baragwanath Hospital | 2017-11-23 – 2023-10-31 |
| [NCT00931463](https://clinicaltrials.gov/study/NCT00931463) | A Trial of 2 Options for Second Line Combination Antiretroviral Therapy Following Virological Failure of a Standard Non-nucleoside Reverse Transcripta… | Phase 4 | Completed | 558 | Josha Research · Desmond Tutu HIV Foundation · Chris Hani Baragwanath Hospital | 2009-09 – 2013-08 |
| [NCT06337032](https://clinicaltrials.gov/study/NCT06337032) | A Study to Provide Continued Access to Study Drug to Children and Adolescents Who Have Completed Clinical Studies Involving Gilead HIV Treatments | Phase 4 | Recruiting | 350 | University of Stellenbosch · Enhancing Care Foundation · WITS RHI Research Centre and 4 more | 2024-08-27 – 2034-03 |
| [NCT00055120](https://clinicaltrials.gov/study/NCT00055120) | When to Start Anti-HIV Drugs in Patients With Opportunistic Infections | Phase 4 | Completed | 283 | University of Witwatersrand | 2003-03 – 2007-08 |
| [NCT01513122](https://clinicaltrials.gov/study/NCT01513122) | Bone and Body Comp: A Sub Study of the SECOND-LINE Study | Phase 4 | Completed | 210 | JOSHA Research · Desmond Tutu HIV Foundation · Chris Hani Baragwanath Hospital | 2010-02 – 2013-08 |
| [NCT01637558](https://clinicaltrials.gov/study/NCT01637558) | Optimal Dosing of 1st Line Antituberculosis and Antiretroviral Drugs in Children (a Pharmacokinetic Study) | Phase 4 | Completed | 200 | Red Cross Childrens Hospital · KIDCRU, Tygerberg Hospital, Department of Paediatrics and Child Health, Stellenbosch University, South Africa. · Desmond Tutu Centre | 2012-11 – 2017-07-31 |
| [NCT03675815](https://clinicaltrials.gov/study/NCT03675815) | Body Composition Sub-study of the D2EFT Trial | Phase 4 | Completed | 155 | Perinatal HIV Research Unit, Chris Hani Baragwanath Hospital · Clinical HIV Research Unit, Helen Joseph Hospital · Desmond Tutu HIV Foundation | 2019-12-05 – 2024-01-15 |
| [NCT01691794](https://clinicaltrials.gov/study/NCT01691794) | Safety Sudy of Atazanavir Boosted With Ritonavir in the Treatment of HIV Infection in Pediatric Patients | Phase 4 | Completed | 108 | Local Institution | 2012-11-30 – 2017-02-20 |
| [NCT02348177](https://clinicaltrials.gov/study/NCT02348177) | Pharmacokinetics of Lopinavir/Ritonavir Superboosting in Infants and Young Children Co-infected With HIV and TB | Phase 4 | Completed | 96 | The Children's Infectious Disease Clinical Research Unit; University of Stellenbosch · Enhancing Care Foundation; Wendworth Hospital · Perinatal HIV Research Unit and 2 more | 2013-01 – 2016-12 |
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Wits Health Consortium | 2020-03-19 – 2038-09-30 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Soweto IMPAACT CRS · Shandukani Research CRS · Durban Paediatric HIV CRS and 2 more | 2011-03-01 – 2016-09-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 53 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-ritonavir-1 -->

## South Africa Market Information

No approved-indication text is available in the data compiled for this report. Essential Medicines List status is not stated in the data.

<!-- review:begin za-lic-20261105-ritonavir-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 9 registrations are valid single-ingredient licences. No approved-indication text is available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ritonavir-1 -->

<!-- review:begin za-lic-20261105-ritonavir-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Four further registrations (Emcovir, Paxlovid, Quadrimune, Lopimune 40/10 Oral Pellets) are also valid." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ritonavir-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 44/20.2.8/0128 | Norvir | tablet | Valid |
| 45/20.2.8/0924 | Rinavo | tablet | Valid |
| 51/20.2.8/0154 | Norvir Oral Powder | sachet | Valid |
| 51/20.2.8/0687.686 | Hetrovir 100 | tablet | Valid |
| 57/20.2.8/0360 | Paxlovid | Fct | Valid |

Showing 5 of 60 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-ritonavir-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Ritonavir the data hold 60 registrations, of which 50 are current and 10 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 33 |
| Dosage form | Fct | 7 |
| Dosage form | sachet | 4 |
| Dosage form | capsule | 4 |
| Dosage form | syrup | 1 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 27 |
| Formulation | Combination product | 42 |
| Formulation | Single-ingredient product | 8 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 13 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 9 |
| Registration holder | Abbvie (Pty) Ltd | 5 |
| Registration holder | Cipla Medpro Manufacturing (Pty) Ltd | 3 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Other items: 13 | 17 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 50 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-ritonavir-1 -->

## Safety Considerations

**Contraindications recorded in the knowledge graph (not label text):** long QT syndrome, torsades de pointes, sudden cardiac arrest, heart conduction disease, atrioventricular block, cardiomyopathy, coronary artery disease, myocardial ischemia, pancreatitis, liver disease, cirrhosis, gallbladder disease, hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, hypertriglyceridaemia, hyperbilirubinaemia, Gilbert syndrome, chronic hepatitis B, gout, potassium deficiency, haemophilia and others.

**Drug Interactions:** 100 interactions were identified. Examples of those graded Major: loperamide, triamcinolone and budesonide. Moderate examples include metformin, acarbose, dexamethasone, hydrocortisone, clarithromycin, metronidazole, bupropion and aprepitant. Ritonavir is a strong CYP3A4 inhibitor, which drives many of these.

Please refer to the SAHPRA-approved Professional Information (PI) for label warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for feline acquired immunodeficiency syndrome rests on model score alone, with no trials or literature, so the evidence level is L5. It is also a veterinary disease, not a human indication.

**To proceed, the following is needed:**
- Studies of ritonavir against FIV protease (in vitro and in cats), if a veterinary direction is of interest
- Mechanism of action data
- Extraction of warnings and contraindications from the SAHPRA package insert
- If SIV is pursued, treat it as a preclinical HIV model rather than a repurposing target

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 9 registrations are valid single-ingredient licences" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Four further registrations (Emcovir, Paxlovid, Quadrimune, Lopimune 40/10 Oral Pellets) are also valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2026-12-25 | Registration facts for South Africa (counted over 50 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

