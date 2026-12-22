---
layout: default
title: Atorvastatin Calcium
parent: Model Prediction Only (L5)
nav_order: 49
evidence_level: L5
indication_count: 4
drugbank_id: DB01076
monitor_inn: "Atorvastatin"
predicted_indications: ["HIV infectious disease", "brain stem infarction", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-22
description: "Atorvastatin Calcium: predicted new indication HIV infectious disease (evidence level L5). In South Africa: 122 SAHPRA registrations (97 valid)"
---

# Atorvastatin Calcium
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

## Atorvastatin Calcium: HIV infectious disease
{: .text-alpha }

## One-Sentence Summary

Atorvastatin calcium is a well-established HMG-CoA reductase inhibitor (statin) widely used globally for the management of hypercholesterolaemia and cardiovascular disease risk reduction.
The current Evidence Pack returned **no TxGNN-predicted repurposing indications**, and two blocking data gaps — absent SAHPRA registration records and missing mechanism of action detail — prevent a complete evaluation from proceeding.
This report documents the data gaps, summarises available context, and defines the remediation steps required before a formal repurposing assessment can be issued.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | Below L5 — no predictions generated; evaluation cannot be completed |
| South Africa Market Status | Marketed (valid licences: 97 of 122; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 122 (valid: 97, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** — resolve data gaps before evaluation |

> **Note on market status:** Atorvastatin calcium (e.g., Lipitor® and numerous generics) is registered by SAHPRA and widely dispensed in South African public and private healthcare.

<!-- review:begin za-lic-20261105-atorvastatin_calcium-1 -->

> **Review correction (2026-11-05)**: Originally stated: "> **Note on market status:** Atorvastatin calcium (e.g., Lipitor® and numerous generics) is registered by SAHPRA and widely dispensed in South African public and private healthcare. A result of zero registrations strongly indicates a data retrieval or matching failure rather than true absence from the South African market." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-atorvastatin_calcium-1 -->

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 31/7.5/0357 | Lipitor | tablet | Valid |
| 31/7.5/0358 | Lipitor | tablet | Valid |
| 31/7.5/0359 | Lipitor | tablet | Valid |
| 37/7.5/0210 | Lipitor | tablet | Valid |
| 42/7.5/0552 | Atolip | tablet | Valid |

Showing 5 of 122 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

All safety fields in the current Evidence Pack are unpopulated due to data gap **DG001** (SAHPRA Professional Information not yet retrieved).

Please refer to the **SAHPRA-approved Professional Information (PI)** for full safety information, including warnings, contraindications, and drug interactions. Report adverse drug reactions to **SAHPRA** via the MedSafety reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Without at minimum a valid `predicted_indications` entry, no evidence-based repurposing evaluation can be completed.

**To proceed, the following is needed:**

- **[DG001 — Blocking]** Retrieve the SAHPRA-approved Professional Information (PI) for atorvastatin calcium. Download PI PDFs from the SAHPRA website or the relevant manufacturer's package insert and parse warnings, contraindications, and approved indications. This must be resolved before safety screening (Stage 1) can proceed.

- **[DG002 — High]** Populate the DrugBank ID and mechanism of action fields. The DrugBank query log reports a successful result (`result_count: 1`) but `drugbank_id` was not captured — inspect the response payload for field-mapping issues. The expected DrugBank ID is **DB01076**. Once resolved, re-run the MOA extraction to enable mechanistic plausibility analysis.

- **[Pipeline — High]** Investigate why `predicted_indications` is an empty array. Confirm that atorvastatin calcium is present in the TxGNN knowledge graph (`data/node.csv`), that the DrugBank ID is correctly passed to `run_kg_prediction.py`, and that the prediction threshold has not been set too conservatively. Re-run the KG and DL prediction steps after the DrugBank ID is confirmed.

- **[Regulatory — Medium]** Re-run the SAHPRA registration query using the confirmed INN "atorvastatin calcium" and common synonyms ("atorvastatin"). Cross-check against the South African Essential Medicines List (EML) — atorvastatin is included on the adult hospital level EML, which is relevant for access and formulary discussions.

- **[Evidence — Post-remediation]** Once predictions are available, trigger the ClinicalTrials.gov and PubMed collectors for each predicted indication, and include SANCTR and PACTR searches for any Africa-relevant trial evidence.

---

*This report is generated for research purposes only and does not constitute medical advice. All drug repurposing candidates require clinical validation before any change in prescribing practice. YMYL disclaimer: this content is intended for qualified healthcare professionals and researchers.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "A result of zero registrations strongly indicates a data retrieval or matching failure rather than true absence from the South African marke" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "SAHPRA registration data was not retrieved, and both the MOA and PI safety data are missing" | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

