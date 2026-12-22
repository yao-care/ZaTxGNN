---
layout: default
title: Caffeine Anhydrous
parent: Model Prediction Only (L5)
nav_order: 82
evidence_level: L5
indication_count: 8
drugbank_id: DB00201
monitor_inn: "Caffeine"
predicted_indications: ["nasal cavity disease", "thrombotic disease", "papillary conjunctivitis", "neuralgia", "glossodynia", "coccygodynia", "trigeminal autonomic cephalalgia", "vein disease"]
last_modified_at: 2026-12-22
description: "Caffeine Anhydrous: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 205 SAHPRA registrations (135 valid)"
---

# Caffeine Anhydrous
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

## Caffeine Anhydrous: Nasal cavity disease
{: .text-alpha }

## Summary

Caffeine Anhydrous is a drug compound currently under entry into the TxGNN South Africa repurposing pipeline. No original indication data is recorded in this Evidence Pack, and the TxGNN model has not generated any repurposing predictions for this compound at this time. This report documents the current state of available data and provides guidance on the next steps required before a repurposing evaluation can proceed.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 — Model prediction not yet generated; no supporting studies |
| South Africa Market Status | Marketed (valid licences: 135 of 205; 5 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 205 (valid: 135, of which 5 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

---

## Why No Prediction is Available

For this submission, both inputs are missing:

- The DrugBank ID for Caffeine Anhydrous was not resolved, despite a successful DrugBank query on 26 March 2026. This may indicate a name-matching failure — "Caffeine Anhydrous" is the anhydrous salt form, whereas DrugBank indexes the compound under **Caffeine** (DB00201). A name normalisation step is needed.
- No original indications are recorded in the Evidence Pack, meaning the pipeline cannot establish a disease anchor for graph traversal.

Until these two gaps are resolved, no TxGNN score, no disease candidates, and no evidence retrieval (clinical trials, literature) can be generated.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/5.8/0782 | Sinuend | tablet | Valid |
| 34/2.8/0489 | Codoxol | tablet | Valid |
| B675 (ACT 101/1965) | Syndol | tablet | Valid (status not confirmed by SAHPRA) |
| 27/2.8/0137 | Astrapain forte | tablet | Valid |
| 27/2.8/0231 | Vacudol Forte | tablet | Valid |

Showing 5 of 205 registrations (valid registrations first).

<!-- licenses:end -->

Caffeine Anhydrous has **no current SAHPRA registrations**.

> **Note:** Caffeine-containing combination products (e.g., analgesic combinations) may hold separate registrations under different active ingredient entries. These would not appear in a search conducted under "Caffeine Anhydrous" and would require a dedicated search under each combination product name.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA via the MedSafety reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
This Evidence Pack contains two blocking data gaps — no DrugBank ID resolution and no original indication data — that prevent the TxGNN repurposing pipeline from generating any candidate predictions. There is no actionable repurposing output to evaluate at this stage.

**To proceed, the following is needed:**

1. **Resolve DrugBank ID**: Re-query DrugBank using the normalised name **"Caffeine"** (DB00201) rather than "Caffeine Anhydrous".
2. **Establish original indications**: Retrieve approved indications from the SAHPRA product register or, if absent, from a reference database (DrugBank, WHO INN records, or the British National Formulary).
3. **Retrieve mechanism of action (MOA)**: Query DrugBank API for the pharmacological action of DB00201 to support mechanistic plausibility analysis once predictions are available.
4. **Re-run TxGNN pipeline**: Once DrugBank ID and at least one original indication are confirmed, re-submit to generate repurposing candidates and trigger evidence collection from ClinicalTrials.gov, PubMed, and ICTRP.
5. **Check combination product registrations**: Search the SAHPRA register separately for caffeine-containing combination products to determine actual market presence in South Africa.

> ⚠️ **YMYL Disclaimer:** This report is for research reference purposes only and does not constitute medical advice. Any drug repurposing candidate identified by TxGNN requires clinical validation before therapeutic application.
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

