---
layout: default
title: Ethinylestradiol
parent: Model Prediction Only (L5)
nav_order: 218
evidence_level: L5
indication_count: 1
monitor_inn: "ETHINYLESTRADIOL"
predicted_indications: ["zinc, elevated plasma"]
last_modified_at: 2026-12-01
description: "Ethinylestradiol: predicted new indication Elevated plasma zinc (zinc, elevated plasma) (evidence level L5). In South Africa: 75 SAHPRA registrations (60 valid)"
---

# Ethinylestradiol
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

## Ethinylestradiol: Estrogen receptor agonist → zinc, elevated plasma
{: .text-alpha }

## One-Sentence Summary

Ethinylestradiol is a synthetic estrogen widely used in hormonal products, and it is registered in South Africa.
The TxGNN model predicts it may be relevant to **elevated plasma zinc**, with a prediction score of **0.9963**.
There are **no clinical trials and no publications** in the data compiled for this report that support this prediction.

<!-- review:begin za-lic-20261106-ethinylestradiol-2 -->

> **Review correction (2026-11-06)**: Originally stated: "Ethinylestradiol is a synthetic estrogen widely used in hormonal products, and it is registered in South Africa in 20 single-ingredient products." Removed: it described the products as single-ingredient or combination products in a way that did not match the SAHPRA registration data as of 2026-11-06. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261106-ethinylestradiol-2 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Elevated plasma zinc (zinc, elevated plasma) |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 60 of 75) |
| Number of SAHPRA Registrations | 75 (valid: 60) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for norgestimate and ethinyl estradiol (a combination product containing ethinylestradiol): "While the combination of ethinyl estradiol and norgestimate increases sex hormone-binding globulin (SHBG) and decreases free testosterone, the relationship between these changes and a decrease in the severity of facial acne in otherwise healthy women with this skin condition has not been established." ([DailyMed: Tri-Sprintec (norgestimate and ethinyl estradiol) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f8b9aad-f31f-4cda-861d-c08a977fc923), label version 2026-10-12; accessed 2026-12-01.) Ethinylestradiol is a synthetic estrogen, and no mechanistic link to elevated plasma zinc is established by the supplied data.

One possible indirect explanation, based on general background knowledge and not on the supplied data, is that estrogen exposure can change circulating trace-element levels such as zinc and copper. This may happen through changes in binding proteins such as albumin and ceruloplasmin. This would describe a change in a laboratory measurement, not a therapeutic effect.

Elevated plasma zinc is mainly a biochemical finding, not a disease with an established treatment goal. The direction of any effect is also uncertain, because the prediction may reflect an association or an adverse effect and not a benefit. The repurposing rationale is therefore unclear, and the prediction rests only on the model score.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

The drug is marketed in South Africa. The registration records carry no approved-indication text. Inclusion on the Essential Medicines List was not assessed in the data compiled for this report.

<!-- review:begin za-lic-20261105-ethinylestradiol-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The drug is marketed in South Africa, with 20 valid single-ingredient registrations and no cancelled ones. The registration records carry no approved-indication text." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ethinylestradiol-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 50/21.8.2/0590 | Contrezin | tablet | Valid |
| N/18.8/0040 | Triphasil | tablet | Valid |
| 29/21.8.2/0685 | Minerva | tablet | Valid |
| 31/18.8/0462 | Melodene | tablet | Valid |
| 33/18.8/0364 | Mirelle | tablet | Valid |

Showing 5 of 75 registrations (valid registrations first).

<!-- licenses:end -->

Other registered products include Loette 28, Dyolafem, Tricilest, Minerva, Triodene Ed, Contrez, Novynette, Oralcon, Ruby, Ginette, Nordiol, Mercilon, Evra (patch), Trigestrel and Menoflush. Available dosage forms include tablets, a patch, and other forms.

---

## Safety Considerations

- **Contraindications recorded as disease relations (not label text):** hypertension and hypertensive disorders, epilepsy, anxiety and neurotic disorders, dysthymic disorder, porphyria, kidney disease, liver disease, gallbladder disease, hyperglycaemia, diabetes mellitus and diabetic ketoacidosis, congestive heart failure, hypercalcaemia, adrenocortical insufficiency (Addison disease), hypothyroidism, systemic lupus erythematosus, asthma, and benign prostatic hyperplasia. These must be checked against the SAHPRA-approved Professional Information (PI).
- **Drug Interactions:** 100 interactions were found. Most of those listed are Moderate. The main ones include:
  - Antidiabetic agents: acarbose, acetohexamide, albiglutide, alogliptin, chlorpropamide, dulaglutide, empagliflozin, glimepiride, glipizide, glyburide
  - Corticosteroids: betamethasone, budesonide, dexamethasone
  - Antibiotics: doxycycline, amoxicillin, clarithromycin
  - Others: chenodeoxycholic acid, eliglustat (Moderate); ascorbic acid and cimetidine (Minor)

The warnings and contraindications from the SAHPRA package insert have not been retrieved. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a high model score (0.9963). No clinical trials or publications address elevated plasma zinc, so the evidence level is L5. The clinical meaning and direction of effect are unclear.

**To proceed, the following is needed:**
- Evidence that links ethinylestradiol to plasma zinc, and whether the effect is beneficial or adverse
- A clear clinical rationale for treating elevated plasma zinc
- Mechanism of action data
- Warnings and contraindications from the SAHPRA package insert
- Evidence on route and formulation suitability for the proposed use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 20 valid single-ingredient registrations and no cancelled ones" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-06 | Removed: "in 20 single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tri-Sprintec (norgestimate and ethinyl estradiol) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f8b9aad-f31f-4cda-861d-c08a977fc923) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

