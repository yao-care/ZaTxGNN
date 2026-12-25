---
layout: default
title: Entacapone
parent: Model Prediction Only (L5)
nav_order: 213
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Entacapone: predicted new indication PLA2G6-associated neurodegeneration (evidence level L5). Approved use: Parkinson disease and related parkinsonian syndromes"
monitor_inn: "ENTACAPONE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
---

# Entacapone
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

## Entacapone: From Parkinson Disease to PLA2G6-Associated Neurodegeneration
{: .text-alpha }

## One-Sentence Summary

Entacapone is a COMT inhibitor, originally used as an add-on to levodopa in Parkinson disease and related parkinsonian syndromes.
The TxGNN model predicts it may be effective for **PLA2G6-associated neurodegeneration** (score 0.9976), but **no clinical trials and no publications** specifically support this prediction.
The evidence is model-based only, so this top prediction should be treated as a hypothesis.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Parkinson disease and related parkinsonian syndromes (the SAHPRA registration entries in the data compiled for this report contain no indication text) |
| Predicted New Indication | PLA2G6-associated neurodegeneration |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 6 of 6; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 6 (valid: 6, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for entacapone: "Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells." ([DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd), label version 2026-02-16; accessed 2026-11-19.) Entacapone is generally known as a peripheral COMT inhibitor. By slowing the breakdown of levodopa, it prolongs levodopa's effect. The registered South African products are entacapone tablets (Comtan, Enkobist 200) and Stalevo combination tablets (see the market table below).

<!-- review:begin za-lic-20261124b-entacapone-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Both registered South African products are Stalevo tablets (see the market table below)." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-entacapone-1 -->

PLA2G6-associated neurodegeneration covers a spectrum of disorders, including infantile neuroaxonal dystrophy and an adult-onset dystonia-parkinsonism form. A plausible link is symptomatic relief of parkinsonism in the adult-onset form, by extending levodopa benefit. Entacapone would not address the underlying disease processes (disrupted phospholipid metabolism and brain iron accumulation).

This prediction is therefore supported only by its similarity to the original indication. It has no disease-specific evidence.

### Other Predicted Indications

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Rasmussen subacute encephalitis | 0.9973 | L5 | No clear mechanistic rationale |
| 3 | Myelitis | 0.9963 | L5 | No relevant anti-inflammatory mechanism |
| 4 | Juvenile paralysis agitans (Hunt) | 0.9960 | L5 | Close to the original indication, but benefit would be extrapolated and the score may be inflated by ontology overlap |
| 5 | Transaldolase deficiency | 0.9943 | L5 | No plausible mechanism |
| 6 | Lethal infantile mitochondrial myopathy | 0.9928 | L5 | No mechanism; hepatotoxicity is an added concern |
| 7 | Lewy body dementia | 0.9925 | L5 | Indirect preclinical support only |
| 8 | Fructose-1,6-bisphosphatase deficiency | 0.9922 | L5 | No plausible mechanism |
| 9 | Perisylvian polymicrogyria with cerebellar hypoplasia and arthrogryposis | 0.9906 | L5 | Structural developmental disorder |
| 10 | Progressive supranuclear palsy-corticobasal syndrome | 0.9904 | L5 | Indirect evidence only |

Lewy body dementia (rank 7) and progressive supranuclear palsy-corticobasal syndrome (rank 10) have slightly more supporting material than the top prediction, but this material is background only and does not test entacapone.

## Clinical Trial Evidence

Currently no related clinical trials are registered for the top predicted indication, PLA2G6-associated neurodegeneration.

For lower-ranked predictions, the only trials found are tangential, and none tests entacapone:

| Trial Number | Related Prediction | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|------|---------|
| [NCT04246437](https://clinicaltrials.gov/study/NCT04246437) | Lewy body dementia | Phase 1 | Recruiting | 40 | [18F]F-DOPA PET imaging in autonomic failure (including synucleinopathies); a diagnostic study, not a test of entacapone |
| [NCT02994719](https://clinicaltrials.gov/study/NCT02994719) | PSP-corticobasal syndrome | N/A | Active, not recruiting | 120 | Gait pattern analysis in neurological disease, including parkinsonian disorders; no entacapone intervention |

## Literature Evidence

Currently no related literature is available for the top predicted indication.

For Lewy body dementia (rank 7), two preclinical publications were identified:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39259788](https://pubmed.ncbi.nlm.nih.gov/39259788/) | 2024 | Preclinical (iPSC organoid model) | Science Advances | Cortical organoids with SNCA triplication reproduce alpha-synuclein pathology in Lewy body disease and were used to identify candidate therapeutic drugs |
| [23913715](https://pubmed.ncbi.nlm.nih.gov/23913715/) | 2013 | In vitro study | J Neurosci Res | Examined antiparkinsonian agents for effects on beta-amyloid and alpha-synuclein oligomer formation; indirect preclinical support only |

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 32/5.4.1/0684 | Comtan | tablet | Valid (status not confirmed by SAHPRA) |
| 49/5.4.1/1067 | Enkobist 200 | Fct | Valid |
| 38/5.4.1/0137 | Stalevo 150/37.5 | tablet | Valid |
| 38/5.4.1/0138 | Stalevo 100/25 | tablet | Valid |
| 8/5.4.1/0067 | Stalevo 50/12.5 | tablet | Valid (status not confirmed by SAHPRA) |

Showing 5 of 6 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report do not state Essential Medicines List (EML) status.

<!-- review:begin za-lic-20261105-entacapone-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid and none are cancelled. The data compiled for this report do not state Essential Medicines List (EML) status." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-entacapone-1 -->

<!-- review:begin za-lf-20261225-entacapone-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Entacapone the data hold 6 registrations, of which 6 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 5 |
| Dosage form | Fct | 1 |
| Pharmacological classification | 5.4.1 Anti-Parkinsonism preparations | 3 |
| Formulation | Combination product | 4 |
| Formulation | Single-ingredient product | 2 |
| Registration holder | Equity Pharmaceutical (Pty) Ltd | 3 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 6 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-entacapone-1 -->

## Safety Considerations

The package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

**Contraindication signals from the knowledge graph** (not label text, so they must be verified against the PI). They include:
- Cardiovascular: myocardial infarction, coronary thrombosis, sudden cardiac arrest, heart conduction disease, orthostatic hypotension, postural orthostatic tachycardia syndrome
- Neurological and psychiatric: epilepsy, drug-induced dyskinesia, multiple system atrophy, psychotic disorder, schizoaffective disorder, schizophreniform disorder, anxiety disorder, neurotic disorder, dysthymic disorder, mental disorder
- Organ disease: liver disease, kidney disease, gallbladder disease
- Gastrointestinal: gastric ulcer, peptic ulcer disease, diarrhoeal disease
- Eye: open-angle glaucoma, angle-closure glaucoma
- Metabolic and other: diabetes mellitus, diabetic ketoacidosis, melanoma, haemoglobinopathy, pyoureter

**Drug interactions:** 82 interactions were recorded. Those listed below come from DDInter.
- Moderate severity: epinephrine (including ophthalmic and topical forms), morphine (including liposomal), dronabinol, opium, nabilone, metoclopramide, iron
- Severity unknown: pantoprazole, omeprazole, lansoprazole, doxycycline, metformin, atropine, lactulose, prednisone, simvastatin, potassium chloride

Hepatotoxicity has been noted as a concern in the mitochondrial disease prediction (by analogy with tolcapone). Liver safety would need particular attention in any metabolic or mitochondrial population.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, PLA2G6-associated neurodegeneration, rests on model score alone (L5), with no trials or literature. Any benefit would be limited to symptomatic parkinsonism and would be extrapolated from Parkinson disease. The safety data from the package insert are also missing, which blocks progression to safety screening.

**To proceed, the following is needed:**
- SAHPRA package insert warnings and contraindications (download and parse the PI)
- Mechanism of action data (e.g. from DrugBank)
- Disease-specific clinical evidence (case series or trials) of entacapone with levodopa in PLA2G6-related dystonia-parkinsonism
- Review of whether the high score for juvenile parkinsonism reflects real signal or ontology overlap with the original indications
- If a follow-up is wanted, Lewy body dementia and PSP-corticobasal syndrome could be framed as research questions (L4). This would require direct clinical data and an assessment of psychosis risk in Lewy body dementia.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid and none are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-11-24 | Corrected: "Both registered South African products are Stalevo tablets (see the market table below)." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 6 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

