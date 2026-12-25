---
layout: default
title: Naphazoline
parent: Model Prediction Only (L5)
nav_order: 336
drugbank_id: DB06711
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Naphazoline: predicted new indication Hypotrichosis simplex of the scalp (evidence level L5). Approved use: Not stated in the SAHPRA registration data"
monitor_inn: "NAPHAZOLINE"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
---

# Naphazoline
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

## Naphazoline: From Ocular Redness (Decongestant Use) to Hypotrichosis Simplex of the Scalp
{: .text-alpha }

## One-Sentence Summary

Naphazoline is a vasoconstrictor (alpha-adrenergic agonist) used in eye drops to temporarily reduce redness by narrowing swollen blood vessels.
The TxGNN model predicts it may be effective for **hypotrichosis simplex of the scalp**,
but there are currently **no clinical trials and no publications** supporting this direction; it is a model-only prediction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the SAHPRA registration data; pharmacology data describe use as a vasoconstrictor to reduce eye redness |
| Predicted New Indication | Hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 16 of 18; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 18 (valid: 16, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of naphazoline as: Adrenergic receptor alpha agonist ([ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, naphazoline is an alpha-adrenergic agonist. It acts on alpha-1A, alpha-2A and alpha-2C adrenoceptors, and its effect of narrowing blood vessels is established for ocular redness.

A plausible link between this vasoconstrictor action and a hereditary hair-growth disorder has not been established. The high score (0.9983) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions (congenital hypotrichosis milia, diffuse alopecia areata, alopecia, hypertrichosis) face the same problem. For alopecia in general, established agents such as minoxidil act through vasodilation and potassium channel opening, so the mechanistic direction of a vasoconstrictor is questionable. In alopecia areata, an autoimmune condition, topical vasoconstriction has no known immunomodulatory benefit and could in theory reduce follicular perfusion.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for the leading prediction (hypotrichosis simplex of the scalp).

For the lower-ranked prediction of open-angle glaucoma, one publication was linked, but it does not evaluate naphazoline:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1295525](https://pubmed.ncbi.nlm.nih.gov/1295525/) | 1992 | Unclear (clinical/laser study) | Australian and New Zealand Journal of Ophthalmology | Effect of topical corticosteroids on laser-induced peripheral anterior synechiae after argon laser trabeculoplasty; does not study naphazoline and does not support efficacy |

---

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

Essential Medicines List (EML) status was not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-naphazoline-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient products. Essential Medicines List (EML) status was not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-naphazoline-1 -->

---

<!-- review:begin za-lf-20261225-naphazoline-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Naphazoline the data hold 18 registrations, of which 16 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | drops | 4 |
| Dosage form | Nod | 4 |
| Dosage form | Dro | 2 |
| Dosage form | Een | 1 |
| Dosage form | solution | 1 |
| Pharmacological classification | A 1601, NASAL DECONGESTANTS | 6 |
| Pharmacological classification | A 1504, OPHTHALMIC PREPARATIONS. OTHER | 4 |
| Pharmacological classification | A 1501, OPHTHALMIC PREPARATIONS WITH ANTIBIOTICS AND/OR SULPHONAMIDES | 2 |
| Formulation | Combination product | 16 |
| Registration holder | Adcock Ingram Limited | 4 |
| Registration holder | Pharmacare Limited û Woodmead | 3 |
| Registration holder | Technikon Laboratories (Pty) Ltd û Anvil Road | 2 |
| Registration holder | Novartis South Africa (Pty) Ltd | 1 |
| Registration holder | Brunel Laboratoria (Pty) Ltd | 1 |
| Registration holder | Other items: 2 | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 16 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-naphazoline-1 -->

## Safety Considerations

- **Disease associations flagged by the knowledge graph (not label text):** hypertension and other hypertensive disorders, cardiovascular and heart disease, hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, angle-closure (closed-angle) glaucoma, hyperthyroidism (Graves disease, thyrotoxicosis), and eye infections including conjunctivitis. These come from graph-based contraindication links and should be confirmed against the approved label.
- **Glaucoma caution:** alpha-agonist mydriatic effects carry a risk of angle closure in susceptible patients, which is relevant to the glaucoma predictions.
- **Pharmacological targets:** alpha-1A, alpha-2A and alpha-2C adrenoceptors (human), plus a mouse trace amine receptor entry. No drug-drug interaction data with other medicines were identified.

SAHPRA package insert warnings and contraindications were not available. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All predictions are model-based only (L5), with no supporting trials or publications. The mechanism is doubtful for hair disorders (a vasoconstrictor versus established vasodilating agents), and for glaucoma predictions there is an angle-closure safety concern. Safety review cannot proceed without the PI.

**To proceed, the following is needed:**
- Retrieve and review the SAHPRA package inserts (warnings, contraindications, approved indications)
- Obtain mechanism of action data from DrugBank
- A systematic literature search for naphazoline in hair disorders (and glaucoma) to look for any direct evidence
- Preclinical or mechanistic evidence showing a plausible biological link before any clinical consideration
- Confirmation of formulation and route suitability for any new indication (currently eye drops and nasal drops or sprays are registered)

<!-- review:begin za-lic-20261124b-naphazoline-1 -->

> **Review correction (2026-11-24)**: Originally stated: "(currently only ophthalmic drops are registered)" Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-naphazoline-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "(currently only ophthalmic drops are registered)" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |
| 2026-12-25 | Registration facts for South Africa (counted over 16 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

