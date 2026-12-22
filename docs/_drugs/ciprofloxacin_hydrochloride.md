---
layout: default
title: Ciprofloxacin Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 121
evidence_level: L5
indication_count: 9
drugbank_id: DB00537
monitor_inn: "Ciprofloxacin"
predicted_indications: ["diffuse scleroderma", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "punctate epithelial keratoconjunctivitis", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-12-22
description: "Ciprofloxacin Hydrochloride: predicted new indication Diffuse scleroderma (evidence level L5). In South Africa: 107 SAHPRA registrations (75 valid)"
---

# Ciprofloxacin Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Ciprofloxacin Hydrochloride: Diffuse scleroderma
{: .text-alpha }

## One-Sentence Summary

Ciprofloxacin Hydrochloride is a broad-spectrum fluoroquinolone antibiotic widely used for bacterial infections including urinary tract infections, respiratory tract infections, and skin and soft tissue infections.
No TxGNN repurposing predictions were generated for this drug in the current evidence pack, as critical inputs — including the DrugBank ID, mechanism of action, and original indication mapping — were not resolved.
A meaningful drug repurposing evaluation cannot be completed until these data gaps are remediated.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Diffuse scleroderma |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 — model prediction not generated; no supporting studies retrievable |
| South Africa Market Status | Marketed (valid licences: 75 of 107; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 107 (valid: 75, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why No Predictions Were Generated

The TxGNN pipeline requires a confirmed DrugBank ID to anchor the drug within the knowledge graph and generate repurposing candidates. Although the DrugBank query returned one result (`result_status: success`, `result_count: 1`), the DrugBank ID field was not populated in the processed output and no original indications were mapped.

Ciprofloxacin Hydrochloride is a well-characterised fluoroquinolone antibiotic. Its mechanism centres on inhibiting bacterial DNA gyrase (topoisomerase II) and topoisomerase IV, enzymes essential for DNA replication and repair in bacteria. These targets have attracted research interest beyond antibacterial use — notably in oncology (gyrase-like topoisomerases in cancer cells) and inflammatory conditions — meaning that once DrugBank linkage is restored, TxGNN may generate meaningful repurposing candidates.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 32/20.1.1/0118 | Ciprofloxacin 250 pharma-q | tablet | Valid |
| 32/20.1.1/0119 | Ciprofloxacin 500 pharma-q | tablet | Valid |
| 33/20.1.1/0365 | Cifran 250 | tablet | Valid |
| 33/20.1.1/0366 | Cifran 500 | tablet | Valid |
| 33/20.1.1/0371 | Simayla ciprofloxacin | tablet | Valid |

Showing 5 of 107 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for complete safety information. Report adverse drug reactions to SAHPRA via the MedSafety online reporting portal.

> **Note:** Key warnings, contraindications, and drug–drug interaction data were all flagged as unavailable in this evidence pack. Two data gaps were formally recorded:
> - **DG001 (Blocking):** SAHPRA PI warnings and contraindications not retrieved — prevents safety pre-screening.
> - **DG002 (High):** Mechanism of action not retrieved from DrugBank — prevents mechanistic plausibility analysis.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No repurposing predictions were generated because the DrugBank ID linkage failed downstream of a successful API query, leaving the TxGNN knowledge graph without an entry point for this drug. Proceeding without predictions or safety data would not be clinically meaningful.

**To proceed, the following is needed:**

- **Resolve DrugBank ID:** The DrugBank query succeeded but the ID was not written to the evidence pack. Confirm the correct identifier (expected: DB00537) and re-run the mapping step.
- **Retrieve SAHPRA PI (DG001 — Blocking):** Download and parse the SAHPRA-approved Professional Information PDF to extract warnings, contraindications, and approved indications; this is required before any safety pre-screening can proceed.
- **Retrieve MOA from DrugBank (DG002 — High):** Query the DrugBank API for mechanism of action, pharmacodynamics, and target data to enable mechanistic plausibility analysis.

---

*This report is generated for research purposes only and does not constitute medical advice. All drug repurposing candidates require clinical validation before any therapeutic application. Data cutoff: 2026-04-05.*
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

