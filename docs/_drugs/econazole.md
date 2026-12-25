---
layout: default
title: Econazole
parent: Model Prediction Only (L5)
nav_order: 208
drugbank_id: DB01127
evidence_level: L5
indication_count: 2
monitor_inn: "Econazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-11-24
description: "Econazole: predicted new indication ectothrix infectious disease (evidence level L5). In South Africa: 8 SAHPRA registrations (4 valid)"
---

# Econazole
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

## Econazole: azole antifungal (ergosterol synthesis inhibitor) → ectothrix infectious disease
{: .text-alpha }

## One-Sentence Summary

Econazole is a topical imidazole antifungal that is marketed in South Africa as creams, a spray solution and vaginal suppositories.
The TxGNN model predicts it may be effective for **ectothrix infectious disease**, a dermatophyte infection of the hair shaft.
Currently there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

<!-- review:begin za-lic-20261124b-econazole-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Econazole is a topical imidazole antifungal that is marketed in South Africa as cream products." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-econazole-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | ectothrix infectious disease |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 4 of 8) |
| Number of SAHPRA Registrations | 8 (valid: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for econazole: "Ecoza topical foam is an azole antifungal. […] Econazole nitrate, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. The accumulation of 14 alpha-methyl sterols correlates with the subsequent loss of ergosterol in the fungal cell wall and may be responsible for the fungistatic activity of econazole." ([DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577), label version 2023-12-04; accessed 2026-11-19.) Econazole belongs to the imidazole antifungal class. Drugs in this class generally inhibit fungal ergosterol synthesis by blocking the enzyme CYP51 (lanosterol 14-alpha-demethylase), which damages the fungal cell membrane.

Ectothrix infections are caused by dermatophytes such as *Microsporum* and *Trichophyton* species, which form spores on the outside of the hair shaft. These organisms fall within the general antifungal spectrum of imidazoles, which is the likely reason the model gave a high score.

There is an important practical limit. Topical agents penetrate the hair shaft and follicle poorly, so infections of the hair usually need systemic therapy. A product range limited to topical and vaginal forms may therefore be a poor fit for this indication. The data compiled for this report contain no studies that test econazole in this disease, and the route compatibility assessment is still pending.

<!-- review:begin za-lic-20261124b-econazole-2 -->

> **Review correction (2026-11-24)**: Originally stated: "A cream-only product may therefore be a poor fit for this indication." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-econazole-2 -->

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| J/18.6/176 | Gyno pevaryl | vaginal cream | Valid |
| 36/18.6/0130 | Vari-econazole nitrate mm vc | Vcr | Valid |
| H/13.9.2/165 | Pevaryl spr sln 30g | Spr | Valid |
| Q/13.4.1/0220 | Pevisone | cream | Valid |
| R/18.6/179 | Gyno pevaryl depot | vaginal cream | Cancelled |

Showing 5 of 8 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-econazole-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are currently valid. Essential Medicines List (EML) status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-econazole-1 -->

---

<!-- review:begin za-lf-20261225-econazole-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Econazole the data hold 8 registrations, of which 4 are current and 4 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | vaginal cream | 1 |
| Dosage form | Vcr | 1 |
| Dosage form | Spr | 1 |
| Dosage form | cream | 1 |
| Pharmacological classification | 18.6 Vaginal preparations | 2 |
| Pharmacological classification | 13.9 Radiation protectants | 1 |
| Pharmacological classification | 13.4.1 Corticosteroids with or without anti-infective agents | 1 |
| Formulation | Combination product | 3 |
| Formulation | Single-ingredient product | 1 |
| Registration holder | Adcock Ingram Limited | 2 |
| Registration holder | LeBasi Pharmaceuticals (Pty) Ltd | 1 |
| Registration holder | Janssen Pharmaceutica (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 4 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-econazole-1 -->

## Safety Considerations

- **Drug Interactions**: An interaction search returned 41 records. Severity levels are all classed as "Unknown". Examples among the listed interacting drugs include clotrimazole, fluconazole, metformin, omeprazole, clopidogrel, heparin, dexamethasone and diazepam.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no trials or publications for ectothrix infection. Topical econazole products are also unlikely to reach the infected hair shaft.

**To proceed, the following is needed:**
- Any clinical or laboratory evidence of econazole activity against ectothrix dermatophytes
- A route and formulation assessment showing that a topical product can treat intrafollicular or hair-shaft infection
- The SAHPRA Professional Information, to review warnings and contraindications
- Mechanism of action data for econazole
- Severity assessment of the recorded drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577) |
| 2026-11-24 | Corrected: "Econazole is a topical imidazole antifungal that is marketed in South Africa as cream products." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "A cream-only product may therefore be a poor fit for this indication." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 4 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

