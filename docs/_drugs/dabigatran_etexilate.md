---
layout: default
title: Dabigatran Etexilate
parent: Model Prediction Only (L5)
nav_order: 162
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dabigatran Etexilate: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not available in the registration data (the anticoagulant use is infe…"
monitor_inn: "Dabigatran etexilate"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Dabigatran etexilate: From Thromboembolic Anticoagulation to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Dabigatran etexilate is an oral direct thrombin inhibitor, marketed in South Africa as an anticoagulant. The original indication text is not recorded in the data compiled for this report.
The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but there are **0 clinical trials** and only **1 publication** (a drug-interaction study of a different compound), so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the registration data (the anticoagulant use is inferred from the drug class) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 18 of 18) |
| Number of SAHPRA Registrations | 18 (valid: 18) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dabigatran etexilate: "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901), label version 2026-11-02; accessed 2026-11-19.) Dabigatran is known to be a direct thrombin (factor IIa) inhibitor.

The link to sclerosing cholangitis is speculative. Thrombin and PAR signalling may contribute to liver fibrosis and inflammation, but this has not been established for diseases of the bile ducts. The single linked publication (PMID 36906733) is a drug-interaction study of cilofexor, a different compound. It does not test dabigatran in this disease. The very high TxGNN score is a computational prediction only.

Other top-ranked predictions are weaker still. One is a bleeding disorder (primary platelet release disorder), where an anticoagulant would be expected to raise bleeding risk. Others are lipid disorders, with no plausible mechanistic link and no evidence. These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered for sclerosing cholangitis.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | In vitro / drug-interaction pharmacology | Clinical Pharmacokinetics | Evaluates CYP450 and transporter-mediated drug interaction potential of cilofexor, an FXR agonist in development for primary sclerosing cholangitis and NASH. It does not evaluate dabigatran efficacy. |

