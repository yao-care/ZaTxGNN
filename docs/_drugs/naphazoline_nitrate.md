---
layout: default
title: Naphazoline Nitrate
parent: Model Prediction Only (L5)
nav_order: 376
evidence_level: L5
indication_count: 10
drugbank_id: DB06711
monitor_inn: "Naphazoline"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
last_modified_at: 2026-12-22
description: "Naphazoline Nitrate: predicted new indication Hypotrichosis simplex of the scalp (evidence level L5). In South Africa: 18 SAHPRA registrations (16 valid)"
---

# Naphazoline Nitrate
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

## Naphazoline Nitrate: Hypotrichosis simplex of the scalp
{: .text-alpha }

## One-Sentence Summary

Naphazoline nitrate is a topical alpha-adrenergic vasoconstrictor used in eye and nasal decongestant products. The TxGNN model predicts it may be relevant for **hypotrichosis simplex of the scalp**, but **no clinical trials and no publications** support this prediction, and the proposed mechanism is not credible.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 16 of 18; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 18 (valid: 16, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of naphazoline nitrate as: Adrenergic receptor alpha agonist ([ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706), CC BY-SA 3.0; accessed 2026-12-21.) Naphazoline is known as a topical alpha-adrenergic agonist that constricts blood vessels, and it is used in decongestant products.

The predicted condition, hypotrichosis simplex of the scalp, is a genetic hair-loss disorder. Vasoconstriction would not be expected to promote hair growth. Topical vasodilators such as minoxidil are associated with hair growth, so the pharmacology of naphazoline points in the opposite direction. The high score appears to reflect computational proximity rather than a real biological link. In this assessment, no credible mechanistic link was identified.

Other predictions in the data (for example, alopecia and diffuse alopecia areata) have the same weakness: no trials, no literature and no plausible mechanism. For alopecia areata, an autoimmune condition, naphazoline has no known immunomodulatory activity.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for hypotrichosis simplex of the scalp.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| H1124 | Antistin privin 10ml | drops | Valid |
| H1176 | Murine clear eyes 15ml | drops | Valid |
| H1236 | Covomycin 7.5ml | Een | Valid |
| H1272 | Oculosan 10ml | drops | Valid |
| H1318 | Safyr bleu 15ml | drops | Valid |

Showing 5 of 18 registrations (valid registrations first).

<!-- licenses:end -->

All registrations listed are combination products; none is a single-ingredient naphazoline registration. The 5 shown are the first of 18 registrations in the local data, of which 16 are valid combination products and 2 are cancelled. The status of 3 registrations could not be confirmed. The approved indication text is not recorded in the local data.

## Safety Considerations

- **Drug Interactions**: No interactions were found in the data compiled for this report.

Safety data from the product label (warnings and contraindications) are not available here. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

As a general pharmacological caution, alpha-agonist vasoconstrictors can cause mydriasis and may pose a risk in angle-closure glaucoma. This is relevant to the lower-ranked glaucoma predictions, which are also unsupported by evidence.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9983) but no clinical trials, no literature and no plausible mechanism. The evidence level is L5 (model prediction only). Vasoconstriction runs counter to the goal of promoting hair growth.

**To proceed, the following is needed:**
- Mechanism of action data (for example from DrugBank) and a credible biological rationale for hair-growth effects
- Any preclinical or clinical study directly addressing naphazoline in hypotrichosis simplex of the scalp
- Safety information from the SAHPRA Professional Information, which is currently missing
- Confirmation of the status of the 3 registrations with unconfirmed status

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

