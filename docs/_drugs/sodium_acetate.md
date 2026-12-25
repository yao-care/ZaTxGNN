---
layout: default
title: Sodium Acetate
parent: Model Prediction Only (L5)
nav_order: 421
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sodium Acetate: predicted new indication Congenital prothrombin deficiency (evidence level L5). Approved use: Not stated in the registration data (registered products are dialysis…"
monitor_inn: "Sodium acetate"
predicted_indications: ["congenital prothrombin deficiency", "epiglottitis", "urinary tract infection (disease)", "sclerosing cholangitis", "Ureaplasma urethritis", "gonococcal urethritis", "dyspepsia", "uterine inflammatory disease", "gastroparesis (disease)", "xanthogranulomatous pyelonephritis"]
---

# Sodium Acetate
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

## Sodium Acetate: From Electrolyte/Fluid Replacement Component to Congenital Prothrombin Deficiency
{: .text-alpha }

## One-Sentence Summary

Sodium acetate is an electrolyte and alkalinising agent. In South Africa it is registered as a component of dialysis, peritoneal dialysis and intravenous fluid products, although the data compiled for this report contain no approved indication text.
The TxGNN model predicts it may be effective for **congenital prothrombin deficiency**, but **no clinical trials and no supporting publications** exist for this prediction, and no plausible mechanistic link was identified.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the registration data (registered products are dialysis solutions, Ringer-lactate and glucose infusions, and an injection) |
| Predicted New Indication | Congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 10 of 11) |
| Number of SAHPRA Registrations | 11 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, sodium acetate is an electrolyte and alkalinising agent: acetate is metabolised to bicarbonate. It is used as a buffer and sodium source in dialysis and infusion fluids.

Congenital prothrombin deficiency is a rare inherited bleeding disorder caused by deficiency or dysfunction of coagulation factor II. Sodium acetate has no known role in the synthesis or function of factor II. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so the prediction is **not considered mechanistically reasonable** on current information.

Other top-ranked predictions are also unsupported. They include epiglottitis, urinary tract infection, sclerosing cholangitis, gonococcal urethritis, Ureaplasma urethritis, dyspepsia, uterine inflammatory disease, gastroparesis and xanthogranulomatous pyelonephritis. Sodium acetate has no antimicrobial activity. The literature linked to dyspepsia and gastroparesis reflects its use as a ¹³C-labelled tracer in gastric emptying breath tests, not therapeutic benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for congenital prothrombin deficiency.

## South Africa Market Information

The registration data contain no approved indication text, and Essential Medicines List status is not stated in the data compiled for this report. The five main registrations are listed below.

<!-- review:begin za-lic-20261105-sodium_acetate-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 12 registrations are valid single-ingredient products. The registration data contain no approved indication text, and Essential Medicines List status is not stated in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-sodium_acetate-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 38/34/0172 | Extraneal 2L single bag | infusion | Valid |
| 29/34/0325 | Sabax Dianeal Normal Calcium With 1.5% Glucose | Dia | Valid |
| 29/34/0326 | Dianeal norm ca/gluc 2.5% 2000ml afb9346 | infusion | Valid |
| 36/34/0277 | Capd/dpca 2 stay safe 2l 1.5% glucose | infusion | Valid |
| D/24/208 | Sabax ringer-lactate 500ml | solution | Valid |

Showing 5 of 11 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-sodium_acetate-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Sodium Acetate the data hold 11 registrations, of which 10 are current and 1 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | infusion | 7 |
| Dosage form | solution | 2 |
| Dosage form | Dia | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 10 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-sodium_acetate-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (disease-drug relationships in the TxGNN knowledge graph, not label text): kidney disease (including chronic kidney disease, chronic renal failure and end-stage renal failure), anuria, nephrolithiasis, nephrocalcinosis, hypercalcaemia (including humoral hypercalcaemia of malignancy), sarcoidosis, heart and cardiovascular disease, atrioventricular block, ventricular fibrillation, digitalis poisoning, hyperkalaemic periodic paralysis, hypoaldosteronism, myotonia congenita, phenylketonuria and acute urate nephropathy.
- **Drug Interactions** (30 recorded; the main ones are listed):
  - Moderate: doxycycline, tetracycline, minocycline, acetylsalicylic acid, choline salicylate, ephedrine, pseudoephedrine, amphetamine, dextroamphetamine, benzphetamine, methenamine.
  - Minor: sulfonylureas (chlorpropamide, tolazamide, glipizide, glyburide, acetohexamide, tolbutamide), memantine, methotrexate.

Please refer to the SAHPRA-approved Professional Information (PI) for label warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials or supporting publications, and no plausible mechanistic link between sodium acetate and prothrombin (factor II) deficiency. Evidence is at the lowest level (L5).

**To proceed, the following is needed:**
- Mechanism of action data and a credible biological rationale linking acetate to coagulation factor II
- SAHPRA Professional Information (warnings, contraindications and approved indications) for the registered products
- Preclinical or clinical evidence in congenital prothrombin deficiency
- Confirmation that the registered routes and dosage forms are compatible with any proposed use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 12 registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 10 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

