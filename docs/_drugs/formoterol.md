---
layout: default
title: Formoterol
parent: Model Prediction Only (L5)
nav_order: 239
drugbank_id: DB00983
evidence_level: L5
indication_count: 2
monitor_inn: "FORMOTEROL"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome"]
last_modified_at: 2026-11-24
description: "Formoterol: predicted new indication respiratory malformation (evidence level L5). In South Africa: 31 SAHPRA registrations (27 valid)"
---

# Formoterol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Formoterol: Long-acting beta2-agonist bronchodilator → respiratory malformation (respiratory malformation)
{: .text-alpha }

## One-Sentence Summary

Formoterol is a long-acting beta2-adrenergic agonist that relaxes airway smooth muscle. The TxGNN model predicts it may be effective for **respiratory malformation**, but **no clinical trials** and only literature on asthma and COPD (not malformations) are available, so the prediction rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | respiratory malformation |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 27 of 31; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 31 (valid: 27, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for formoterol: "Formoterol fumarate is a long-acting, beta 2 -adrenergic receptor agonist (beta 2 -agonist). Inhaled formoterol fumarate acts locally in the lung as a bronchodilator. In vitro studies have shown that formoterol has more than 200-fold greater agonist activity at beta 2 -receptors than at beta 1 -receptors." ([DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79), label version 2025-12-10; accessed 2026-11-19.) Formoterol is generally known as a long-acting beta2-agonist that relaxes airway smooth muscle and produces bronchodilation.

This mechanism does not provide a credible link to respiratory malformation. Bronchodilation can ease airflow obstruction, but it cannot correct structural congenital malformations of the respiratory tract. The very high score most likely reflects the model's proximity between formoterol and obstructive airway diseases, not a true therapeutic relationship. The retrieved literature concerns asthma and COPD, not malformations.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for respiratory malformation.

---

## Literature Evidence

None of the retrieved publications directly studies respiratory malformation. The table lists the most relevant items retrieved; they address related airway diseases only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40840693](https://pubmed.ncbi.nlm.nih.gov/40840693/) | 2026 | Meta-analysis (RCTs) | J Am Pharm Assoc | Budesonide/glycopyrrolate/formoterol compared with glycopyrrolate/formoterol in COPD; safety and efficacy |
| [35115339](https://pubmed.ncbi.nlm.nih.gov/35115339/) | 2022 | RCT | Eur Respir J | Repeated-dose budesonide/formoterol vs salbutamol in adult asthma: bronchodilator, cardiovascular and adverse effects |
| [22541245](https://pubmed.ncbi.nlm.nih.gov/22541245/) | 2012 | RCT | J Allergy Clin Immunol | Long-term safety of budesonide/formoterol in African American asthma patients |
| [14738234](https://pubmed.ncbi.nlm.nih.gov/14738234/) | 2004 | RCT | Eur Respir J | Formoterol protection against platelet-activating factor-induced effects in asthma |
| [20528601](https://pubmed.ncbi.nlm.nih.gov/20528601/) | 2010 | Review | J Asthma | Budesonide/formoterol pMDI in persistent asthma |
| [35034195](https://pubmed.ncbi.nlm.nih.gov/35034195/) | 2022 | Cohort | Eur J Appl Physiol | Respiratory mechanics and neural drive in COPD during sleep |

---

## South Africa Market Information

Formoterol is marketed in South Africa. No approved indication text is recorded in the local data.

<!-- review:begin za-lic-20261124-formoterol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Formoterol is marketed in South Africa. Two single-ingredient registrations are listed, both valid." Removed: it described the number of single-ingredient registrations in a way that did not match the SAHPRA registration data as of 2026-11-23 (checked against the active-ingredient field of each registration). The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124-formoterol-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/10.2.1/0624 | Foradil dry powder inhalation | capsule | Valid (status not confirmed by SAHPRA) |
| 32/10.2.1/0168 | Oxis Turbuhaler 9 60 Dose | inhaler | Valid (status not confirmed by SAHPRA) |
| 37/10.2.1/0084 | Foratec Dp-Caps | capsule | Valid |
| A40/10.2.1/0413 | Foratec hfa 120dose | inhaler | Valid |
| 42/21.5.1/0895 | Innuvair 100mcg/6mcg 120 dose | inhaler | Valid |

Showing 5 of 31 registrations (valid registrations first).

<!-- licenses:end -->

---

## Safety Considerations

- **Drug Interactions**: Interaction data were retrieved for 100 interacting drugs; examples at moderate level include acarbose, famotidine, clarithromycin, cisapride, dolasetron, ephedrine, and several antidiabetic agents (e.g. alogliptin, canagliflozin, dapagliflozin, empagliflozin, dulaglutide). Corticosteroids such as budesonide, beclomethasone, betamethasone and dexamethasone are listed as minor.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction has no supporting trials or directly relevant publications and no credible mechanistic link, so it stays at model-prediction level (L5).

**To proceed, the following is needed:**
- Any direct clinical or preclinical evidence in respiratory malformation
- A plausible mechanistic rationale beyond airway smooth muscle relaxation
- Mechanism of action data and the SAHPRA Professional Information warnings and contraindications
- Review of the product records

<!-- review:begin za-lic-20261124b-formoterol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Review of the product records, since one listed registration (Seroquel, a tablet) should be verified as a formoterol product" Corrected: the product named here is no longer among the registrations matched to this medicine in the SAHPRA registration data as of 2026-11-23, so that reason was removed; the suggested step is unchanged. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-formoterol-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79) |
| 2026-11-24 | Removed: "Two single-ingredient registrations are listed, both valid." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "Review of the product records, since one listed registration (Seroquel, a tablet) should be verified as a formoterol product" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

