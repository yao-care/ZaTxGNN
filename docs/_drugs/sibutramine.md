---
layout: default
title: Sibutramine
parent: Model Prediction Only (L5)
nav_order: 418
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Sibutramine: predicted new indication Hypervitaminosis (evidence level L5). Approved use: Obesity disorder"
monitor_inn: "SIBUTRAMINE"
predicted_indications: ["hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "obsolete hypertelorism (disease)", "frontorhiny"]
---

# Sibutramine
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

## Sibutramine: From Obesity to Hypervitaminosis
{: .text-alpha }

## One-Sentence Summary

Sibutramine was originally used to treat obesity, including monogenic obesity.
The TxGNN model predicts it may be effective for **hypervitaminosis**, but **no clinical trials and no publications** currently support this prediction. It is a model-only (in silico) result.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Obesity disorder; monogenic obesity (the SAHPRA registration entry contains no approved indication text) |
| Predicted New Indication | Hypervitaminosis |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 4 of 8; 4 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 8 (valid: 4, of which 4 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sibutramine as: Monoamine transporter inhibitor ([ChEMBL CHEMBL3989830 (sibutramine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989830), CC BY-SA 3.0; accessed 2026-12-01.) Sibutramine is generally described as a serotonin-norepinephrine reuptake inhibitor (SNRI) used for weight management, and its efficacy in obesity is the basis of its original indication.

For hypervitaminosis, however, no credible mechanistic link was identified. Hypervitaminosis is a state of nutrient excess, and it has no known dependence on monoamine reuptake. The very high TxGNN score (0.9998) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not backed by any trial or publication.

**Other predictions from the same model (all L5, all Hold):**

| Predicted Indication | TxGNN Score | Assessment |
|------|------|------|
| Proximal 16p11.2 microdeletion syndrome | 0.9998 | The most biologically plausible. This syndrome is associated with syndromic obesity and hyperphagia, which overlaps with sibutramine's original obesity indication (appetite and satiety modulation). No efficacy evidence was provided, and the population may have neurodevelopmental and cardiac comorbidities. |
| Obsolete hypertelorism (disease) | 0.9997 | A craniofacial structural anomaly, and the term is obsolete. A reuptake inhibitor cannot plausibly correct a developmental malformation. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. |
| Frontorhiny | 0.9995 | A frontonasal dysplasia-type congenital malformation with no recognised pharmacological link. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. |

---

## Clinical Trial Evidence

Currently no related clinical trials registered for hypervitaminosis.

---

## Literature Evidence

Currently no related literature available for hypervitaminosis.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 41/11.3/0180 | Leantil Capsules 10 Mg | capsule | Valid (status not confirmed by SAHPRA) |
| 41/11.3/0312 | Ciplatrim 10 | capsule | Valid (status not confirmed by SAHPRA) |
| 41/11.3/0153 | Leantil Capsules 15 Mg | capsule | Valid (status not confirmed by SAHPRA) |
| 41/11.3/0313 | Ciplatrim 15 | capsule | Valid (status not confirmed by SAHPRA) |
| 33/11.3/0025 | Reductil 10 | capsule | Withdrawn from the South African market (2010); not on SAHPRA register |

Showing 5 of 8 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report do not show Essential Medicines List (EML) inclusion status.

<!-- review:begin za-lic-20261105-sibutramine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The registration is a valid single-ingredient product. The data compiled for this report do not show Essential Medicines List (EML) inclusion status." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-sibutramine-1 -->

---

<!-- review:begin za-lf-20261225-sibutramine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Sibutramine the data hold 8 registrations, of which 4 are current and 4 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 4 |
| Formulation | Single-ingredient product | 2 |
| Formulation | Combination product | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 4 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-sibutramine-1 -->

## Safety Considerations

**Key points from the data compiled for this report:**

- **Cardiovascular risk (important context):** Sibutramine was withdrawn from many markets because of increased cardiovascular risk (SCOUT trial). This is relevant to any new use, especially in populations with cardiac comorbidities.
- **Contraindications (listed from associations between the drug and diseases, not label text):** Hypertension and hypertensive disorders; coronary artery disease, myocardial infarction, heart disease, cardiovascular disease, heart conduction disease and sudden cardiac arrest; stroke, cerebrovascular disorder and cerebral infarction; liver failure; kidney disease, chronic kidney disease and chronic renal failure; epilepsy; diabetes mellitus and diabetic ketoacidosis; blood coagulation disease; hemoglobinopathy; angle-closure glaucoma; anorexia nervosa and bulimia nervosa; neuroleptic malignant syndrome and serotonin syndrome; pyoureter.
- **Drug interactions:** The query returned 100 interactions, and 20 are shown in the data compiled for this report. The following are **Major**:
  - Fentanyl
  - Dextromethorphan
  - Tramadol

  These are consistent with the risk of serotonergic toxicity. Moderate interactions include sympathomimetics (phenylephrine, pseudoephedrine, epinephrine, salbutamol, formoterol), NSAIDs (ibuprofen, ketorolac), codeine, dihydrocodeine, acetazolamide, acarbose, abciximab, acalabrutinib, albiglutide, isometheptene, trastuzumab emtansine and abametapir (topical).

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available. Please refer to the PI for authoritative safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for hypervitaminosis rests only on a score from the TxGNN model (deep learning), with no trials, no literature and no plausible mechanism. Sibutramine also carries a serious cardiovascular safety history and many contraindications, so the risk is not justified by the current evidence.

**To proceed, the following is needed:**
- The SAHPRA package insert (warnings and contraindications), which is a blocking gap for safety screening
- Mechanism of action data (for example from DrugBank) to test any mechanistic link
- Any preclinical or clinical evidence for the predicted indication
- If a new indication is pursued, 16p11.2 microdeletion syndrome is the most biologically plausible candidate. It would need a dedicated cardiovascular and neurodevelopmental risk assessment before any further consideration.
- Confirmation of the registered indication and current regulatory status of Ciplatrim 15 in South Africa

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "The registration is a valid single-ingredient product" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3989830 (sibutramine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989830) |
| 2026-12-25 | Registration facts for South Africa (counted over 4 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

