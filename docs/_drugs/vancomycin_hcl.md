---
layout: default
title: Vancomycin Hcl
parent: Model Prediction Only (L5)
nav_order: 545
evidence_level: L5
indication_count: 10
drugbank_id: DB00512
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
last_modified_at: 2026-12-22
description: "Vancomycin Hcl: predicted new indication Diffuse scleroderma (evidence level L5). In South Africa: 30 SAHPRA registrations (24 valid)"
---

# Vancomycin Hcl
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

## Vancomycin Hcl: Diffuse scleroderma
{: .text-alpha }

## One-Sentence Summary

Vancomycin is a glycopeptide antibiotic that is registered and marketed in South Africa.
The TxGNN model predicts it may be effective for **diffuse scleroderma (diffuse scleroderma)**, but there are **no clinical trials** and only **1 publication** (an unrelated case report) in the data compiled for this report. The evidence level is L5, which means the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Diffuse scleroderma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 24 of 30; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 30 (valid: 24, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for vancomycin hcl: "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), label version 2026-08-19; accessed 2026-12-21.) Vancomycin is a glycopeptide antibiotic. Its established action is against gram-positive bacteria, through inhibition of cell wall synthesis.

Diffuse scleroderma (diffuse systemic sclerosis) is an autoimmune and fibrotic disease. It is not a bacterial infection. Vancomycin has no known antifibrotic or immunomodulatory action that is relevant to this condition. The high prediction score therefore looks like an artefact of the model rather than a pharmacological signal, and no plausible mechanistic link can be proposed at this stage.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | Case report | The American Journal of Case Reports | A 56-year-old man with diffuse exfoliative rash (erythroderma), sepsis and eosinophilia. This is not a study of scleroderma and does not test vancomycin as a treatment for it. |

---

## South Africa Market Information

Vancomycin is marketed in South Africa, with products in injectable (injection, infusion, vial) and oral (capsule) forms. No approved indication text is recorded in the local data.

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/20.1.1/0675 | Vancomycin- Faulding 1G | injection | Valid |
| 42/20.1.1/0971 | Gulf vancomycin powder for injection 10m | injection | Valid |
| 42/20.1.1/0972 | Gulf vancomycin powder for injection 20 | injection | Valid |
| 53/20.1.1/0584 | Comavyn 125 | capsule | Valid (status not confirmed by SAHPRA) |
| 54/20.1.1/0295 | Cytovan 1G Iv | infusion | Valid |

Showing 5 of 30 registrations (valid registrations first).

<!-- licenses:end -->

The five registrations above are examples; 30 licences are recorded in total.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There is no clinical trial, no relevant publication and no plausible mechanism linking vancomycin to diffuse scleroderma. The prediction rests on the model score alone (evidence level L5).

**To proceed, the following is needed:**
- A mechanistic rationale showing a plausible antifibrotic or immunomodulatory action of vancomycin
- Mechanism of action data for vancomycin
- Direct preclinical or clinical studies in diffuse scleroderma
- Safety information from the SAHPRA-approved Professional Information (PI), which is currently missing

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

