---
layout: default
title: Tretinoin
parent: Model Prediction Only (L5)
nav_order: 458
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Tretinoin"
predicted_indications: ["rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "juvenile idiopathic arthritis", "juvenile chronic polyarthritis", "juvenile arthritis due to defect in LACC1", "osteoarthritis", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "Quinquaud's folliculitis decalvans"]
description: "Tretinoin: predicted new indication Rheumatoid nodulosis (evidence level L5). In South Africa: 10 SAHPRA registrations (10 valid)"
---

# Tretinoin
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

## Tretinoin: Rheumatoid nodulosis
{: .text-alpha }

## One-Sentence Summary

Tretinoin (all-trans retinoic acid) was originally used to treat acne, acute promyelocytic leukaemia, acquired keratosis and palmoplantar keratoderma.
The TxGNN model predicts it may be effective for **rheumatoid nodulosis**, but this is a computational prediction only, with **no clinical trials** and **no relevant publications** currently supporting it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rheumatoid nodulosis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 10 of 10; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 10 (valid: 10, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tretinoin: "Tretinoin induces cytodifferentiation and decreased proliferation of APL cells in culture and in vivo. In APL patients, tretinoin treatment produces an initial maturation of the primitive promyelocytes derived from the leukemic clone, followed by a repopulation of the bone marrow and peripheral blood by normal, polyclonal hematopoietic cells in patients achieving complete remission (CR)." ([DailyMed: tretinoin prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c4ae9d9-c2a0-4995-a27a-e3f0f0284db9), label version 2026-08-20; accessed 2026-11-19.) Based on known information, tretinoin is a retinoid (a vitamin A derivative) whose efficacy in acne and acute promyelocytic leukaemia is established, and mechanistically it may be applicable to inflammatory conditions through retinoic acid receptor (RAR) signalling.

One general hypothesis is that retinoid signalling influences immune balance (Th17/Treg regulation). This is not supported by any trial or publication for rheumatoid nodulosis. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top predictions are also joint or skeletal conditions with no supporting evidence. They include rheumatoid factor-positive polyarticular juvenile idiopathic arthritis, juvenile idiopathic arthritis, juvenile chronic polyarthritis, spondyloarthropathy susceptibility, osteoarthritis, pseudoachondroplasia and acromesomelic dysplasia. Several of these (especially in children) raise safety concerns, as retinoids are associated with teratogenicity and skeletal effects. The most biologically plausible prediction in the list is folliculitis decalvans (rank 10), because it resembles tretinoin's established dermatological actions. Even there, no evidence was retrieved.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for rheumatoid nodulosis.

(Two publications were retrieved for the lower-ranked osteoarthritis prediction. Neither supports tretinoin use: one concerns platelet-rich plasma injections and the other is an arsenic trioxide toxicity case report in acute promyelocytic leukaemia.)

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| F/13.12/106 | Retin A | cream | Valid |
| F/13.12/284 | Airol | cream | Valid (status not confirmed by SAHPRA) |
| F/13.12/285 | Airol | lotion | Valid (status not confirmed by SAHPRA) |
| 29/13.5/0353 | Retacnyl | cream | Valid |
| 29/26/0087 | Vesanoid | capsule | Valid |

Showing 5 of 10 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status could not be determined from the data compiled.

<!-- review:begin za-lic-20261105-tretinoin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are valid, single-ingredient entries and all are topical formulations. This matters because the predicted systemic or joint-related indications would likely require a different route than the topical products currently registered. Essential Medicines List (EML) status could not be determined from the data compiled." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-tretinoin-1 -->

---

<!-- review:begin za-lf-20261225-tretinoin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Tretinoin the data hold 10 registrations, of which 10 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | cream | 4 |
| Dosage form | gel | 3 |
| Dosage form | lotion | 1 |
| Dosage form | capsule | 1 |
| Dosage form | Gel | 1 |
| Pharmacological classification | 13.12 Others | 4 |
| Pharmacological classification | 13.5 Rubefacients | 1 |
| Pharmacological classification | 26. Cytostatic agents | 1 |
| Pharmacological classification | 12. Anthelmintics, bilharzia medicines, filaricides, etc. | 1 |
| Formulation | Combination product | 7 |
| Formulation | Single-ingredient product | 3 |
| Registration holder | MC Pharma (Pty) Ltd | 2 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Galderma Laboratories S.A. (Pty) Ltd | 1 |
| Registration holder | Pharmaco Distribution (Pty) Ltd | 1 |
| Registration holder | Viatris South Africa (Pty) Ltd | 1 |
| Registration holder | Other items: 1 | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 10 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-tretinoin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Differentiating agent (retinoid) used in acute promyelocytic leukaemia; not a conventional cytotoxic. Systemic use only |
| Myelosuppression Risk | Please refer to the Professional Information (PI) warnings and precautions |
| Emetogenicity Classification | Please refer to the Professional Information (PI) warnings and precautions |
| Monitoring Items | Please refer to the PI; typically FBC, liver function and lipids for systemic retinoids |
| Handling Protection | Please refer to the PI. Retinoids are teratogenic, so pregnancy precautions apply |

---

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these are graph associations, not label text): sunburn, anxiety and neurotic disorders, dysthymic disorder, psychotic and schizophrenia-spectrum disorders, kidney disease, liver disease, pancreatitis, gallbladder disease, congestive heart failure, adrenocortical insufficiency/Addison disease, Crohn disease and inflammatory bowel disease, atopic eczema/dermatitis, osteoporosis, diabetes mellitus and diabetic ketoacidosis, and mycosis fungoides and related cutaneous T-cell lymphomas.
- **Drug Interactions** (100 interactions recorded; main ones listed):
  - **Major:** doxycycline, tetracycline, minocycline, vitamin A
  - **Moderate:** aprepitant, clarithromycin, naltrexone
  - **Minor:** levofloxacin
  - Many others have unclassified severity (e.g. metformin, prednisone, omeprazole, morphine).
- **Paediatric and skeletal concerns:** systemic retinoids are associated with premature epiphyseal closure, hyperostosis and teratogenicity. This is relevant to the predicted juvenile arthritis and skeletal dysplasia indications.

The SAHPRA package insert warnings and contraindications were not available for this report. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests solely on a computational score, with no clinical trials, no relevant publications and no established mechanistic link to rheumatoid nodulosis. The registered South African products are mainly topical (one oral capsule, Vesanoid, is also registered), and the package insert safety data are missing, so the evidence is insufficient to proceed.

<!-- review:begin za-lic-20261124b-tretinoin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The registered South African products are topical only," Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-tretinoin-1 -->

**To proceed, the following is needed:**
- Download and review the SAHPRA package insert (warnings, contraindications and approved indications), which is a blocking gap
- Mechanism of action data (e.g. from DrugBank)
- A systematic literature search for retinoids in rheumatoid nodulosis and related inflammatory arthritis
- A route-of-administration assessment, since the registered products are mainly topical
- Review of the dermatological prediction (folliculitis decalvans) as a possibly more plausible alternative candidate
- Paediatric and reproductive safety review before considering any juvenile arthritis indication

<!-- review:begin za-lic-20261124b-tretinoin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "since the registered products are topical only" Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-tretinoin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are valid, single-ingredient entries and all are topical formulations. This matters because the predicted systemic o" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: tretinoin prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c4ae9d9-c2a0-4995-a27a-e3f0f0284db9) |
| 2026-11-24 | Corrected: "The registered South African products are topical only," | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "since the registered products are topical only" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 10 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

