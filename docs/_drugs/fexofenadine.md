---
layout: default
title: Fexofenadine
parent: Model Prediction Only (L5)
nav_order: 230
drugbank_id: DB00950
evidence_level: L5
indication_count: 1
monitor_inn: "Fexofenadine"
predicted_indications: ["rosacea conjunctivitis"]
last_modified_at: 2026-11-24
description: "Fexofenadine: predicted new indication rosacea conjunctivitis (evidence level L5). In South Africa: 40 SAHPRA registrations (36 valid)"
---

# Fexofenadine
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

## Fexofenadine: selective peripheral H1-receptor antagonist → rosacea conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Fexofenadine is a selective peripheral H1-receptor antagonist (antihistamine) that is marketed in South Africa as oral tablets and an oral suspension.
The TxGNN model predicts it may be relevant for **rosacea conjunctivitis**, but **no clinical trials and no publications** were found in the data compiled for this report to support this direction.

<!-- review:begin za-lic-20261124b-fexofenadine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "that is marketed in South Africa as an oral tablet." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-fexofenadine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 36 of 40) |
| Number of SAHPRA Registrations | 40 (valid: 36) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of fexofenadine as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618), CC BY-SA 3.0; accessed 2026-12-01.) Fexofenadine is known as a selective peripheral H1-receptor antagonist. A plausible link is attenuation of histamine-mediated inflammation of the ocular surface.

However, rosacea conjunctivitis is driven mainly by meibomian gland dysfunction, microbial or Demodex factors, and innate immune dysregulation. H1 blockade is therefore likely at best a minor adjunct, not a core treatment. The high TxGNN score (0.9985) probably reflects the model's proximity between this drug and related conjunctival conditions rather than independent evidence for this disease. The prediction should be treated as a hypothesis only.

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
| 32/5.7.1/0446 | Telfast | tablet | Valid |
| 32/5.7.1/0447 | Telfast | tablet | Valid |
| 41/5.7.1/0133 | Fexaway | tablet | Valid |
| 41/5.7.1/0134 | Fexaway | tablet | Valid |
| 41/5.7.1/0319 | Fastway | tablet | Valid |

Showing 5 of 40 registrations (valid registrations first).

<!-- licenses:end -->

The drug is available as oral tablets and an oral suspension.

<!-- review:begin za-lic-20261124-fexofenadine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The drug is available as an oral tablet. A single valid single-ingredient registration is recorded." Removed: it said there is a single valid single-ingredient registration, which did not match the SAHPRA registration data as of 2026-11-23. The Quick Overview and the table under South Africa Market Information show the current figures. Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124-fexofenadine-1 -->

---

## Safety Considerations

- **Drug Interactions** (100 interactions recorded; the main ones from the first 20 reviewed are listed):
  - **Moderate:** eliglustat, eluxadoline, rolapitant, and the antacids magnesium hydroxide, aluminium hydroxide, magaldrate and magnesium carbonate (antacids may reduce fexofenadine absorption, so dosing should be separated).
  - **Minor:** clarithromycin, miconazole, clotrimazole.
  - **Severity not classified:** calcitriol, doxycycline, cimetidine, levocarnitine, epinephrine, dolasetron, dicyclomine, chlorhexidine, famotidine, acetylsalicylic acid.

- **Conditions requiring caution (from the data compiled for this report, not label text):** hypertension, kidney disease, diabetes mellitus and diabetic ketoacidosis, benign prostatic hyperplasia, coronary artery disease and atherosclerosis, angle-closure glaucoma, and hyperthyroidism (including Graves disease). These are not confirmed by the SAHPRA label and must be verified against the Professional Information (PI).

The SAHPRA-approved PI warnings and contraindications were not available. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on model output (Evidence Level L5). No trial or publication directly studies fexofenadine in rosacea conjunctivitis, and the disease mechanism makes a major benefit from H1 blockade unlikely.

**To proceed, the following is needed:**
- A literature and trial registry search (including SANCTR and PACTR) specifically for antihistamines in rosacea-related ocular disease
- Detailed mechanism of action data
- The SAHPRA Professional Information (warnings and contraindications) for safety screening
- Assessment of route compatibility (oral tablets and suspension versus a possible ocular formulation)
- Specialist ophthalmology and dermatology input on the plausibility of use as an adjunct

<!-- review:begin za-lic-20261124b-fexofenadine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "(oral tablet versus a possible ocular formulation)" Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-fexofenadine-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "A single valid single-ingredient registration is recorded." | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "that is marketed in South Africa as an oral tablet." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "(oral tablet versus a possible ocular formulation)" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

