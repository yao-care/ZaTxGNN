---
layout: default
title: Tiotropium Bromide
parent: Model Prediction Only (L5)
nav_order: 519
evidence_level: L5
indication_count: 4
drugbank_id: DB01409
monitor_inn: "Tiotropium"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
last_modified_at: 2026-12-22
description: "Tiotropium Bromide: predicted new indication Respiratory malformation (evidence level L5). In South Africa: 9 SAHPRA registrations (6 valid)"
---

# Tiotropium Bromide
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

## Tiotropium Bromide: Respiratory malformation
{: .text-alpha }

## One-Sentence Summary

Tiotropium bromide is a long-acting inhaled muscarinic antagonist (bronchodilator) that is currently marketed in South Africa.
The TxGNN model predicts it may be useful for **respiratory malformation**.
The data compiled for this report include **3 clinical trials** (all in cystic fibrosis) and **5 publications**, but **none studies respiratory malformation directly**, so the evidence is model prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Respiratory malformation |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 6 of 9) |
| Number of SAHPRA Registrations | 9 (valid: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tiotropium bromide: "Tiotropium is a long-acting, antimuscarinic agent, which is often referred to as an anticholinergic. It has similar affinity to the subtypes of muscarinic receptors, M 1 to M 5. In the airways, it exhibits pharmacological effects through inhibition of M 3 -receptors at the smooth muscle leading to bronchodilation." ([DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9), label version 2025-11-10; accessed 2026-12-21.) From general pharmacology, tiotropium blocks muscarinic M3 receptors in the airways. This relaxes airway smooth muscle and may reduce mucus secretion. In theory, this could ease airflow obstruction in structural lung or airway disease.

"Respiratory malformation" is a very broad category, and no specific malformation type is tied to the evidence. The high TxGNN score (0.9995) is a model output based on network patterns. It is not clinical evidence and does not show that the drug works for this condition. The benefit would depend on whether a given malformation causes reversible airflow obstruction, which the available data cannot confirm.

---

## Clinical Trial Evidence

The registered trials below studied tiotropium via the Respimat device in **cystic fibrosis**. None studied respiratory malformation, so they give only indirect information on bronchodilator effects and safety in a different airway disease.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00737100](https://clinicaltrials.gov/study/NCT00737100) | Phase 2 | Completed | 510 | Placebo-controlled study of two doses (2.5 mcg and 5 mcg once daily) for 12 weeks in cystic fibrosis. It assessed lung function, safety and pharmacokinetics to select the optimal dose. |
| [NCT01179347](https://clinicaltrials.gov/study/NCT01179347) | Phase 3 | Completed | 464 | 12-week placebo-controlled trial confirming the efficacy and safety of tiotropium 5 mcg once daily in cystic fibrosis. |
| [NCT02172534](https://clinicaltrials.gov/study/NCT02172534) | Phase 1 | Completed | 113 | Safety, tolerability and pharmacokinetics of single and 28-day multiple doses in children and adolescents/adults with cystic fibrosis. |

---

## Literature Evidence

None of these publications directly studies tiotropium in respiratory malformation. Most concern COPD or other mechanisms.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31522031](https://pubmed.ncbi.nlm.nih.gov/31522031/) | 2019 | RCT (physiological crossover, COPD) | Respiratory Medicine | Examined whether tiotropium/olodaterol-induced lung deflation improves heart and circulation responses to exercise in hyperinflated COPD patients. |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Review | Int J Chron Obstruct Pulmon Dis | Reviews dual bronchodilation (indacaterol-glycopyrronium) and patient-related outcomes in COPD. It concerns a different drug combination. |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Cohort / observational | Respiratory Medicine | Nasal cilia beating is depressed in COPD, which may affect mucus clearance. |
| [33787023](https://pubmed.ncbi.nlm.nih.gov/33787023/) | 2021 | Case report | Rev Fac Cien Med (Cordoba) | COVID-19 in a young patient with pectus excavatum, a chest wall deformity that alters lung function. It does not involve tiotropium treatment. |
| [40850565](https://pubmed.ncbi.nlm.nih.gov/40850565/) | 2025 | Preclinical / mechanistic | Chem Biol Interact | Mechanisms of ventilatory dysfunction in mice exposed to a nerve agent, where cholinergic dysregulation drives respiratory failure. |

---

## South Africa Market Information

Tiotropium bromide is marketed in South Africa as a single-ingredient product. The data compiled for this report list 9 registrations: 6 valid and 3 cancelled. The table shows 5 of the valid registrations. The licence records contain no indication text.

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 36/10.2.1/0044 | Spiriva inh.caps 30 with handihaler | Kit | Valid |
| 36/10.2.1/0045 | Forvent handihaler complete with 30 inh | Kit | Valid |
| 50/10.2.1/0671 | Tiores | capsule | Valid |
| 51/10.2.1/0143 | Neumotropio | capsule | Valid |
| 57/10.2.1/0007 | Fibrotiem | capsule | Valid |

Showing 5 of 9 registrations (valid registrations first).

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9995), but no trial or publication studies tiotropium in respiratory malformation. The three trials are in cystic fibrosis, and the literature is mostly about COPD or other mechanisms. The evidence therefore remains at model prediction only (L5).

**To proceed, the following is needed:**
- A defined malformation phenotype (for example, one with reversible airflow obstruction) and a clinical rationale for it
- Published or registered studies that directly address tiotropium in this condition
- Mechanism of action data to support the mechanistic link
- Safety information from the SAHPRA Professional Information, including warnings and contraindications, to assess suitability for the likely patients (many may be children)

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

