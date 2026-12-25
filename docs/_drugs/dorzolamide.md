---
layout: default
title: Dorzolamide
parent: Model Prediction Only (L5)
nav_order: 199
drugbank_id: DB00869
evidence_level: L5
indication_count: 7
monitor_inn: "Dorzolamide"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "congestive heart failure", "acute pulmonary heart disease", "respiratory failure"]
last_modified_at: 2026-11-24
description: "Dorzolamide: predicted new indication hypotrichosis simplex of the scalp (evidence level L5). In South Africa: 34 SAHPRA registrations (29 valid)"
---

# Dorzolamide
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

## Dorzolamide: carbonic anhydrase inhibitor → hypotrichosis simplex of the scalp
{: .text-alpha }

## One-Sentence Summary

Dorzolamide is a topical carbonic anhydrase inhibitor, supplied in South Africa as eye drops.
The TxGNN model predicts it may be relevant to **hypotrichosis simplex of the scalp**, a hereditary hair-loss disorder.
There are **no clinical trials and no publications** supporting this prediction, so it rests on the model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 29 of 34) |
| Number of SAHPRA Registrations | 34 (valid: 29) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dorzolamide: "Carbonic anhydrase (CA) is an enzyme found in many tissues of the body including the eye. It catalyzes the reversible reaction involving the hydration of carbon dioxide and the dehydration of carbonic acid. […] Dorzolamide hydrochloride ophthalmic solution contains dorzolamide hydrochloride, an inhibitor of human carbonic anhydrase II." ([DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea), label version 2026-11-14; accessed 2026-11-19.) Pharmacology records list human carbonic anhydrase isoforms (CA1, CA7, CA12 and CA14) as dorzolamide's targets. This is consistent with its known class as a carbonic anhydrase inhibitor.

No plausible mechanistic link has been identified between carbonic anhydrase inhibition and a hereditary hair follicle disorder. Hypotrichosis simplex of the scalp is a genetic condition of hair growth, and nothing in the available data connects the drug's pharmacology to the hair follicle. The high TxGNN score is therefore most likely a network-based artefact rather than a signal of real efficacy.

Route compatibility has not been assessed. The only local dosage form is eye drops, and no dosage form suited to the scalp has been identified.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/15.4/0766 | Trusopt 5ml owi | drops | Valid |
| 32/15.4/0525 | Cosopt 5ml | drops | Valid |
| 45/15.4/1035 | Glaucopress 5ml | drops | Valid |
| 46/15.4/0684 | Glaumide-co 5ml | drops | Valid |
| 51/15.4/0066 | Glautidor | drops | Valid |

Showing 5 of 34 registrations (valid registrations first).

<!-- licenses:end -->

Approved-indication text and manufacturer details are not recorded in the local data, so inclusion on the Essential Medicines List could not be assessed from the data compiled for this report.

<!-- review:begin za-lic-20261105-dorzolamide-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Two SAHPRA registrations are recorded as valid, both single-ingredient products supplied as drops. No registration is cancelled. Approved-indication text and manufacturer details are not recorded in the local data, so inclusion on the Essential Medicines List could not be assessed from the data compiled for this report." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-dorzolamide-1 -->

<!-- review:begin za-lic-20261124b-dorzolamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The registration table is generated separately from the licence records." Removed: it said the registration table is provided separately; the programme-generated registration table is now shown at the start of South Africa Market Information. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-dorzolamide-1 -->

<!-- review:begin za-lf-20261225-dorzolamide-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Dorzolamide the data hold 34 registrations, of which 29 are current and 5 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | solution | 16 |
| Dosage form | drops | 9 |
| Dosage form | of solution | 1 |
| Pharmacological classification | 15.4 Others | 8 |
| Pharmacological classification | Not Indicated | 5 |
| Formulation | Combination product | 28 |
| Formulation | Single-ingredient product | 1 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 4 |
| Registration holder | FDC SA (Pty) Ltd | 4 |
| Registration holder | Adcock Ingram Limited | 4 |
| Registration holder | Gen-Eye (Pty) Ltd | 3 |
| Registration holder | Trinity Pharma (Pty) Ltd | 3 |
| Registration holder | Other items: 8 | 11 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 29 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-dorzolamide-1 -->

## Safety Considerations

Package-insert warnings and contraindications are not available in the data compiled for this report. This is a blocking data gap. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

The following conditions are flagged as possible cautions in computational drug-disease data. They are not taken from label text and must be checked against the PI:
- Diabetes mellitus, diabetic ketoacidosis and hypoglycaemia
- Myasthenia gravis and other neuromuscular junction disease
- Hyperthyroidism, Graves disease and thyrotoxicosis
- Atrioventricular block
- Pulmonary emphysema and bronchial disease
- Anaphylaxis

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications, no plausible mechanism, and no suitable scalp formulation. The evidence level is L5, so there is no basis to pursue it now.

**To proceed, the following is needed:**
- A mechanistic rationale linking carbonic anhydrase inhibition to hair follicle biology
- Preclinical or clinical evidence that directly studies this condition
- Assessment of route and formulation feasibility, since the local products are eye drops only
- The SAHPRA package insert, so that warnings and contraindications can be reviewed

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Two SAHPRA registrations are recorded as valid, both single-ingredient products supplied as drops. No registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |
| 2026-11-24 | Removed: "The registration table is generated separately from the licence records." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 29 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