<!-- review:begin za-lt-20261225-dabigatran_etexilate-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dabigatran Etexilate is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1562 Boehringer Ingelheim Investigational Site · 1160.26.1569 Boehringer Ingelheim Investigational Site · 1160.26.1561 Boehringer Ingelheim Investigational Site and 6 more | 2005-12 |
| [NCT02239120](https://clinicaltrials.gov/study/NCT02239120) | Dabigatran Etexilate for Secondary Stroke Prevention in Patients With Embolic Stroke of Undetermined Source (RE-SPECT ESUS) | Phase 3 | Completed | 5390 | University of Pretoria · Dr. Moodley and Dr. Sarvan | 2014-11-27 – 2018-08-14 |
| [NCT00168818](https://clinicaltrials.gov/study/NCT00168818) | Dabigatran Etexilate in Extended Venous Thromboembolism (VTE) Prevention After Hip Replacement Surgery | Phase 3 | Completed | 3494 | 1160.48.02701 Boehringer Ingelheim Investigational Site · 1160.48.02704 Boehringer Ingelheim Investigational Site · 1160.48.02703 Boehringer Ingelheim Investigational Site and 1 more | 2004-11 |
| [NCT00329238](https://clinicaltrials.gov/study/NCT00329238) | Secondary Prevention of Venous Thrombo Embolism (VTE). | Phase 3 | Completed | 2867 | 1160.47.27001 Boehringer Ingelheim Investigational Site · 1160.47.27002 Boehringer Ingelheim Investigational Site · 1160.47.27006 Boehringer Ingelheim Investigational Site and 3 more | 2006-05 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.27001 Boehringer Ingelheim Investigational Site · 1160.46.27013 Boehringer Ingelheim Investigational Site · 1160.46.27007 Boehringer Ingelheim Investigational Site and 5 more | 2008-04 |
| [NCT00291330](https://clinicaltrials.gov/study/NCT00291330) | Efficacy and Safety of Dabigatran Compared to Warfarin for 6 Month Treatment of Acute Symptomatic Venous Thromboembolism | Phase 3 | Completed | 2564 | 1160.53.27007 Boehringer Ingelheim Investigational Site · 1160.53.27001 Boehringer Ingelheim Investigational Site · 1160.53.27002 Boehringer Ingelheim Investigational Site and 6 more | 2006-02 |
| [NCT00168805](https://clinicaltrials.gov/study/NCT00168805) | RE-MODEL Dabigatran Etexilate 150mg or 220mg Once Daily (o.d.) Versus (v.s.) Enoxaparin 40mg o.d. for Prevention of Thrombosis After Knee Surgery | Phase 3 | Completed | 2101 | 1160.25.02701 Boehringer Ingelheim Investigational Site · 1160.25.02703 Boehringer Ingelheim Investigational Site · 1160.25.02702 Boehringer Ingelheim Investigational Site | 2004-11 |
| [NCT00657150](https://clinicaltrials.gov/study/NCT00657150) | Dabigatran Etexilate Compared With Enoxaparin in Prevention of Venous Thromboembolism (VTE) Following Total Hip Arthroplasty | Phase 3 | Completed | 2055 | 1160.64.1801 Boehringer Ingelheim Investigational Site · 1160.64.1804 Boehringer Ingelheim Investigational Site · 1160.64.1802 Boehringer Ingelheim Investigational Site | 2008-03 |
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | University of Kwazulu-Natal · Grey's Hospital · University of the Free State and 1 more | 2013-01 – 2018-03-01 |
| [NCT00558259](https://clinicaltrials.gov/study/NCT00558259) | Twice-daily Oral Direct Thrombin Inhibitor Dabigatran Etexilate in the Long Term Prevention of Recurrent Symptomatic VTE | Phase 3 | Completed | 1353 | 1160.63.27003 Boehringer Ingelheim Investigational Site · 1160.63.27007 Boehringer Ingelheim Investigational Site · 1160.63.27009 Boehringer Ingelheim Investigational Site and 1 more | 2007-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-dabigatran_etexilate-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 42/8.2/0130 | Pradaxa | capsule | Valid |
| 42/8.2/0131 | Pradaxa | capsule | Valid |
| 45/8.2/0162 | Pradaxa | capsule | Valid |
| 56/8.2/0689.686 | Dabitrin 75 Mg | capsule | Valid |
| 56/8.2/0690.687 | Dabitrin 110Mg | capsule | Valid |

Showing 5 of 18 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-dabigatran_etexilate-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient oral products. Essential Medicines List (EML) status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-dabigatran_etexilate-1 -->

<!-- review:begin za-lf-20261225-dabigatran_etexilate-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Dabigatran Etexilate the data hold 18 registrations, of which 18 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 18 |
| Pharmacological classification | 8.2 Anticoagulants | 3 |
| Formulation | Single-ingredient product | 18 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 9 |
| Registration holder | Ingelheim Pharmaceuticals (Pty) Ltd û Ferndale | 3 |
| Registration holder | Dr ReddyÆs Laboratories (Pty) Ltd | 3 |
| Registration holder | Pharma Dynamics (Pty) Ltd | 3 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 18 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-dabigatran_etexilate-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease edges in the TxGNN knowledge graph, not label text): blood coagulation disease, anaemia, macrocytic anaemia and intracerebral haemorrhage.
- **Bleeding risk in platelet and coagulation disorders:** several predicted indications are bleeding disorders, where an anticoagulant is mechanistically inappropriate.
- **Drug interactions:** Dabigatran is a P-gp substrate, so interactions with some antiretrovirals (for example boosted protease inhibitors) are a practical concern. No interaction records were retrieved.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5). There are no clinical trials, and the only publication does not study dabigatran. The mechanistic link is speculative, and the bleeding risk and knowledge-graph contraindication signals argue for caution.

**To proceed, the following is needed:**
- The SAHPRA package insert, to confirm approved indications, warnings and contraindications (a blocking gap)
- Mechanism of action data from DrugBank
- Preclinical or clinical evidence of dabigatran in cholestatic or fibrotic liver disease
- A hepatobiliary safety and bleeding risk assessment in patients with sclerosing cholangitis, including portal hypertension and varices

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient oral products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-25 | Registration facts for South Africa (counted over 18 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

