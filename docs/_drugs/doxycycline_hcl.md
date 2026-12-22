---
layout: default
title: Doxycycline Hcl
parent: Model Prediction Only (L5)
nav_order: 202
evidence_level: L5
indication_count: 10
drugbank_id: DB00254
monitor_inn: "Doxycycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "exposure keratitis", "chronic gingivitis"]
last_modified_at: 2026-12-22
description: "Doxycycline Hcl: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). In South Africa: 28 SAHPRA registrations (13 valid)"
---

# Doxycycline Hcl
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

## Doxycycline Hcl: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Doxycycline HCL is a broad-spectrum tetracycline antibiotic widely used for bacterial infections, malaria prophylaxis, and inflammatory conditions.
However, the TxGNN pipeline was unable to generate any repurposing predictions for this drug candidate in the current evidence pack.
Critical data gaps — including missing mechanism of action data and absent SAHPRA registration records — prevent a meaningful repurposing assessment at this stage.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 — Model prediction unavailable; no supporting studies retrieved |
| South Africa Market Status | Marketed (valid licences: 13 of 28; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 28 (valid: 13, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

---

## Why is This Prediction Reasonable?

No TxGNN predictions were generated for this candidate. The `predicted_indications` field in the Evidence Pack is empty.

According to the Mechanism of Action section of the US FDA-approved prescribing information for doxycycline hcl: "Doxycycline inhibits bacterial protein synthesis by binding to the 30S ribosomal subunit. Doxycycline has bacteriostatic activity against a broad range of Gram-positive and Gram-negative bacteria." ([DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8), label version 2026-07-09; accessed 2026-12-21.) Based on known pharmacological literature, Doxycycline HCL is a tetracycline-class antibiotic that inhibits bacterial protein synthesis by blocking the 30S ribosomal subunit. Beyond its antimicrobial properties, doxycycline is also known to have anti-inflammatory and matrix metalloproteinase (MMP) inhibitory effects, which have historically supported its investigation in non-infectious conditions such as rosacea, periodontitis, and certain oncological contexts.

However, since the Evidence Pack contains no predicted indications and no original indications were parsed from regulatory records, no formal mechanistic repurposing analysis can be completed at this time. The pipeline must be re-run with corrected drug identifiers and data sources before a substantive evaluation is possible.

---

## Clinical Trial Evidence

Currently no related clinical trials registered in this Evidence Pack.

---

## Literature Evidence

Currently no related literature available in this Evidence Pack.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/20.1.1/0495 | Doxycyl | capsule | Valid |
| 28/20.1.1/0059 | Doxycyl | capsule | Valid |
| 31/20.1.1/0425 | Doxycycline biotech | tablet | Valid |
| 32/20.1.1/0117 | Doxymed | tablet | Valid |
| 32/20.1.1/0254 | Doxytet | capsule | Valid |

Showing 5 of 28 registrations (valid registrations first).

<!-- licenses:end -->

> **Note for reviewers:** Doxycycline is known to be widely available in South Africa under multiple brand names and is included in the South African Essential Medicines List (EML). The absence of records here is most likely a data pipeline issue — the drug name query ("DOXYCYCLINE HCL") may not have matched the exact string used in the SAHPRA database. A manual SAHPRA search using the INN "doxycycline" or known brand names (e.g., Cyclodox, Vibramycin) is recommended to retrieve actual registration data.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack contains no predicted indications, no parsed regulatory data, and no mechanism of action records. Two blocking-level data gaps (DG001: SAHPRA PI warnings/contraindications; DG002: mechanism of action) prevent entry into the standard safety and efficacy evaluation workflow.

**To proceed, the following is needed:**

- **Resolve DG001** — Retrieve the SAHPRA-approved Professional Information (PI) for doxycycline; parse warnings, contraindications, and pregnancy/lactation precautions.
- **Resolve DG002** — Query the DrugBank API using the correct DrugBank ID for doxycycline (DB00254) to retrieve the full mechanism of action and pharmacological category.
- **Fix drug name matching** — Re-run the regulatory query using the INN "doxycycline" (without the salt suffix "HCL") and verify against the SAHPRA product database to recover actual market status and registration count.
- **Verify EML status** — Confirm whether doxycycline appears in the current South African Essential Medicines List and at which care level, as this affects access and formulary considerations.

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

