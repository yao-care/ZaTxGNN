---
layout: default
title: Clindamycin
parent: Model Prediction Only (L5)
nav_order: 130
drugbank_id: DB01190
evidence_level: L5
indication_count: 6
monitor_inn: "Clindamycin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "neurotrophic keratopathy", "epidemic keratoconjunctivitis", "postmenopausal atrophic vaginitis"]
last_modified_at: 2026-12-15
description: "Clindamycin: predicted new indication punctate epithelial keratoconjunctivitis (evidence level L5). In South Africa: 25 SAHPRA registrations (20 valid)"
---

# Clindamycin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Clindamycin: lincosamide antibiotic (bacterial 50S ribosomal protein synthesis inhibitor) → punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Clindamycin is a lincosamide antibiotic that blocks protein synthesis in bacteria.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 20 of 25) |
| Number of SAHPRA Registrations | 25 (valid: 20) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for clindamycin: "Clindamycin inhibits bacterial protein synthesis by binding to the 23S RNA of the 50S subunit of the ribosome. Clindamycin is bacteriostatic." ([DailyMed: Cleocin Hydrochloride (clindamycin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df9a2a41-b132-4f43-8940-b2d773b1369a), label version 2026-09-16; accessed 2026-11-19.) Clindamycin belongs to the lincosamide class of antibiotics, which inhibit bacterial protein synthesis by binding to the 50S ribosomal subunit. In principle, this could act on bacterial infections of the ocular surface.

The link is weak, however. Punctate epithelial keratoconjunctivitis is often viral or non-infectious, so an antibacterial rationale does not clearly apply. Neither systemic nor topical ocular use of clindamycin is an established practice. The very high score of 0.9997 is a model-based prediction and is not backed by any study of this disease.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/20.1.1/0292 | Dalacin vc | Vcr | Valid |
| 32/20.1.1/0038 | Clindahexal | capsule | Valid |
| 48/20.1.1/0806 | Clindamycin Actor | capsule | Valid |
| 52/20.1.1/0028 | Cezlin | capsule | Valid |
| 52/20.1.1/0029 | Klidar 150 Mg | capsule | Valid |

Showing 5 of 25 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status is not recorded in the data compiled for this report.

<!-- review:begin za-lic-20261105-clindamycin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All five registrations are currently valid. Essential Medicines List (EML) status is not recorded in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-clindamycin-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction database lists 100 interacting drugs. Those rated Moderate include balsalazide, clarithromycin, picosulfuric acid, attapulgite and kaolin. Other entries, such as amphotericin B, amoxicillin, doxycycline, metformin, omeprazole and vancomycin, have an unspecified severity level.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications, so it stays at evidence level L5. The antibacterial mechanism does not clearly match a condition that is often viral or non-infectious.

**To proceed, the following is needed:**
- Studies that directly examine clindamycin in punctate epithelial keratoconjunctivitis, including its causes and whether an antibacterial approach fits
- Detailed mechanism of action data
- Review of SAHPRA Professional Information for warnings and contraindications, including suitability for ocular use
- Evidence on ocular formulations and routes of administration, because no ocular formulation is among the local registrations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All five registrations are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cleocin Hydrochloride (clindamycin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df9a2a41-b132-4f43-8940-b2d773b1369a) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

