---
layout: default
title: Sulfadoxine
parent: Model Prediction Only (L5)
nav_order: 429
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-21
monitor_inn: "Sulfadoxine"
predicted_indications: ["gout"]
description: "Sulfadoxine: predicted new indication Gout (evidence level L5). In South Africa: 1 SAHPRA registration (1 valid)"
---

# Sulfadoxine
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

## Sulfadoxine: Gout
{: .text-alpha }

## One-Sentence Summary

Sulfadoxine is a long-acting sulfonamide that inhibits the folate pathway of microbes and is used mainly with pyrimethamine against malaria; the SAHPRA registration data for South Africa (Fansidar tablets) are in the table under South Africa Market Information.
The TxGNN model predicts it may be effective for **gout**, but **no clinical trials and no relevant publications** support this prediction.

<!-- review:begin za-lic-20261201s-sulfadoxine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sulfadoxine is a long-acting sulfonamide that inhibits the folate pathway of microbes and is registered in South Africa as Fansidar tablets, where it is used mainly with pyrimethamine against malaria." Removed fixed licence counts or status (review 2026-12-01): they change with the weekly SAHPRA registration data. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData).

<!-- review:end za-lic-20261201s-sulfadoxine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Gout |
| TxGNN Prediction Score | 0.9910 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 1 of 1) |
| Number of SAHPRA Registrations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sulfadoxine as: Dihydropteroate synthetase inhibitor ([ChEMBL CHEMBL1539 (sulfadoxine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1539), CC BY-SA 3.0; accessed 2026-11-19.) From general pharmacology, sulfadoxine is a long-acting sulfonamide that inhibits dihydropteroate synthase in the microbial folate pathway.

For gout, no plausible mechanism has been identified. Sulfadoxine has no known uricosuric or xanthine oxidase inhibitory activity.

Other predictions for this drug show the same weakness:
- They are not independent evidence.
- Sulfonamides are renally cleared and carry renal and hypoglycaemia concerns.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for gout.

---

## Literature Evidence

Currently no related literature available for gout.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| K/20.3.6/68 | Fansidar | tablet | Valid |

<!-- licenses:end -->

The Essential Medicines List (EML) status of this product could not be determined from the data compiled for this report.

---

## Safety Considerations

**Contraindication signals from the knowledge graph** (drug-disease links in PrimeKG, not taken from label text, so they must be verified against the Professional Information):
- Blood disorders: thrombocytopenia, neutropenia, agranulocytosis, anaemia, macrocytic anaemia, folic acid deficiency anaemia, G6PD deficiency
- Kidney and liver disease, and gallbladder disease
- Porphyria (including inherited porphyria and porphyrin metabolism disease)
- Epilepsy
- Metabolic conditions: glycogen storage disease, cystinuria, galactosemia
- Pyoureter

**Drug interactions** (DDInter, 50 interactions recorded, all 20 listed in the data compiled for this report rated Moderate):
- Sulfonylureas and other insulin secretagogues: chlorpropamide, glimepiride, glipizide, glyburide, tolazamide, repaglinide, nateglinide
- Insulins: aspart, degludec, detemir, glargine, glulisine, lispro, human (isophane, regular, zinc, zinc extended, inhaled rapid-acting)
- Others: naltrexone, picosulfuric acid

The main practical concern is additive blood-glucose lowering with antidiabetic agents.

**Reported serious adverse effect (from the literature compiled for this report):** a case report describes Lyell syndrome (toxic epidermal necrolysis) with severe ocular sequelae after sulfadoxine-pyrimethamine.

SAHPRA package insert warnings and contraindications were not available. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The gout prediction rests only on a TxGNN model (deep learning) score, with no trials, no supporting literature and no plausible mechanism. The drug also carries notable safety concerns (severe cutaneous reactions, blood disorders, renal effects), and established urate-lowering agents are available.

**To proceed, the following is needed:**
- Retrieve the SAHPRA package insert to confirm the registered indication, warnings and contraindications
- Obtain mechanism of action data (for example from DrugBank) and test whether any urate-related mechanism exists
- Consider reprioritising to candidates with actual supporting evidence, since the other nine predictions are equally unsupported

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1539 (sulfadoxine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1539) |
| 2026-12-01 | “…is registered in South Africa as Fansidar tablets…” → used with pyrimethamine against malaria; SAHPRA data in the table | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

