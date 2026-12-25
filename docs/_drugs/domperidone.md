---
layout: default
title: Domperidone
parent: Model Prediction Only (L5)
nav_order: 195
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
description: "Domperidone: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not stated in the SAHPRA registration data. Pharmacology data describ…"
monitor_inn: "DOMPERIDONE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Domperidone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Domperidone: From Upper Gastrointestinal Symptoms to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Domperidone is a peripheral dopamine D2/D3 receptor antagonist used to manage dyspepsia, heartburn, epigastric pain, nausea and vomiting.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**,
but at present there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the SAHPRA registration data. Pharmacology data describe use for dyspepsia, heartburn, epigastric pain, nausea and vomiting |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9908 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 7 of 9) |
| Number of SAHPRA Registrations | 9 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of domperidone as: Dopamine D2 receptor antagonist ([ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916), CC BY-SA 3.0; accessed 2026-11-19.) Domperidone is generally known as a peripheral D2/D3 dopamine receptor antagonist and prokinetic agent, and the pharmacology data confirm binding to the D2 (DRD2) and D3 (DRD3) receptors.

NSIAD is caused by gain-of-function mutations in the vasopressin V2 receptor (AVPR2) or, in some cases, in GNAS. These mutations cause water retention and low blood sodium (hyponatraemia) even though vasopressin is undetectable. No established mechanism links dopamine D2/D3 antagonism to V2 receptor signalling or to renal water handling. One speculative link is that domperidone raises prolactin and may influence the hypothalamic-pituitary axis. This is unlikely to affect constitutively active V2 receptors in the kidney.

The high score (rank 4550) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, such as shared hyponatraemia, electrolyte or neuroendocrine features, rather than real pharmacological relevance or biological evidence. The prediction should be regarded as a hypothesis only. Similarity between the original and predicted indications has not been assessed.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin za-lt-20261225-domperidone-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Domperidone is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT02699385](https://clinicaltrials.gov/study/NCT02699385) | A Study to Evaluate the Safety and Efficacy of Domperidone in Pediatric Participants With Nausea and Vomiting Due to Acute Gastroenteritis | Phase 3 | Terminated | 10 | Cape Town · Durban · Krugersdorp and 4 more | 2015-12-07 – 2017-08-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-domperidone-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 31/5.7.2/0330 | Vomidon | tablet | Valid |
| 42/5.7.2/0836 | Bio-domperidone | tablet | Valid |
| 52/5.7.2/0563 | Domperidone Cipla | Odt | Valid |
| A38/5.7.2/0636 | Vomi-guard | tablet | Valid |
| K/5.7.2/261 | Motilium | tablet | Valid |

Showing 5 of 9 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status was not available in the data compiled for this report.

<!-- review:begin za-lf-20261225-domperidone-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Domperidone the data hold 9 registrations, of which 7 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 6 |
| Dosage form | Odt | 1 |
| Pharmacological classification | 5.7.2 Anti-emetics and antivertigo preparations | 5 |
| Pharmacological classification | Not Indicated | 1 |
| Formulation | Single-ingredient product | 7 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 2 |
| Registration holder | Ranbaxy (SA) (Pty) Ltd | 1 |
| Registration holder | Biotech Laboratories (Pty) Ltd | 1 |
| Registration holder | Cipla Medpro (Pty) Ltd | 1 |
| Registration holder | Johnson & Johnson (Pty) Ltd û Cape Town | 1 |
| Registration holder | Other items: 1 | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 7 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-domperidone-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease contraindication links in the TxGNN knowledge graph, not from label text): long QT syndrome, familial long QT syndrome, torsades de pointes, liver disease, gallbladder disease. These should be confirmed against the approved Professional Information (PI).
- **Pharmacological targets**: dopamine D2 receptor (DRD2) and D3 receptor (DRD3). No drug-drug interaction entries with a severity level were returned.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings, contraindications and interaction information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone (L5). No clinical trials or publications support it, and there is no plausible pharmacological link between D2/D3 antagonism and the V2 receptor mechanism of NSIAD. The knowledge-graph QT-related contraindication signals add a safety concern, and NSIAD is a rare condition often driven by a genetic cause.

**To proceed, the following is needed:**
- Retrieval and review of the SAHPRA package insert (PI) for warnings, contraindications and the approved indication
- Confirmed mechanism of action data for domperidone
- Preclinical or mechanistic evidence for any effect on AVPR2/GNAS signalling or renal water handling
- A systematic literature search for case reports or studies in NSIAD or related hyponatraemia
- Assessment of QT-prolongation risk in the target population, which is likely to include children, since NSIAD often presents in infancy
- Route compatibility assessment, which is still pending

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data for domperidone is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916) |
| 2026-12-25 | Registration facts for South Africa (counted over 7 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

