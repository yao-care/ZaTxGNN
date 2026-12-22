---
layout: default
title: Fusidic Acid
parent: Model Prediction Only (L5)
nav_order: 242
drugbank_id: DB02703
evidence_level: L5
indication_count: 10
monitor_inn: "Fusidic acid"
predicted_indications: ["exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "parasitic eyelid infestation"]
last_modified_at: 2026-11-24
description: "Fusidic Acid: predicted new indication exposure keratitis (evidence level L5). In South Africa: 10 SAHPRA registrations (10 valid)"
---

# Fusidic Acid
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

## Fusidic acid: bacterial protein synthesis inhibitor (EF-G inhibitor) → exposure keratitis
{: .text-alpha }

## One-Sentence Summary

Fusidic acid is an antibacterial that acts mainly against Gram-positive bacteria such as *Staphylococcus aureus* and is marketed in South Africa mainly as topical products (creams, ointments and eye drops), with oral and intravenous forms also registered.
The TxGNN model predicts it may be effective for **exposure keratitis**, but there are currently **no registered clinical trials** and only **1 indirect publication** (a case series on ocular infections), so the evidence is very limited.

<!-- review:begin za-lic-20261124b-fusidic_acid-1 -->

> **Review correction (2026-11-24)**: Originally stated: "and is marketed in South Africa as topical products." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-fusidic_acid-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | exposure keratitis |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 10 of 10; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 10 (valid: 10, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of fusidic acid as: Elongation factor G inhibitor ([ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975), CC BY-SA 3.0; accessed 2026-11-19.) Based on general pharmacology, fusidic acid inhibits bacterial elongation factor G (EF-G), which blocks bacterial protein synthesis. It is active mainly against Gram-positive organisms such as *Staphylococcus aureus*, with limited activity against Gram-negative bacteria.

Exposure keratitis is mainly a mechanical or desiccation disorder of the cornea, caused by incomplete eyelid closure or poor tear film protection. An antibacterial would be relevant only if the damaged cornea develops a secondary bacterial infection. The mechanistic link is therefore indirect.

The only retrieved publication is a case series on ocular infections caused by *Tsukamurella* species. It does not study fusidic acid, and it does not study exposure keratitis itself. The high TxGNN score is a computational result and is not supported by clinical evidence at present.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31246677](https://pubmed.ncbi.nlm.nih.gov/31246677/) | 2019 | Case series | Cornea | Ophthalmic infections caused by *Tsukamurella* species, covering clinical spectrum, risk factors, treatment and outcome; indirect, does not evaluate fusidic acid or exposure keratitis |

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/20.1/0065 | Fucidin  Iv | infusion | Valid (status not confirmed by SAHPRA) |
| 48/20.1.6/0946 | Stafubak Cream | cream | Valid |
| 48/20.1.6/0947 | Stafubak Ointment | ointment | Valid |
| E/20.1/91 | Fucidin Suspension | suspension | Valid (status not confirmed by SAHPRA) |
| Q/20.1.6/0128 | Fucidin | ointment | Valid |

Showing 5 of 10 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-fusidic_acid-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are single-ingredient products and are currently valid. All are topical dosage forms (cream or ointment), and none is an ophthalmic preparation. Essential Medicines List (EML) inclusion status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fusidic_acid-1 -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

No drug interaction records were found in the data compiled for this report.

<!-- review:begin za-lic-20261105-fusidic_acid-2 -->

> **Review correction (2026-11-05)**: Originally stated: "No drug interaction records were found in the data compiled for this report. Because the registered products are not ophthalmic formulations, safety in the eye cannot be assumed from the existing skin products." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fusidic_acid-2 -->

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction score is very high, but no clinical trial or publication directly studies fusidic acid in exposure keratitis. The only retrieved paper is an indirect case series, and exposure keratitis is mainly non-infectious, so the mechanistic basis is weak.

**To proceed, the following is needed:**
- Direct clinical or laboratory evidence of fusidic acid in exposure keratitis, or in secondary bacterial keratitis in exposed corneas
- An ophthalmic formulation and route assessment
- SAHPRA Professional Information warnings and contraindications, and mechanism of action data
- A safety review for ocular use, including tolerability and antimicrobial resistance considerations

<!-- review:begin za-lic-20261105-fusidic_acid-3 -->

> **Review correction (2026-11-05)**: Originally stated: "An ophthalmic formulation and route assessment, since current South African registrations are topical skin products only" Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fusidic_acid-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are single-ingredient products and are currently valid. All are topical dosage forms (cream or ointment), and none i" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Because the registered products are not ophthalmic formulations, safety in the eye cannot be assumed from the existing skin products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "since current South African registrations are topical skin products only" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975) |
| 2026-11-24 | Corrected: "and is marketed in South Africa as topical products." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

