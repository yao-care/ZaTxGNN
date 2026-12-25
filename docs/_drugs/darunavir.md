---
layout: default
title: Darunavir
parent: Moderate Evidence (L3-L4)
nav_order: 164
evidence_level: L4
indication_count: 4
last_modified_at: 2026-11-20
description: "Darunavir: predicted new indication Simian immunodeficiency virus infection (evidence level L4). Approved use: HIV infection / AIDS"
monitor_inn: "DARUNAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
---

# Darunavir
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **4** 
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

## Darunavir: From HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Darunavir is an HIV-1 protease inhibitor, originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus (SIV) infection**, but there are **no registered clinical trials** and only **4 publications**, all preclinical studies in macaques that mainly tested antiretroviral combinations rather than darunavir alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infection / AIDS (the registration record in South Africa has no approved indication text) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L4 |
| South Africa Market Status | Marketed (valid licences: 31 of 37; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 37 (valid: 31, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for darunavir: "Darunavir is an HIV-1 antiviral drug. […] Darunavir is an inhibitor of the HIV-1 protease. It selectively inhibits the cleavage of HIV-1 encoded Gag-Pol polyproteins in infected cells, thereby preventing the formation of mature virus particles." ([DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f), label version 2025-08-29; accessed 2026-11-19.) Darunavir is a known HIV-1 protease inhibitor, and its efficacy in HIV infection is established.

SIV is a lentivirus closely related to HIV, and its protease is homologous to HIV protease. It is therefore biologically plausible that a protease inhibitor would act on SIV, which fits the high TxGNN score.

This prediction has little repurposing value for human use. SIV infection occurs in non-human primates and is mainly relevant as a research model for HIV cure and viral reservoir studies. Darunavir is already approved for HIV in humans, so this is not a new human indication.

Other predictions from the model were weaker:
- **Feline acquired immunodeficiency syndrome (veterinary):** a mechanistic rationale exists, but FIV protease differs from HIV-1 protease in substrate specificity and inhibitor sensitivity. No trials or literature were found.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter:** no clear mechanistic link was identified, and the score likely reflects TxGNN model (deep learning) artifacts.
- **Obsolete familial combined hyperlipidemia:** the disease term is obsolete, and protease inhibitors are associated with dyslipidaemia as an adverse effect, which argues against benefit.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Preclinical (non-human primate) | PLoS One | Suppressive combination ART plus the HDAC inhibitor SAHA in SIV-infected Chinese rhesus macaques, as a model of viral reservoirs |
| [26150024](https://pubmed.ncbi.nlm.nih.gov/26150024/) | 2016 | Preclinical (non-human primate) | AIDS Res Hum Retroviruses | Comparison of two coformulated injectable cART regimens in SIVmac239-infected rhesus macaques |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Preclinical (non-human primate) | PLoS Pathog | Highly intensified multidrug ART induced long-term viral suppression and restricted the viral reservoir in a simian AIDS model |
| [21505294](https://pubmed.ncbi.nlm.nih.gov/21505294/) | 2011 | Preclinical (non-human primate) | AIDS | Auranofin restricted the viral reservoir in the monkey AIDS model and contained viral load after ART suspension |

All four studies are indirect: they test ART regimens or adjunct agents, not darunavir alone.

---

<!-- review:begin za-lt-20261225-darunavir-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Darunavir is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT03017872](https://clinicaltrials.gov/study/NCT03017872) | Dolutegravir and Darunavir Evaluation in Adults Failing Therapy | Phase 4 | Unknown | 831 | Desmond Tutu HIV Foundation · Clinical HIV Research Unit (CHRU), Wits Health Consotium (Pty) Ltd · Perinatal HIV Research Unit (PHRU), Chris Hani Baragwanath Hospital | 2017-11-23 – 2023-10-31 |
| [NCT01641367](https://clinicaltrials.gov/study/NCT01641367) | A5288/MULTI-OCTAVE: Management Using Latest Technologies to Optimize Combination Therapy After Viral Failure | Phase 4 | Completed | 545 | University of the Witwatersrand Helen Joseph (WITS HJH) CRS (11101) · Family Clinical Research Unit (FAM-CUR) CRS (8950) · Durban Adult HIV CRS (11201) and 1 more | 2013-02-22 – 2018-12-31 |
| [NCT03675815](https://clinicaltrials.gov/study/NCT03675815) | Body Composition Sub-study of the D2EFT Trial | Phase 4 | Completed | 155 | Perinatal HIV Research Unit, Chris Hani Baragwanath Hospital · Clinical HIV Research Unit, Helen Joseph Hospital · Desmond Tutu HIV Foundation | 2019-12-05 – 2024-01-15 |
| [NCT00524368](https://clinicaltrials.gov/study/NCT00524368) | A Study to Compare Effectiveness and Safety of Darunavir/Ritonavir (DRV/Rtv) 800mg/100mg Once Daily Versus DRV/Rtv 600mg/100mg Twice Daily in Early Tr… | Phase 3 | Completed | 590 | Cape Town · Cyrildene Johannesburg Gauteng · Dundee and 5 more | 2007-10 – 2011-10 |
| [NCT02671383](https://clinicaltrials.gov/study/NCT02671383) | Evaluation of Low-dose Darunavir in a Switch Study | Phase 3 | Completed | 300 | Charlotte Maxeke Johannesburg Academic Hospital | 2016-06-30 – 2018-05-16 |
| [NCT01281813](https://clinicaltrials.gov/study/NCT01281813) | TMC114IFD3001 - Study Providing Continued Access to Treatment With Darunavir (DRV)/Ritonavir(Rtv) in HIV1 Infected Adults, Adolescents and Children Ag… | Phase 3 | Completed | 145 | Cape Town · Cyrildene Johannesburg Gauteng · Dundee and 5 more | 2011-08-08 – 2021-07-29 |
| [NCT00355524](https://clinicaltrials.gov/study/NCT00355524) | A Phase 2 Study to Evaluate Pharmacokinetics, Safety and Efficacy of TMC114/Ritonavir (Rtv) in Human Immunodeficiency Virus (HIV)-1 Infected Children… | Phase 2 | Completed | 80 | Cape Town Cape · Durban · Johannesburg Gauteng | 2006-06 – 2011-03 |
| [NCT01138605](https://clinicaltrials.gov/study/NCT01138605) | TMC114-TiDP29-C232 - Study Providing Continued Access to Treatment With Darunavir (DRV)/Ritonavir (Rtv) for Children Coming From Any of the Three Ongo… | Phase 2 | Completed | 46 | Durban Kwazulu Natal · Gauteng · Johannesburg | 2010-10-13 – 2017-11-23 |
| [NCT00919854](https://clinicaltrials.gov/study/NCT00919854) | A Safety Study to Evaluate the Antiviral Activity of Darunavir in Combination With Ritonavir in HIV 1 Infected Children | Phase 2 | Completed | 27 | Durban · Johannesburg · Johannesburg Gauteng | 2009-09 – 2011-02 |
| [NCT03892161](https://clinicaltrials.gov/study/NCT03892161) | Clinical Evaluation of Adjusted Doses of Darunavir/Ritonavir With Rifampicin in HIV-infected Volunteers | Phase 1 | Terminated | 17 | Clinical Research Centre | 2018-04-12 – 2018-11-22 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-darunavir-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 41/20.2.8/0747 | Prezista | tablet | Valid (status not confirmed by SAHPRA) |
| 45/20.2.8/0616 | Prezista | tablet | Valid |
| 46/20.2.8/0850 | Prezista | tablet | Valid |
| 46/20.2.8/0851 | Prezista | tablet | Valid |
| 47/20.2.8/1173 | Prezista 400Mg | Fct | Valid |

Showing 5 of 37 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status is not available in the data compiled for this report.

---

<!-- review:begin za-lf-20261225-darunavir-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Darunavir the data hold 37 registrations, of which 31 are current and 6 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 23 |
| Dosage form | Fct | 8 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 12 |
| Formulation | Single-ingredient product | 19 |
| Formulation | Combination product | 12 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 15 |
| Registration holder | Janssen Pharmaceutica (Pty) Ltd | 4 |
| Registration holder | Aurobindo Pharma (Pty) Ltd | 3 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 3 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 3 |
| Registration holder | Other items: 1 | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 31 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-darunavir-1 -->

## Safety Considerations

**Knowledge-graph contraindication signals** (from drug-disease relationships, not from label text, so they must be verified against the Professional Information):
- Liver failure, liver disease, cirrhosis of liver
- Chronic hepatitis B and C virus infection
- Gallbladder disease
- Hyperglycaemia, diabetes mellitus, diabetic ketoacidosis
- Hypertriglyceridaemia
- Haemophilia

**Drug Interactions:** 100 interactions were identified in the DDInter database. Most listed ones are Moderate, including:
- Antidiabetic agents (acarbose, metformin, pioglitazone, alogliptin, saxagliptin, canagliflozin, dapagliflozin, albiglutide, chlorpropamide, acetohexamide)
- Corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone)
- Aprepitant and clarithromycin
- **Major:** cisapride

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting evidence is four indirect preclinical macaque studies, with no clinical trials. SIV infection is not a human disease, so the prediction adds little repurposing value beyond darunavir's existing HIV indication.

**To proceed, the following is needed:**
- Retrieve the SAHPRA package insert to obtain warnings, contraindications and the approved indication (a blocking gap for safety screening)
- Obtain detailed mechanism of action data from DrugBank
- Studies testing darunavir specifically against SIV, if the research question is to be pursued
- Confirm whether any research or veterinary use justifies further evaluation, since the other predicted indications (feline AIDS, the rare neurodevelopmental disorder, obsolete hyperlipidaemia) have no supporting evidence and the last carries a possible safety concern

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f) |
| 2026-12-25 | Registration facts for South Africa (counted over 31 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

