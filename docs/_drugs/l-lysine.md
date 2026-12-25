---
layout: default
title: L-Lysine
parent: Model Prediction Only (L5)
nav_order: 283
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "L-Lysine"
predicted_indications: ["gastroparesis (disease)", "congenital prothrombin deficiency", "obsolete vitamin D deficiency"]
description: "L-Lysine: predicted new indication Gastroparesis (disease) (evidence level L5). In South Africa: 40 SAHPRA registrations (23 valid)"
---

# L-Lysine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## L-Lysine: Gastroparesis (disease)
{: .text-alpha }

## One-Sentence Summary

L-Lysine is an essential amino acid. In South Africa it is registered as a component of parenteral nutrition and infusion products, and no approved indication text is available.
The TxGNN model predicts it may be effective for **gastroparesis**, but there are **0 clinical trials** and only **1 publication**, a preclinical stem-cell study that does not evaluate L-Lysine, so this prediction is based on the model alone.

<!-- review:begin za-lic-20261105-l-lysine-2 -->

> **Review correction (2026-11-05)**: Originally stated: "In South Africa it is registered only as a component of parenteral nutrition and infusion products, and no approved indication text is available." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-l-lysine-2 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Gastroparesis (disease) |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 23 of 40; 5 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 40 (valid: 23, of which 5 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. L-Lysine is an essential amino acid and a component of parenteral nutrition and infusion products. Its original indication could not be determined from the data compiled for this report.

No credible mechanistic link between L-Lysine and gastroparesis was identified. The only retrieved paper (PMID 29414870) concerns delivery of mesenchymal stem cells from gelatin-alginate hydrogels to the stomach lumen. It does not study L-Lysine. The high score (0.9977) comes from the TxGNN model (deep learning) and is therefore a computational prediction only. It may reflect similarities the model learned between related diseases, not biological evidence.

The other top-ranked predictions are also unsupported or only weakly supported:
- **Congenital prothrombin deficiency, hypophosphatemic rickets, dyspepsia, familial visceral myopathy and postgastrectomy syndrome:** no trials or literature. The link to congenital prothrombin deficiency is purely speculative (lysine-analog antifibrinolytics act on a different mechanism).
- **Obsolete vitamin D deficiency:** the ontology term is deprecated, so the prediction may map to a duplicate node.
- None tests L-Lysine as a treatment.
- This is a safety signal against this use.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29414870](https://pubmed.ncbi.nlm.nih.gov/29414870/) | 2018 | Preclinical/Biomaterial study | Bioengineering (Basel) | Delivery of mesenchymal stem cells from gelatin-alginate hydrogels to the stomach lumen as a possible gastroparesis therapy. L-Lysine was not evaluated. |

---

<!-- review:begin za-lt-20261225-l-lysine-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which L-Lysine is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01845610](https://clinicaltrials.gov/study/NCT01845610) | Randomized Controlled Trial in South Africa Comparing the Efficacy of Complementary Food Products on Child Growth | N/A | Completed | 750 | Jouberton area of the greater Matlosana Municipality | 2013-09 – 2016-12-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-l-lysine-1 -->

## South Africa Market Information

No approved indication text is available for any of them. The Essential Medicines List (EML) status of these products could not be determined from the data compiled for this report.

<!-- review:begin za-lic-20261105-l-lysine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All five registrations are valid single-ingredient licences. No approved indication text is available for any of them." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-l-lysine-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 37/25.2/0501 | Oliclinomel N4-550E 2500ml 3bfoh1r79sa | infusion | Valid (status not confirmed by SAHPRA) |
| 37/25.2/0503 | Oliclinomel N6 900E 2000ml 3blog1r79sa | infusion | Valid (status not confirmed by SAHPRA) |
| 37/25.2/0504 | Oliclinomel N7 1000E 2000ml 3bgog1r79sa | infusion | Valid (status not confirmed by SAHPRA) |
| 41/25/0756 | Nutriflex lipid plus 2500ml | Tpn | Valid |
| 41/25/0757 | Nutriflex lipid peri 2500ml | Tpn | Valid |

Showing 5 of 40 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-l-lysine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For L-Lysine the data hold 40 registrations, of which 23 are current and 17 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | infusion | 10 |
| Dosage form | Tpn | 4 |
| Dosage form | solution | 4 |
| Dosage form | Inf | 1 |
| Dosage form | of solution | 1 |
| Pharmacological classification | Not Indicated | 7 |
| Pharmacological classification | 25. Special foods | 5 |
| Pharmacological classification | 23. Amino-acids | 4 |
| Formulation | Combination product | 23 |
| Registration holder | Fresenius Kabi South Africa (Pty) Ltd | 8 |
| Registration holder | B Braun Medical (Pty) Ltd | 5 |
| Registration holder | Baxter Healthcare South Africa (Pty) Ltd | 3 |
| Registration holder | B. Braun Integrated Pharmaceutical Plant | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 23 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-l-lysine-1 -->

## Safety Considerations

Package insert warnings and contraindications could not be retrieved. No drug-drug interaction records were found.

- **Contraindication signals from the knowledge graph (not label text):** the TxGNN knowledge graph links L-Lysine to the following conditions, which should be treated as signals to verify, not confirmed contraindications:
  - **Renal and urinary:** kidney disease, chronic kidney disease, chronic renal failure syndrome, end stage renal failure, nephrolithiasis (including the SLC26A1-related susceptibility form), nephrocalcinosis, acute urate nephropathy, pyoureter
  - **Calcium and phosphorus:** hypercalcemia, humoral hypercalcemia of malignancy, sarcoidosis, phosphorus metabolism disease
  - **Cardiac:** heart disease, cardiovascular disease, digitalis poisoning, ventricular fibrillation
  - **Metabolic:** phenylketonuria, disorder of phenylalanine metabolism
- **Renal signal in the literature:** one case report (PMID 31876733) describes a transient proximal tubulopathy after amino acid perfusion in peptide receptor radionuclide therapy.

Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction rests on a model score alone (Evidence Level L5). There are no clinical trials, the only retrieved paper does not evaluate L-Lysine, and no mechanistic link to gastroparesis was found.
- The safety data are incomplete. The package insert could not be retrieved.

**To proceed, the following is needed:**
- SAHPRA package insert warnings and contraindications (a blocking data gap)
- The original approved indication and mechanism of action from SAHPRA and DrugBank
- Any preclinical or clinical evidence that L-Lysine affects gastric motility or gastroparesis
- A review of whether the registered products (which are combination parenteral nutrition or infusion products) could even be used for this purpose

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All five registrations are valid single-ingredient licences" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "only" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 23 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

