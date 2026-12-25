---
layout: default
title: Zinc Chloride
parent: Model Prediction Only (L5)
nav_order: 478
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "ZINC CHLORIDE"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "Sjogren syndrome", "dry eye syndrome"]
description: "Zinc Chloride: predicted new indication Severe nonproliferative diabetic retinopathy (evidence level L5). In South Africa: 5 SAHPRA registrations (4 valid)"
---

# Zinc Chloride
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

## Zinc Chloride: Severe nonproliferative diabetic retinopathy
{: .text-alpha }

## One-Sentence Summary

Zinc chloride is a zinc source marketed in South Africa mainly in parenteral nutrition and trace-element products. The TxGNN model predicts it may be useful for **severe nonproliferative diabetic retinopathy**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Severe nonproliferative diabetic retinopathy |
| TxGNN Prediction Score | 0.9934 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 4 of 5; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 5 (valid: 4, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

Two other predictions were also generated, both at L5 and Hold: **Sjogren syndrome** (0.9918) and **dry eye syndrome** (0.9918).

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zinc chloride: "Zinc is an essential trace element. Zinc functions as a cofactor of various enzymes including DNA polymerases, RNA polymerases, alcohol dehydrogenase, and alkaline phosphatases. Zinc is a coordinator of protein structural folding, such as folding of “Zinc finger” motif that interacts with a variety of proteins, lipids, and nucleic acids." ([DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757), label version 2026-03-04; accessed 2026-11-19.) Based on known biology, zinc is a cofactor for many enzymes, including copper/zinc superoxide dismutase, and may influence oxidative stress and inflammation, both of which are implicated in diabetic retinopathy. This link is plausible but unverified.

There are important caveats. Zinc chloride's usual exposure profile (systemic nutritional use, or topical use as an astringent) differs from ocular delivery. No evidence in the data compiled for this report supports retinal efficacy or safety. Any intravitreal or systemic use for this purpose would require extensive safety assessment.

The other two predictions are hypothesis-level only:
- **Sjogren syndrome:** zinc is involved in immune regulation and epithelial/mucosal integrity, which may relate to autoimmune exocrine gland dysfunction.
- **Dry eye syndrome:** zinc supports ocular surface epithelial repair and has anti-inflammatory and antioxidant properties. This indication is closely related to Sjogren syndrome, which may explain the correlated scores. Zinc chloride is an astringent and potential irritant, so ocular tolerability would need to be established first.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

Approved indication text was not available for any of them.

<!-- review:begin za-lic-20261105-zinc_chloride-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Six registrations are on record. Approved indication text was not available for any of them." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-zinc_chloride-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/24/0462 | Peditrace 10ml pdp100010 | infusion | Valid |
| 49/24/0996 | Addaven | infusion | Valid |
| H2062 (ACT 101) | Filibon | capsule | Valid (status not confirmed by SAHPRA) |
| B0035 | Synacthen 0,25 | tablet | Valid |
| 34/16.4/0294 | Tartar Control Listerine Antiseptic | solution | Cancelled |

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status could not be determined from the data compiled for this report. Available dosage forms span injectable, infusion, TPN and oral routes; none is an ophthalmic formulation.

<!-- review:begin za-lf-20261225-zinc_chloride-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Zinc Chloride the data hold 5 registrations, of which 4 are current and 1 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | infusion | 2 |
| Dosage form | capsule | 1 |
| Dosage form | tablet | 1 |
| Pharmacological classification | 24. Mineral substitutes, electrolytes | 1 |
| Pharmacological classification | Not Indicated | 1 |
| Pharmacological classification | A 2110, TROPHIC HORMONES | 1 |
| Formulation | Combination product | 4 |
| Registration holder | Fresenius Kabi South Africa (Pty) Ltd | 2 |
| Registration holder | Novartis South Africa (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 4 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-zinc_chloride-1 -->

## Safety Considerations

**Contraindications (from knowledge-graph drug-disease contraindication links, not label text):** methemoglobinemia, sulfhemoglobinemia, G6PD deficiency, glycogen storage disease, cystinuria, galactosemia, pyruvate dehydrogenase E3 deficiency, methemoglobin reductase deficiency, Wilson disease, iron metabolism disease and hereditary haemochromatosis. These come from a computational knowledge graph and should be verified against the approved label.

**Drug Interactions:** 76 interactions were identified. Those listed in the compiled data include:
- **Moderate:** tetracycline, minocycline and levofloxacin (zinc commonly reduces absorption of these agents when given orally; separating doses is typically advised).
- **Minor:** corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisone, prednisolone) and various immunosuppressants/biologics (e.g. abatacept, adalimumab, azathioprine, baricitinib).

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predictions rest solely on a computational score, with no clinical trials or literature, no mechanism of action data, and no SAHPRA label safety information. Zinc chloride's available formulations are not designed for ocular use, and its irritant properties raise tolerability concerns.

**To proceed, the following is needed:**
- SAHPRA package insert warnings and contraindications (a blocking gap that prevents safety screening)
- Mechanism of action data (e.g. from DrugBank)
- Literature review and trial registry searches, including SANCTR and PACTR, for zinc in diabetic retinopathy, Sjogren syndrome and dry eye
- Preclinical ocular safety and tolerability data before any consideration of ophthalmic or intravitreal use
- Confirmation of the approved indications and EML status of the registered products

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Six registrations are on record" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757) |
| 2026-12-25 | Registration facts for South Africa (counted over 4 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

