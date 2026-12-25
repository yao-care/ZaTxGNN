---
layout: default
title: Cefuroxime
parent: Model Prediction Only (L5)
nav_order: 106
drugbank_id: DB01112
evidence_level: L5
indication_count: 8
monitor_inn: "Cefuroxime"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "Peptostreptococcus infectious disease", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-11-24
description: "Cefuroxime: predicted new indication polyclonal hyperviscosity syndrome (evidence level L5). In South Africa: 88 SAHPRA registrations (63 valid)"
---

# Cefuroxime
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Cefuroxime: second-generation cephalosporin (bacterial cell wall synthesis inhibitor) → polyclonal hyperviscosity syndrome
{: .text-alpha }

## One-Sentence Summary

Cefuroxime is a second-generation cephalosporin antibiotic marketed in South Africa as tablets, an oral suspension and injectable products.
The TxGNN model predicts it may be relevant to **polyclonal hyperviscosity syndrome**, with a prediction score of **0.9976**.
There are currently **no clinical trials and no publications** that study this disease, so the prediction rests on the model alone.

<!-- review:begin za-lic-20261124b-cefuroxime-1 -->

> **Review correction (2026-11-24)**: Originally stated: "marketed in South Africa as injectable products." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-cefuroxime-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 63 of 88; 4 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 88 (valid: 63, of which 4 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cefuroxime: "Cefuroxime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Cefuroxime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c), label version 2025-03-27; accessed 2026-11-19.) Cefuroxime is a beta-lactam antibiotic that inhibits bacterial cell wall synthesis, and it is used against common bacterial pathogens.

Polyclonal hyperviscosity syndrome is a haematological, protein-driven condition in which blood viscosity is raised. No mechanistic link can be identified between a cell wall-targeting antibiotic and this condition. The high score looks like a model artefact without clinical support, and it should not be read as evidence of benefit.

The model also produced an identical score (0.9976) for another unrelated condition, which supports the view that this score reflects model behaviour rather than biological plausibility.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 30/20.1.1/0483 | Litha cefuroxime sterile powder | injection | Valid |
| 30/20.1.1/0484 | Aspen cefuroxime sterile powder | injection | Valid |
| 30/20.1.1/0485 | Litha cefuroxime pow for inj | injection | Valid |
| 34/20.1.1/0349 | Ceroxim | tablet | Valid |
| 34/20.1.1/0350 | Ceroxim | tablet | Valid |

Showing 5 of 88 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-cefuroxime-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All four registrations are single-ingredient products and are currently valid. Essential Medicines List status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-cefuroxime-1 -->

<!-- review:begin za-lf-20261225-cefuroxime-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Cefuroxime the data hold 88 registrations, of which 63 are current and 25 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 32 |
| Dosage form | vial | 16 |
| Dosage form | injection | 10 |
| Dosage form | suspension | 3 |
| Dosage form | Fct | 1 |
| Dosage form | syringe | 1 |
| Pharmacological classification | 20.1.1 Broad and medium spectrum antibiotics | 52 |
| Pharmacological classification | C 2401, DOGS VACCINES | 1 |
| Formulation | Single-ingredient product | 55 |
| Formulation | Combination product | 8 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 6 |
| Registration holder | ASCEND LABORATORIES (PTY) LTD | 6 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 6 |
| Registration holder | Gulf Drug Company (Pty) Ltd | 5 |
| Registration holder | Innovata Pharmaceuticals | 5 |
| Registration holder | Other items: 16 | 31 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 63 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-cefuroxime-1 -->

## Safety Considerations

- **Drug Interactions**: Interaction screening returned 100 records. The ones listed here are all rated Moderate:
  - Acid-suppressing agents: famotidine, ranitidine, cimetidine, nizatidine, omeprazole, esomeprazole, lansoprazole, dexlansoprazole, pantoprazole, rabeprazole
  - Antacids: aluminium hydroxide, calcium carbonate, magaldrate, magnesium carbonate, magnesium hydroxide, magnesium oxide
  - Aminoglycosides: kanamycin, neomycin
  - Others: balsalazide

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) are not available in the data compiled for this report. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications and no identifiable mechanistic link, so it is a model prediction only (L5). Cefuroxime is well established in its antibacterial role, but that does not support use in polyclonal hyperviscosity syndrome.

**To proceed, the following is needed:**
- Any clinical or mechanistic evidence that directly links cefuroxime to polyclonal hyperviscosity syndrome
- Review of the SAHPRA Professional Information for warnings, contraindications and approved indications
- Mechanism of action data for the drug

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All four registrations are single-ingredient products and are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c) |
| 2026-11-24 | Corrected: "marketed in South Africa as injectable products." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 63 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

