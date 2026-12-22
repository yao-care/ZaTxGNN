---
layout: default
title: Clindamycin Phosphate
parent: Model Prediction Only (L5)
nav_order: 128
evidence_level: L5
indication_count: 6
drugbank_id: DB01190
monitor_inn: "Clindamycin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "neurotrophic keratopathy", "epidemic keratoconjunctivitis", "postmenopausal atrophic vaginitis"]
last_modified_at: 2026-12-22
description: "Clindamycin Phosphate: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). In South Africa: 25 SAHPRA registrations (20 valid)"
---

# Clindamycin Phosphate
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

## Clindamycin Phosphate: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

---

## One-Sentence Summary

Clindamycin phosphate is a lincosamide antibiotic prodrug, rapidly hydrolysed in vivo to clindamycin, and widely used for bacterial infections including acne vulgaris, bacterial vaginosis, and serious anaerobic infections.
This evaluation **cannot advance to a full repurposing analysis** until the identified gaps are remediated.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | Not determinable (no predictions present) |
| South Africa Market Status | Marketed (valid licences: 20 of 25) |
| Number of SAHPRA Registrations | 25 (valid: 20) |
| Recommended Decision | **Hold** |

---

## Why is This Prediction Reasonable?

No TxGNN predictions are present in this Evidence Pack, so a mechanism-based repurposing rationale for a specific new indication cannot be evaluated at this stage.

What is known about the drug itself: clindamycin phosphate is the phosphate ester prodrug of clindamycin. After administration — whether intravenous, intramuscular, or topical — it is rapidly dephosphorylated to the active moiety clindamycin. Clindamycin binds to the 50S ribosomal subunit of susceptible bacteria, blocking translocation and inhibiting peptide bond formation. This mechanism is effective against Gram-positive cocci, anaerobes, and certain protozoa (e.g., *Plasmodium falciparum* in combination regimens).

Beyond direct antibacterial activity, clindamycin has documented anti-inflammatory effects that have been explored in inflammatory dermatological conditions. Some early-phase research has also investigated its potential in protozoan infections and, mechanistically, in oncology-adjacent contexts — however, without TxGNN model output in the current pack, no specific repurposing target can be assessed or recommended.

In practice, clindamycin-containing products (capsules, injectables, topical gels/solutions) are widely registered and used in South Africa. Direct verification against the SAHPRA Product Register is strongly recommended before drawing regulatory conclusions.

---

## Clinical Trial Evidence

Currently no related clinical trials are registered in this Evidence Pack.

---

## Literature Evidence

Currently no related literature is available in this Evidence Pack.

<!-- review:begin za-lic-20261105-clindamycin_phosphate-3 -->

> **Review correction (2026-11-05)**: Originally stated: "No SAHPRA-registered products were returned for Clindamycin Phosphate in the current Evidence Pack. See the note above regarding likely data retrieval issues." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-clindamycin_phosphate-3 -->

---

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

See the note above regarding likely data retrieval issues.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA via the MedSafety online portal.

Key safety domains to verify when the PI is retrieved include:
- **Antibiotic-associated colitis / *Clostridioides difficile*-associated diarrhoea** — a class-level concern for all lincosamides
- **Hypersensitivity reactions** — cross-reactivity with lincomycin
- **Neuromuscular blockade potentiation** — relevant in surgical and ICU settings
- **Pregnancy and lactation cautions**

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack contains no TxGNN repurposing predictions, no mechanism of action data, no SAHPRA regulatory records, and no safety information — all of which are prerequisites for a meaningful repurposing evaluation. Proceeding without these inputs would produce conclusions with no evidentiary basis.

**To proceed, the following is needed:**

- [ ] **TxGNN model run** — resubmit with a confirmed DrugBank ID so that `predicted_indications` can be populated
- [ ] **DrugBank ID resolution** — `drugbank_id` is currently null; confirm whether the correct entry is DB00268 (clindamycin) or a separate phosphate-specific record
- [ ] **MOA data retrieval** — query DrugBank API once the DrugBank ID is confirmed (Data Gap DG002)
- [ ] **SAHPRA Product Register verification** — manually search [SAHPRA Product Search](https://www.sahpra.org.za/) for "clindamycin" and "clindamycin phosphate" to obtain accurate registration numbers and approved indications
- [ ] **Professional Information (PI) retrieval** — download and parse the SAHPRA-approved PI PDF to populate warnings and contraindications (Data Gap DG001, severity: Blocking)
- [ ] **DDI data** — once DrugBank ID is confirmed, requery the DrugBank interaction database

---

*This report is generated for research reference purposes only and does not constitute medical advice. Drug repurposing candidates require prospective clinical validation before therapeutic application. All predictions and analyses must be interpreted by qualified healthcare professionals.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "no SAHPRA registration records" | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "**Note on SAHPRA registrations:** The Evidence Pack records zero SAHPRA registrations. The zero-registration finding most likely reflects a " | No longer present after the report was regenerated (2026-12-22: 本頁依新證據包重產，原句已不在頁面; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "No SAHPRA-registered products were returned for Clindamycin Phosphate in the current Evidence Pack. See the note above regarding likely data" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

