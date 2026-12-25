---
layout: default
title: Bacitracin
parent: Model Prediction Only (L5)
nav_order: 58
evidence_level: L5
indication_count: 10
monitor_inn: "bacitracin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "infective urethral stricture", "post-infectious syndrome", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy"]
last_modified_at: 2026-11-24
description: "Bacitracin: predicted new indication punctate epithelial keratoconjunctivitis (evidence level L5). In South Africa: 11 SAHPRA registrations (4 valid)"
---

# Bacitracin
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

## Bacitracin: Topical polypeptide antibiotic → punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Bacitracin is a polypeptide antibiotic that acts against Gram-positive bacteria and is registered in South Africa in combination topical products (a powder, ointments and a tulle).
The TxGNN model predicts it may be useful for **punctate epithelial keratoconjunctivitis**, but **no clinical trials and no publications** directly support this prediction at present.

<!-- review:begin za-lic-20261124b-bacitracin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "and is registered in South Africa as a powder." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-bacitracin-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 4 of 11) |
| Number of SAHPRA Registrations | 11 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of bacitracin as: C55-isoprenyl pyrophosphate inhibitor ([ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558), CC BY-SA 3.0; accessed 2026-11-19.) Bacitracin is a polypeptide antibiotic generally understood to act against Gram-positive bacteria, and it is used topically for superficial bacterial infections. Mechanistically it could be relevant to this condition only where a bacterial component is present.

Punctate epithelial keratoconjunctivitis is frequently viral or non-infectious in origin. An antibacterial agent would not be expected to treat those causes. The very high TxGNN score most likely reflects the closeness of this disease to other eye-surface conditions linked to the drug in the model's training data, rather than any demonstrated benefit. No trials or publications were compiled to test the prediction.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for this predicted indication.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| G2370 | Cicatrin Powder 15G | powder | Valid |
| G2375 | Polysporin Ointment | Not recorded | Valid |
| G2404 | Neobacrin Antibiotic Ointment | Not recorded | Valid |
| G2411 | Neobacrin Tulle | Not recorded | Valid |
| G2377 | Nebacetin Ointment | Not recorded | Cancelled |

Showing 5 of 11 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report do not show whether this product is on the Essential Medicines List.

<!-- review:begin za-lic-20261105-bacitracin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The data compiled for this report do not show whether this product is on the Essential Medicines List. The registration is a single-ingredient product and is currently valid." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-bacitracin-1 -->

<!-- review:begin za-lf-20261225-bacitracin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Bacitracin the data hold 11 registrations, of which 4 are current and 7 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | powder | 1 |
| Pharmacological classification | A 200106, TOPICAL ANTIBIOTICS | 4 |
| Formulation | Combination product | 4 |
| Registration holder | WARNER-LAMBERT SA (PTY) LTD | 2 |
| Registration holder | GlaxoSmithKline South Africa (Pty) Limited | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 4 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-bacitracin-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 84 interacting drugs. Those flagged as Major include:
  - Kanamycin, neomycin and streptomycin (aminoglycosides)
  - Deferasirox
  - Iodinated contrast agents (diatrizoate, iodipamide, iodixanol, iohexol)

  Many others are rated Moderate (for example mesalazine, sulfasalazine, vancomycin and exenatide). These ratings mainly concern systemic exposure and should be weighed against the minimal absorption expected with topical use.

For warnings and contraindications, please refer to the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no supporting trials or publications (evidence level L5). The predicted condition is often viral or non-infectious, so an antibacterial mechanism is unlikely to help.

**To proceed, the following is needed:**
- Clinical or laboratory studies that directly examine bacitracin in punctate epithelial keratoconjunctivitis, including how often a bacterial cause is present
- Detailed mechanism of action data
- The SAHPRA Professional Information, to confirm warnings, contraindications and the approved indication
- A review of ocular safety for the topical powder formulation and route suitability

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "The registration is a single-ingredient product and is currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558) |
| 2026-11-24 | Corrected: "and is registered in South Africa as a powder." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 4 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

