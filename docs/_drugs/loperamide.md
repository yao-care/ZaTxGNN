---
layout: default
title: Loperamide
parent: Model Prediction Only (L5)
nav_order: 300
drugbank_id: DB00836
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Loperamide: predicted new indication Acute contagious conjunctivitis (evidence level L5). Approved use: Diarrhoeal disease, dysentery"
monitor_inn: "Loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "chronic follicular conjunctivitis", "parasitic conjunctivitis", "conjunctival folliculosis", "serous conjunctivitis except viral", "Angelucci syndrome"]
---

# Loperamide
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

## Loperamide: From Diarrhoeal Disease to Acute Contagious Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Loperamide is an antimotility drug originally used to treat diarrhoeal disease and dysentery symptoms. The TxGNN model predicts it may be effective for **acute contagious conjunctivitis**, but there are **0 clinical trials** and **0 publications** supporting this prediction. The prediction appears to be a TxGNN model (deep learning) artefact rather than a pharmacological signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Diarrhoeal disease, dysentery |
| Predicted New Indication | Acute contagious conjunctivitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 16 of 22) |
| Number of SAHPRA Registrations | 22 (valid: 16) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for loperamide: "In vitro and animal studies show that loperamide hydrochloride capsules act by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall." ([DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b), label version 2026-07-09; accessed 2026-11-19.) Loperamide is generally understood as a peripheral mu-opioid receptor agonist acting on gut myenteric neurons to reduce motility. Its efficacy in symptomatic diarrhoea is established.

For acute contagious conjunctivitis, no credible mechanistic link was identified. Loperamide has no known anti-infective or anti-inflammatory action in the eye. The high TxGNN score (ranked 366th overall) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The other top-ranked predictions are also mostly conjunctivitis variants (conjunctivitis, pseudomembranous, chronic follicular, parasitic, serous, conjunctival folliculosis), plus Angelucci syndrome, which also lack supporting evidence.

Predictions closer to the original use fare no better. For **amebic dysentery** (score 0.9995), loperamide has no antiparasitic activity, and the literature points to harm (see below). For **gastroduodenitis** (score 0.9977), the only publication is a safety case report.

## Clinical Trial Evidence

Currently no related clinical trials registered for acute contagious conjunctivitis. No SANCTR or PACTR entries were identified in the data compiled for this report.

## Literature Evidence

Currently no related literature available for acute contagious conjunctivitis.

For context, literature found for other predicted indications consists of safety signals, not evidence of benefit:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17241255](https://pubmed.ncbi.nlm.nih.gov/17241255/) | 2007 | Case report | J Travel Med | Fulminant amoebic colitis and toxic megacolon, possibly worsened by heavy loperamide use (amebic dysentery) |
| [3893119](https://pubmed.ncbi.nlm.nih.gov/3893119/) | 1985 | Review | Am J Med | Overview of non-fluid therapy for acute diarrhoea (amebic dysentery) |
| [41924411](https://pubmed.ncbi.nlm.nih.gov/41924411/) | 2026 | Case report | Cureus | Loperamide-induced respiratory depression in severe chemotherapy-related GI inflammation (gastroduodenitis) |

## South Africa Market Information

Approved indication text and manufacturer details were not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-loperamide-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Loperamide is registered in South Africa as a single-ingredient product under 4 valid registrations. Approved indication text and manufacturer details were not available in the data compiled for this report." Removed: it described the products as single-ingredient or combination products in a way that did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-loperamide-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/11.9/0140 | Dis-chem anti-diarrhoeal | tablet | Valid |
| A39/11.9/0407 | Cipla-loperamide | tablet | Valid |
| H/11.9/152 | Imodium | tablet | Valid |
| U/11.9/213 | Imodium | capsule | Valid |
| V/11.9/213 | Gastron | tablet | Valid |

Showing 5 of 22 registrations (valid registrations first).

<!-- licenses:end -->

No ophthalmic formulation is registered.

<!-- review:begin za-lic-20261105-loperamide-2 -->

> **Review correction (2026-11-05)**: Originally stated: "No ophthalmic formulation is registered; the available forms are oral tablets and syrup." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-loperamide-2 -->

<!-- review:begin za-lf-20261225-loperamide-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Loperamide the data hold 22 registrations, of which 16 are current and 6 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 8 |
| Dosage form | syrup | 4 |
| Dosage form | capsule | 1 |
| Dosage form | Mlt | 1 |
| Dosage form | solution | 1 |
| Dosage form | drops | 1 |
| Pharmacological classification | 11.9 Antidiarrhoeals | 14 |
| Pharmacological classification | 11.9.2 Special combinations | 1 |
| Formulation | Single-ingredient product | 8 |
| Formulation | Combination product | 8 |
| Registration holder | Adcock Ingram Limited | 5 |
| Registration holder | Pharmacare Limited û Woodmead | 3 |
| Registration holder | Johnson & Johnson (Pty) Ltd û East London | 3 |
| Registration holder | Mothopo Pharma Chem | 2 |
| Registration holder | Cipla Medpro (Pty) Ltd | 1 |
| Registration holder | Other items: 2 | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 16 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-loperamide-1 -->

## Safety Considerations

- **Disease contraindications (from the knowledge graph, not label text):** liver disease, gallbladder disease, paralytic ileus, intestinal obstruction, familial visceral myopathy, dysentery, diarrhoeal disease, infectious diarrhoeal disease, intestinal infectious disease.
- **Safety signals in the literature:** toxic megacolon with amoebic colitis (antimotility agents in invasive infection), and respiratory depression when gut barrier integrity is impaired and systemic exposure rises.
- **Drug interactions:** 100 interactions were recorded. Examples of **Major** interactions: abiraterone, ranitidine, fosamprenavir, gemfibrozil. Examples of **Moderate** interactions: codeine, dihydrocodeine, tramadol, chlorpheniramine, cetirizine, salbutamol, ethanol, galantamine, gemifloxacin, gilteritinib, alfuzosin.

Please refer to the SAHPRA-approved Professional Information (PI) for official warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with no trials, no literature, and no plausible mechanism for an infectious ocular condition. The nearest alternative predictions (amebic dysentery, gastroduodenitis) show safety concerns rather than benefit.

**To proceed, the following is needed:**
- Mechanism of action data (e.g. from DrugBank) to allow a proper mechanistic assessment
- SAHPRA Professional Information, including warnings, contraindications and approved indications
- A credible biological rationale for ocular use, followed by preclinical evidence, before any clinical consideration
- An ocular-route formulation assessment, since only oral forms are registered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Loperamide is registered in South Africa as a single-ingredient product under 4 valid registrations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "the available forms are oral tablets and syrup" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) |
| 2026-12-25 | Registration facts for South Africa (counted over 16 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

