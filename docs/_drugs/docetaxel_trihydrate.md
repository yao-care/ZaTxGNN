---
layout: default
title: Docetaxel Trihydrate
parent: Model Prediction Only (L5)
nav_order: 192
evidence_level: L5
indication_count: 7
drugbank_id: DB01248
monitor_inn: "Docetaxel"
predicted_indications: ["Ewing sarcoma", "primary pulmonary lymphoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "pulmonary blastoma", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma"]
last_modified_at: 2026-12-22
description: "Docetaxel Trihydrate: predicted new indication Ewing sarcoma (evidence level L5). In South Africa: 61 SAHPRA registrations (44 valid)"
---

# Docetaxel Trihydrate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Docetaxel Trihydrate: Ewing sarcoma
{: .text-alpha }

## One-Sentence Summary

Docetaxel Trihydrate is a well-established taxane-class antineoplastic agent used globally for solid tumours including breast, lung, prostate, and gastric cancers. A **Hold** decision is warranted until critical data gaps are resolved.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ewing sarcoma |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | — (No prediction generated) |
| South Africa Market Status | Marketed (valid licences: 44 of 61; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 61 (valid: 44, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/26/0479 | Taxotere  20 Mg | injection | Valid (status not confirmed by SAHPRA) |
| 29/26/0480 | Taxotere 80 Mg | injection | Valid (status not confirmed by SAHPRA) |
| 42/26/0006 | Eriox 20 | infusion | Valid |
| 42/26/0008 | Eriox 80 | infusion | Valid |
| 43/26/0793 | Docefrez 20 | infusion | Valid |

Showing 5 of 61 registrations (valid registrations first).

<!-- licenses:end -->

## Cytotoxicity

Docetaxel Trihydrate is confirmed as a taxane-class cytotoxic agent; the drug name itself identifies it as belonging to a recognised cytotoxic chemotherapy category.

| Item | Content |
|------|---------|
| Cytotoxicity Classification | Conventional cytotoxic — Taxane class |
| Myelosuppression Risk | **High** — Neutropenia is the dose-limiting toxicity; febrile neutropenia is a clinically significant risk |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | FBC with differential count (before each cycle), liver function tests (ALT, AST, total bilirubin, alkaline phosphatase), renal function, cumulative fluid retention |
| Handling Protection | Must be handled as a hazardous cytotoxic drug; closed-system drug transfer devices (CSTD) are recommended; PPE required per national cytotoxic handling regulations |

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

Until local registration is confirmed, prescribers should refer to an internationally recognised source (e.g., EMA-approved SmPC or FDA-approved PI for Docetaxel).

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack for Docetaxel Trihydrate is missing three critical inputs — a TxGNN repurposing prediction, SAHPRA registration records, and mechanism of action data — making it impossible to conduct any meaningful repurposing or safety assessment at this stage.

**To proceed, the following is needed:**

- **Re-run TxGNN pipeline** with the correct DrugBank ID for Docetaxel (likely DB01248); confirm whether the pipeline should query "Docetaxel" rather than the salt form "Docetaxel Trihydrate"
- **Investigate SAHPRA registration gap** — Docetaxel products (e.g., Taxotere®, Docefrez®) may be registered under the non-salt INN "Docetaxel"; repeat the SAHPRA query with the shorter INN to capture existing licenses
- **Retrieve MOA data** from DrugBank (DB01248) to enable mechanism-based repurposing rationale
- **Retrieve PI warnings and contraindications** from SAHPRA or an approved international regulatory source
- **Check Essential Medicines List (EML) inclusion** — Docetaxel may already appear on the South African EML under an oncology indication, which would affect the repurposing pathway

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "and the automated pipeline retrieved **zero SAHPRA registrations**" | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "as the drug is not currently registered in South Africa under this name. Until local registration is confirmed, prescribers should refer to " | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

