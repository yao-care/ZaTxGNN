---
layout: default
title: Bisoprolol
parent: Model Prediction Only (L5)
nav_order: 74
drugbank_id: DB00612
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "BISOPROLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Bisoprolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). In South Africa: 93 SAHPRA registrations (84 valid)"
---

# Bisoprolol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Bisoprolol: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Bisoprolol is a selective beta-1 blocker, originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on model prediction alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 84 of 93; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 93 (valid: 84, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

*Note: The SAHPRA records compiled for this report contain no approved-indication text, so the original indication cannot be taken from them.*

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for bisoprolol: "BISOPROLOL FUMARATE is a beta 1 -selective (cardioselective) adrenoceptor blocking agent without significant membrane stabilizing activity or intrinsic sympathomimetic activity in its therapeutic dosage range. Cardioselectivity is not absolute, however, and at higher doses (≥ 20 mg) bisoprolol fumarate also inhibits beta 2 -adrenoceptors, chiefly located in the bronchial and vascular musculature; to retain selectivity it is therefore important to use the lowest effective dose." ([DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e), label version 2026-11-11; accessed 2026-11-19.) Based on known information, bisoprolol is a beta-1 selective blocker, its efficacy in hypertension is established, and mechanistically it may be applicable to hypertension-related conditions.

Malignant hypertensive renal disease is a severe end-organ complication of hypertension, so the high score most likely reflects its close relationship to the approved indication rather than a new mechanism. Beta-1 blockade reduces heart rate, cardiac output and renin release, which may help lower blood pressure in general.

Important caveats: beta-blockers are not first-line treatment for hypertensive emergencies, and no data compiled for this report show a renal benefit. This prediction is essentially an extension of the existing antihypertensive indication.

Other predictions with similar scores were also generated (all Hold):
- **Malignant renovascular hypertension** (0.9994, L5): beta-1 blockade reduces renin release, which is plausible, but this emergency is generally managed with other agents and revascularisation.
- **Pulmonary hypertension, unclear multifactorial mechanism** (0.9993, L5): beta-blockade is not an established treatment, and there are concerns about right ventricular function and cardiac output. The prediction likely reflects the shared word "hypertension".
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (0.9993, L4): only indirect evidence (see below).
- **Braddock syndrome** (0.9991, L5): no clear mechanistic rationale, and the condition is rare and poorly characterised.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for the top predicted indication (or for any of the other four predictions).

---

## Literature Evidence

Currently no related literature available for malignant hypertensive renal disease.

