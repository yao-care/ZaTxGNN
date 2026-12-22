---
layout: default
title: Pheniramine Maleate
parent: Model Prediction Only (L5)
nav_order: 411
evidence_level: L5
indication_count: 1
drugbank_id: DB01620
monitor_inn: "Pheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-22
description: "Pheniramine Maleate: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 9 SAHPRA registrations (5 valid)"
---

# Pheniramine Maleate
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

## Pheniramine Maleate: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Pheniramine maleate is a first-generation H1 antihistamine with anticholinergic activity. In South Africa it is registered only as a component of combination products.
The TxGNN model predicts it may be useful for **nasal cavity disease** (TxGNN score 0.9928).
No clinical trials or publications were found in the data compiled for this report, so the prediction currently rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9928 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 5 of 9) |
| Number of SAHPRA Registrations | 9 (valid: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pheniramine maleate as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653), CC BY-SA 3.0; accessed 2026-12-21.) The following reasoning therefore comes from general pharmacological knowledge, not from the supplied data.

Pheniramine is an H1 receptor antagonist. Blocking H1 receptors can plausibly reduce sneezing, nasal itching and watery nasal discharge in histamine-mediated conditions such as allergic rhinitis. Its anticholinergic activity may also reduce nasal secretions. This is consistent with its presence in several combination products registered in South Africa.

"Nasal cavity disease" is a very broad category. It also includes structural, infectious and neoplastic disorders, for which an antihistamine has no plausible benefit. The mechanistic rationale supports, at most, a histamine-mediated subset such as allergic rhinitis. It does not support the whole category. The score is a model output and does not show that the drug works for any specific nasal condition.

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
| G1796 | Calasthetic | cream | Valid |
| C0989 | Triaminic Oral Drops | solution | Valid |
| C0991 | Degoran Bitabs | Not recorded | Valid |
| G1244 | COFF-UP | Not recorded | Valid |
| H1495 | Dristan Nasal Mist | Not recorded | Valid |

Showing 5 of 9 registrations (valid registrations first).

<!-- licenses:end -->

All nine SAHPRA registrations found for pheniramine maleate are **combination products**, and none is a single-ingredient product. Five of the nine are currently valid and four are cancelled. The marketed status therefore applies only to these combination products. It says nothing about pheniramine maleate as a single ingredient.

The registered dosage forms include an effervescent tablet, a cream and a solution. Several records have no dosage form listed. Approved indication text is not recorded in the local data, and no Essential Medicines List status could be confirmed from it. The registration table is generated from the licence records and is added separately.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no registered trials or publications that study this disease, which places it at evidence level L5. The predicted category is also too broad, and the local data contain no label-based safety information. This is not enough to justify moving forward.

**To proceed, the following is needed:**
- A narrower, clinically defined target condition, such as allergic rhinitis, instead of the broad "nasal cavity disease" category
- Clinical or observational evidence that directly studies the chosen condition
- Mechanism of action data for pheniramine from a curated source such as DrugBank
- Warnings and contraindications from the SAHPRA Professional Information, which is needed before any safety screening
- Confirmation that a suitable formulation and route are available. Route compatibility has not been assessed, and the registered products are all combinations.

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

