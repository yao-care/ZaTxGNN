---
layout: default
title: Zinc Gluconate
parent: Model Prediction Only (L5)
nav_order: 479
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Zinc gluconate"
predicted_indications: ["anemia of prematurity", "injury", "cell proliferation disorder", "perinatal disease", "florid cemento-osseous dysplasia", "segmental odontomaxillary dysplasia", "radiation or chemically induced disorder", "disease by subcellular system affected", "iatrogenic disease", "regional odontodysplasia"]
description: "Zinc Gluconate: predicted new indication Anemia of prematurity (evidence level L5). In South Africa: 2 SAHPRA registrations (1 valid)"
---

# Zinc Gluconate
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

## Zinc Gluconate: Anemia of prematurity
{: .text-alpha }

## One-Sentence Summary

Zinc gluconate is a zinc salt. Its original indications are ascorbic acid deficiency and scurvy.
The TxGNN model predicts it may be effective for **anemia of prematurity**, but **no clinical trials and no publications** currently support this specific prediction.
The evidence is therefore model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Anemia of prematurity |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 1 of 2) |
| Number of SAHPRA Registrations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zinc gluconate: "Zinc is an essential trace element. Zinc functions as a cofactor of various enzymes including DNA polymerases, RNA polymerases, alcohol dehydrogenase, and alkaline phosphatases. Zinc is a coordinator of protein structural folding, such as folding of “Zinc finger” motif that interacts with a variety of proteins, lipids, and nucleic acids." ([DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757), label version 2026-03-04; accessed 2026-11-19.) Based on known information, zinc gluconate is a zinc salt, and zinc is an essential trace element involved in many enzymatic pathways, including haem synthesis and erythropoiesis. This offers a plausible, but unproven, link to anaemia.

The relationship between the original indications (nutrient deficiency states) and anemia of prematurity is a loose nutritional one. Both involve micronutrient shortfalls, but the data compiled for this report do not show a direct mechanistic bridge.

There is also a safety tension. Zinc can antagonise copper absorption, and copper deficiency can itself cause anaemia. One case report in the compiled literature describes severe anaemia from chronic excess zinc gluconate intake. Any use in preterm infants would need careful weighing of this risk.

The other nine predictions for this drug also have very high TxGNN scores (between 0.9985 and 0.9989). Only the top-ranked prediction is evaluated in detail here. Several of the others are broad ontology categories or rare dental and jaw dysplasias, and they have little or no supporting evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered for anemia of prematurity.

## Literature Evidence

Currently no related literature available for anemia of prematurity.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 52/24/0031 | Nutryelt | infusion | Valid |
| G2667 (ACT 101/1965) | Gericomplex | capsule | Not on SAHPRA register; discontinued in MPR |

<!-- licenses:end -->

Essential Medicines List (EML) status could not be determined from the data compiled.

<!-- review:begin za-lic-20261105-zinc_gluconate-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are valid single-ingredient entries. Essential Medicines List (EML) status could not be determined from the data compiled." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-zinc_gluconate-1 -->

Note that the listing of Spiriva Respimat (an inhaler product) under zinc gluconate looks inconsistent and should be verified against the SAHPRA register before any reliance is placed on it.

<!-- review:begin za-lf-20261225-zinc_gluconate-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Zinc Gluconate the data hold 2 registrations, of which 1 are current and 1 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | infusion | 1 |
| Formulation | Combination product | 1 |
| Registration holder | Baxter Healthcare South Africa (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 1 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-zinc_gluconate-1 -->

## Safety Considerations

**Knowledge graph contraindication signals** (from drug-disease edges in the TxGNN knowledge graph, not from label text):
- Cardiovascular: hypertensive disorder, hypertension
- Autoimmune and inflammatory: rheumatoid arthritis, systemic lupus erythematosus (including paediatric), multiple sclerosis
- Allergic and respiratory: allergic rhinitis, vasomotor rhinitis, asthma
- Haematological and metabolic: blood coagulation disease, sickle cell anaemia, hereditary persistence of fetal haemoglobin, primary hyperoxaluria, hereditary haemochromatosis, haemosiderosis, iron metabolism disease, Wilson disease
- Other: diarrhoeal disease, HIV infectious disease, AIDS, leukaemia

**Drug interactions:** The interaction query returned 100 entries. The first 19 reviewed include:
- **Moderate:** alendronic acid, risedronic acid, ibandronate (bisphosphonates), tetracycline, baloxavir marboxil
- **Minor:** mainly immunosuppressants and biologics (for example abatacept, adalimumab, azathioprine, baricitinib) and corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone)

Moderate interactions with bisphosphonates, tetracycline and baloxavir are consistent with zinc chelation, so dosing separation is generally advisable.

**Additional safety signals from the compiled literature:**
- Intranasal zinc gluconate has been linked to anosmia (loss of smell) in humans and animals.
- Chronic excess zinc intake can cause copper-deficiency anaemia.

Please refer to the SAHPRA-approved Professional Information (PI) for label warnings and contraindications, which were not available in the data compiled. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for anemia of prematurity rests on a model score alone, with no registered trials or publications. The mechanistic link is plausible but unsupported, and the copper-antagonism risk is particularly relevant in preterm infants.

**To proceed, the following is needed:**
- Retrieve the SAHPRA package inserts to obtain approved indications, warnings and contraindications (a blocking gap for safety screening)
- Obtain detailed mechanism of action data
- Conduct a literature search for zinc supplementation in preterm infants, including copper status and haematological outcomes
- Verify the SAHPRA registration data, in particular the Spiriva entry
- Define the route and formulation required for neonatal use, as route compatibility has not been assessed
- Establish a safety monitoring plan (zinc and copper status, haemoglobin) before any clinical evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are valid single-ingredient entries" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757) |
| 2026-12-25 | Registration facts for South Africa (counted over 1 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