For the fourth-ranked prediction (pulmonary hypertension owing to lung disease and/or hypoxia), eight publications were retrieved. None is a clinical study of bisoprolol in pulmonary hypertension, so they offer indirect context only:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23506636](https://pubmed.ncbi.nlm.nih.gov/23506636/) | 2013 | Clinical comparison | Int J Cardiol | CARNEBI trial: carvedilol vs nebivolol vs bisoprolol in moderate heart failure |
| [19789971](https://pubmed.ncbi.nlm.nih.gov/19789971/) | 2009 | Review | Cardiovasc Drugs Ther | Effects of beta-blockers on lung function in heart failure; the traditional view that they are unsuitable with impaired lung function has been challenged |
| [18845967](https://pubmed.ncbi.nlm.nih.gov/18845967/) | 2008 | Physiological study | Med Sci Sports Exerc | Beta-adrenergic blockade and chemoreflex contributions to exercise capacity |
| [23706341](https://pubmed.ncbi.nlm.nih.gov/23706341/) | 2013 | Physiological study | J Am Soc Echocardiogr | Left ventricular adaptation to acute hypoxia, with and without beta-1 inhibition |
| [32363697](https://pubmed.ncbi.nlm.nih.gov/32363697/) | 2020 | Preclinical | Fundam Clin Pharmacol | Bisoprolol protects myocardial cells from ischaemia-reperfusion injury via PI3K/AKT/GSK3β |
| [27687650](https://pubmed.ncbi.nlm.nih.gov/27687650/) | 2016 | Preclinical (in vitro) | Nan Fang Yi Ke Da Xue Xue Bao | Bisoprolol pretreatment and hypoxia/reoxygenation injury in H9c2 cardiomyocytes |
| [39088923](https://pubmed.ncbi.nlm.nih.gov/39088923/) | 2024 | Preclinical (animal) | Int Immunopharmacol | Diosmin plus bisoprolol attenuate cobalt chloride-induced cardiotoxicity |
| [12887136](https://pubmed.ncbi.nlm.nih.gov/12887136/) | 2003 | Case report | Hypertens Res | Two cases of pheochromocytoma with tetralogy of Fallot |

None addresses pulmonary vascular pressure or outcomes in pulmonary hypertension.

---

## South Africa Market Information

Most listed products appear to be bisoprolol combination tablets (e.g. with hydrochlorothiazide or amlodipine, judging by the product names). Approved-indication text and Essential Medicines List status are not available in the data compiled for this report. The first five registrations are shown:

<!-- review:begin za-lic-20261105-bisoprolol-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Nine valid SAHPRA registrations exist, all listed as single-ingredient records (no cancelled registrations). Most listed products appear to be bisoprolol combination tablets (e.g. with hydrochlorothiazide or amlodipine, judging by the product names)." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-bisoprolol-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 36/6.1/0457 | Cardicor | tablet | Valid |
| 36/6.1/0458 | Cardicor | tablet | Valid |
| 36/6.1/0459 | Cardicor | tablet | Valid |
| 37/5.2/0010 | Adco-bisocor | tablet | Valid |
| 37/5.2/0011 | Adco-bisocor | tablet | Valid |

Showing 5 of 93 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-bisoprolol-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Bisoprolol the data hold 93 registrations, of which 84 are current and 9 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 74 |
| Dosage form | Fct | 10 |
| Pharmacological classification | 5.2 Adrenolytics (sympatholytics) | 30 |
| Pharmacological classification | 7.1.3 Other hypotensives | 13 |
| Pharmacological classification | Not Indicated | 8 |
| Pharmacological classification | 6.1 Cardiac stimulants | 3 |
| Formulation | Single-ingredient product | 46 |
| Formulation | Combination product | 38 |
| Registration holder | Merck (Pty) Ltd | 24 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 13 |
| Registration holder | Accord Healthcare (Pty) Ltd | 6 |
| Registration holder | Pharma Dynamics (Pty) Ltd | 5 |
| Registration holder | Unichem SA (Pty) Ltd | 4 |
| Registration holder | Other items: 12 | 29 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 84 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-bisoprolol-1 -->

## Safety Considerations

SAHPRA package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

**Contraindications or cautions suggested by the knowledge graph (not label text):** the knowledge graph links bisoprolol to a range of conditions, including asthma, diabetes mellitus and diabetic ketoacidosis, kidney disease, liver disease and hepatic encephalopathy, anuria, pancreatitis, gallbladder disease, systemic lupus erythematosus, psoriasis, gout, myasthenia gravis, anxiety and dysthymic disorders, and several metabolic disorders (potassium deficiency, hypercalcaemia, hyperparathyroidism, phosphorus metabolism disease). These are graph associations and must be verified against the approved PI. Some may reflect partner drugs in combination products.

**Drug Interactions:** 100 interactions were identified (DDInter). Examples of **moderate** interactions include epinephrine, corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), anticholinergics (atropine, hyoscyamine, methscopolamine), bupropion, morphine, acetohexamide, and calcium salts (acetate, carbonate, citrate, gluconate). **Minor** interactions include acetylsalicylic acid, aluminium hydroxide and attapulgite.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone (L5), with no clinical trials or literature for malignant hypertensive renal disease. It largely overlaps with bisoprolol's existing antihypertensive indication, and beta-blockers are not first-line therapy for hypertensive emergencies. The pulmonary hypertension predictions show only indirect evidence and raise safety concerns. In addition, the SAHPRA safety information is missing, which blocks safety screening.

**To proceed, the following is needed:**
- Download and review the SAHPRA package insert (warnings, contraindications, approved indications) to complete safety screening
- Detailed mechanism of action data (e.g. from DrugBank)
- A targeted literature search for bisoprolol or beta-blockers in malignant hypertension and hypertensive nephropathy
- Clarification of whether the intended use differs meaningfully from the existing hypertension indication
- Review of the high-volume DDI list for clinically relevant interactions in the target population
- For pulmonary hypertension, specific assessment of right ventricular and haemodynamic safety before any further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Nine valid SAHPRA registrations exist, all listed as single-ingredient records (no cancelled registrations)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e) |
| 2026-12-25 | Registration facts for South Africa (counted over 84 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

