---
layout: default
title: Azithromycin Dihydrate
parent: Model Prediction Only (L5)
nav_order: 55
evidence_level: L5
indication_count: 10
drugbank_id: DB00207
monitor_inn: "Azithromycin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
last_modified_at: 2026-12-22
description: "Azithromycin Dihydrate: predicted new indication Hyperamylasemia (evidence level L5). In South Africa: 42 SAHPRA registrations (35 valid)"
---

# Azithromycin Dihydrate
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

## Azithromycin Dihydrate: Hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Azithromycin dihydrate is a broad-spectrum macrolide antibiotic (azalide subclass) widely used in treating bacterial infections, including community-acquired pneumonia, sexually transmitted infections, and skin infections.
**This Evidence Pack is critically incomplete**: no TxGNN drug repurposing predictions were generated, and both regulatory and safety data are absent, preventing a meaningful evaluation.
A **Hold** decision is recommended until all identified data gaps are resolved.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hyperamylasemia |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | Not assessable |
| South Africa Market Status | Marketed (valid licences: 35 of 42; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 42 (valid: 35, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

Azithromycin is a well-established antibiotic that appears on the South African Standard Treatment Guidelines and Essential Medicines List (EML). Direct SAHPRA database verification is required before this field can be relied upon.

<!-- review:begin za-lic-20261105-azithromycin_dihydrate-1 -->

> **Review correction (2026-11-05)**: Originally stated: "This is almost certainly a **data collection failure**, not the true regulatory situation. Azithromycin is a well-established antibiotic that appears on the South African Standard Treatment Guidelines and Essential Medicines List (EML)." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-azithromycin_dihydrate-1 -->

---

## Why No Prediction Was Generated

The `predicted_indications` array in this Evidence Pack is **empty**. This prevents the core repurposing analysis from proceeding. There are two likely causes:

1. **Missing DrugBank ID**: The field `drugbank_id` is `null`. The TxGNN knowledge graph uses DrugBank IDs as the primary node identifier.

2. **Salt form mismatch**: The submitted query used `"AZITHROMYCIN DIHYDRATE"` (a specific salt/hydrate form). The knowledge graph likely indexes this compound under its INN `"Azithromycin"` (DrugBank: **DB00207**). A simple name normalisation mismatch may be causing the lookup to fail.

**Recommended fix**: Confirm DrugBank ID as **DB00207**, update the candidate record, and re-run the TxGNN prediction pipeline.

---

## Why This Prediction Would Be Pharmacologically Reasonable (Background)

Even without TxGNN output, Azithromycin is an active drug repurposing research target. For context when re-running the pipeline:

Azithromycin inhibits bacterial protein synthesis by binding to the **50S ribosomal subunit** (23S rRNA), blocking peptide translocation. Beyond its bacteriostatic/bactericidal activity, it exhibits well-documented **immunomodulatory and anti-inflammatory effects** — reducing pro-inflammatory cytokines (IL-6, IL-8, TNF-α), modulating neutrophil function, and inhibiting biofilm formation. These properties have prompted investigation in non-infectious conditions.

Its original indication in bacterial infection overlaps mechanistically with conditions driven by dysregulated inflammation and microbial-host interaction, which is why the TxGNN model would be expected to generate predictions in areas such as respiratory inflammatory disease, autoimmune conditions, and protozoal infections once the pipeline runs correctly.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 31/20.1.1/0045 | Zithromax | tablet | Valid |
| 33/20.1.1/0269 | Clamelle | capsule | Valid |
| 36/20.1.1/0164 | Varimax | capsule | Valid |
| 36/20.1.1/0190 | Zithromax iv pow f/sol f/infusion | injection | Valid |
| 37/20.1.1/0222 | Aspen azithromycin | tablet | Valid |

Showing 5 of 42 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

Safety data were not retrieved in this Evidence Pack. Two gaps are flagged:

| Data Gap ID | Item | Severity | Impact |
|-------------|------|----------|--------|
| DG001 | SAHPRA-approved PI — warnings and contraindications | **Blocking** | Cannot complete safety screening |
| DG002 | Mechanism of Action (MOA) from DrugBank | High | Cannot complete mechanistic rationale analysis |

Please refer to the **SAHPRA-approved Professional Information (PI)** for full safety information. Report adverse drug reactions to SAHPRA via the MedWatch SA platform.

Key safety areas to review when PI is retrieved include: QTc prolongation risk, hepatotoxicity, drug-drug interactions (particularly with other QT-prolonging agents and anticoagulants), and contraindications in patients with macrolide hypersensitivity.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No TxGNN predictions were generated due to a missing DrugBank ID, and both safety and SAHPRA regulatory data are absent. There is insufficient information to evaluate this candidate for repurposing at this time.

**To proceed, the following is needed:**

- [ ] **Confirm DrugBank ID** as DB00207 ("Azithromycin") and re-run TxGNN prediction pipeline with the correct identifier
- [ ] **Retrieve SAHPRA registration records** directly from the [SAHPRA online portal](https://www.sahpra.org.za/) to establish true South African market status
- [ ] **Obtain and parse the SAHPRA-approved PI** to populate warnings, contraindications, and MOA fields (resolves DG001 and DG002)
- [ ] **Verify EML status** and confirm alignment with current South African Standard Treatment Guidelines
- [ ] **Re-submit Evidence Pack** once drug name normalisation (INN vs. salt form) is resolved at the data ingestion layer to prevent similar lookup failures for other dihydrate/salt-form submissions

---

*This report is generated for research purposes only and does not constitute medical advice. All drug repurposing candidates require clinical validation before therapeutic application. This evaluation was prepared in accordance with YMYL standards for South African healthcare professionals.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "This is almost certainly a **data collection failure**, not the true regulatory situation" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

