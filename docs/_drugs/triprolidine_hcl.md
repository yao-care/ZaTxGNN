---
layout: default
title: Triprolidine Hcl
parent: Model Prediction Only (L5)
nav_order: 536
evidence_level: L5
indication_count: 5
drugbank_id: DB00427
monitor_inn: "Triprolidine"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic"]
last_modified_at: 2026-12-22
description: "Triprolidine Hcl: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 54 SAHPRA registrations (26 valid)"
---

# Triprolidine Hcl
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Triprolidine Hcl: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Triprolidine is a first-generation antihistamine that blocks H1 receptors and is mostly sold in South Africa as part of cough and cold combination products.
The TxGNN model predicts it may be useful for **nasal cavity disease**, a broad and non-specific label.
No clinical trials or publications were found for this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 26 of 54) |
| Number of SAHPRA Registrations | 54 (valid: 26) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of triprolidine hcl as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034), CC BY-SA 3.0; accessed 2026-12-21.) Based on its drug class, triprolidine is a first-generation alkylamine H1-receptor antagonist. Blocking histamine at H1 receptors reduces sneezing, runny nose and nasal itching. A link to histamine-driven nasal conditions such as allergic rhinitis is therefore biologically plausible.

"Nasal cavity disease" covers many different conditions, including allergic, infectious, structural and inflammatory ones. An antihistamine would only be expected to help the histamine-mediated types, and mainly for symptom relief. The TxGNN score is a model output and is not clinical evidence. It cannot show that triprolidine works for any specific nasal condition.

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
| 27/10.1/0536 | Trifen expect paediatric | syrup | Valid |
| 27/10.1/0537 | Trifen expect adult | syrup | Valid |
| 27/5.8/0260 | Adco-flupain | syrup | Valid |
| 28/10.1/0433 | Flusin junior cough | syrup | Valid |
| 30/10.1/0050 | Flusin Expectorant Syrup | solution | Valid |

Showing 5 of 54 registrations (valid registrations first).

<!-- licenses:end -->

Triprolidine is marketed in South Africa, and valid registrations exist. Of the valid registrations, one is a single-ingredient tablet product. The rest are combination products, mainly cough, cold and decongestant syrups and tablets, and their licences do not describe how single-ingredient triprolidine is approved. A large number of older combination registrations have been cancelled. Approved indication text is not captured in the local licence records. Essential Medicines List (EML) status was not available in the data compiled for this report.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a plausible class-level mechanism, but no trials or publications address nasal cavity disease. The disease label is also too broad to define a clear treatment target. The evidence is at the model-prediction level only (L5).

**To proceed, the following is needed:**
- A more specific target condition, such as allergic rhinitis, with a defined patient population and outcome measures
- A search of clinical trial registries (including SANCTR and PACTR) and the literature for triprolidine in that specific condition
- Mechanism of action data confirmed from a primary source such as DrugBank
- Safety information from the SAHPRA-approved PI, especially for sedation and anticholinergic effects in children and older adults
- A comparison with existing second-generation antihistamines and intranasal treatments for the chosen condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data for triprolidine is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

