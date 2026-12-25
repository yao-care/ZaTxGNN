---
layout: default
title: Soybean Oil
parent: Model Prediction Only (L5)
nav_order: 426
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
description: "Soybean Oil: predicted new indication amenorrhea (disease) (evidence level L5). Approved use: Not stated in the SAHPRA registration data (the product is a parenter…"
monitor_inn: "Soybean oil"
predicted_indications: ["amenorrhea (disease)"]
---

# Soybean Oil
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

## Soybean Oil: From Parenteral Nutrition to amenorrhea (disease) (Prediction Only)
{: .text-alpha }

## One-Sentence Summary

Soybean oil is a lipid emulsion used in parenteral nutrition, supplying energy and essential fatty acids such as linoleic acid. The TxGNN model predicts it may be effective for **amenorrhoea**, but there are **no clinical trials and no publications** supporting this prediction. The top-ranked prediction rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the SAHPRA registration data (the product is a parenteral nutrition lipid emulsion) |
| Predicted New Indication | Amenorrhoea |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 2 of 2) |
| Number of SAHPRA Registrations | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for soybean oil: "Nutrilipid 20% administered intravenously provides biologically utilizable source of calories and essential fatty acids. Fatty acids serve as an important substrate for energy production. The most common mechanism of action for energy production derived from fatty acid metabolism is beta oxidation." ([DailyMed: Nutrilipid I.V. Fat Emulsion (soybean oil) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=193290b1-a0a1-4054-a22a-de5c9e7a8b73), label version 2026-07-10; accessed 2026-11-19.) Based on known information, soybean oil is a parenteral nutrition lipid emulsion and a dietary source of linoleic acid and phytosterols. Its established role is nutritional support, not treatment of a specific disease.

No plausible, evidence-supported link to the hypothalamic-pituitary-ovarian axis, which governs menstruation, was identified in the data compiled for this report. The high TxGNN score (0.9961) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No literature was found for amenorrhoea. The only prediction with any publications is oesophageal disease (rank 4), shown here for context. None of these studies tests soybean oil as a treatment for oesophageal disease.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10024108](https://pubmed.ncbi.nlm.nih.gov/10024108/) | 1999 | Clinical study | Annals of Surgery | Perioperative soybean oil emulsion and EPA, and their effect on stress response and immune function after oesophageal cancer surgery |
| [22457418](https://pubmed.ncbi.nlm.nih.gov/22457418/) | 2013 | Clinical/ex vivo study | JPEN | Slow infusion of soybean oil emulsion and its effect on plasma cytokines and T-cell proliferation after oesophagectomy |
| [9646301](https://pubmed.ncbi.nlm.nih.gov/9646301/) | 1998 | Review | Nutrition | n-3 versus n-6 polyunsaturated fatty acids in critical illness, including patients with oesophageal cancer |
| [27716366](https://pubmed.ncbi.nlm.nih.gov/27716366/) | 2016 | Preclinical (rat) | Lipids in Health and Disease | Effect of n-3/n-6 PUFAs on acute reflux oesophagitis |
| [17868414](https://pubmed.ncbi.nlm.nih.gov/17868414/) | 2007 | Preclinical (rat) | Cancer Science | High animal-fat intake altered bile-acid composition and promoted Barrett's oesophagus and adenocarcinoma in a rat reflux model |
| [31795982](https://pubmed.ncbi.nlm.nih.gov/31795982/) | 2019 | Case report | BMC Pulmonary Medicine | Exogenous lipoid pneumonia associated with avocado/soybean unsaponifiables (an adverse event, not a benefit) |
| [105637](https://pubmed.ncbi.nlm.nih.gov/105637/) | 1979 | Clinical report | Am J Hosp Pharm | Essential fatty acid deficiency during fat-free parenteral nutrition (not relevant to the predicted indication) |

The n-6-rich profile of soybean oil may be pro-inflammatory, so the direction of any effect in oesophageal disease is uncertain.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 49/25/0065 | Nutriflex Omega Specialized | infusion | Valid |
| 49/25/0066 | Nutriflex Omega Plus | infusion | Valid |

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status could not be confirmed from the data compiled for this report.

---

<!-- review:begin za-lf-20261225-soybean_oil-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Soybean Oil the data hold 2 registrations, of which 2 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | infusion | 2 |
| Pharmacological classification | Not Indicated | 2 |
| Formulation | Combination product | 2 |
| Registration holder | B. Braun Integrated Pharmaceutical Plant | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 2 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-soybean_oil-1 -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

No drug-drug interaction records were found in the data compiled for this report, and no contraindication edges were identified in the knowledge graph.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or publications for amenorrhoea, and no plausible mechanism was identified. The evidence level is L5, and the safety information needed for screening is missing.

**To proceed, the following is needed:**
- The SAHPRA package insert (warnings, contraindications and approved indication), which is a blocking gap for safety screening
- Mechanism of action data from DrugBank
- A mechanistic rationale linking soybean oil or its fatty acids to menstrual function, with supporting preclinical or clinical studies
- Confirmation of route compatibility, since the only registered product is an intravenous infusion
- Reassessment of other predictions only if a credible mechanism emerges. Oesophageal disease (L4, indirect evidence only) would need human trials showing a therapeutic benefit.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nutrilipid I.V. Fat Emulsion (soybean oil) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=193290b1-a0a1-4054-a22a-de5c9e7a8b73) |
| 2026-12-25 | Registration facts for South Africa (counted over 2 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

