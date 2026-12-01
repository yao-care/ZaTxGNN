---
layout: default
title: Norelgestromin
parent: Model Prediction Only (L5)
nav_order: 347
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
description: "Norelgestromin: predicted new indication Amenorrhoea (evidence level L5). Approved use: Not stated in the registration data compiled for this report (the pro…"
monitor_inn: "NORELGESTROMIN"
predicted_indications: ["amenorrhea (disease)"]
---

# Norelgestromin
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

## Norelgestromin: From Contraception to Amenorrhoea
{: .text-alpha }

## One-Sentence Summary

Norelgestromin is a progestin delivered through a transdermal contraceptive patch (Evra) for hormonal contraception.
The TxGNN model predicts it may be effective for **amenorrhoea**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so this is a model prediction only.

<!-- review:begin za-lic-20261201s-norelgestromin-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Norelgestromin is a progestin delivered through a transdermal contraceptive patch (Evra), registered in South Africa for hormonal contraception use." Removed fixed licence counts or status (review 2026-12-01): they change with the weekly SAHPRA registration data. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData).

<!-- review:end za-lic-20261201s-norelgestromin-2 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the registration data compiled for this report (the product is a contraceptive patch) |
| Predicted New Indication | Amenorrhoea |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 1 of 1) |
| Number of SAHPRA Registrations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for norelgestromin and ethinyl estradiol (a combination product containing norelgestromin): "NGMN is the active progestin largely responsible for the progestational activity that occurs in women following application of norelgestromin and ethinyl estradiol transdermal system." ([DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02), label version 2026-04-16; accessed 2026-11-19.) Based on known information, norelgestromin is the active progestin metabolite of norgestimate and is delivered in a transdermal patch together with ethinyl estradiol. As a progestin, it acts on progesterone receptors and suppresses the hypothalamic-pituitary-ovarian axis.

Progestins are used in some amenorrhoea settings, for example to induce withdrawal bleeding or to provide cycle control and endometrial protection in hormone-deficient states. A mechanistic rationale is therefore plausible.

However, the direction of effect is ambiguous. Hormonal contraceptives can themselves suppress menses or cause amenorrhoea, so the drug could help in some settings and cause the problem in others. The very high TxGNN score is a computational prediction only, with no supporting trial or publication in the data compiled for this report. Clinical interpretation is needed before this is treated as a genuine repurposing candidate.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 36/18.7/0491 | Evra | patch | Valid |

<!-- licenses:end -->

Essential Medicines List (EML) inclusion status could not be determined from the data compiled for this report.

## Safety Considerations

- **Contraindication signals from the knowledge graph (not label text):** The TxGNN knowledge graph links norelgestromin to contraindications in the following areas:
  - Cardiovascular and metabolic: hypertension, coronary artery disease, thrombophlebitis, hyperlipidaemia (including familial), hypertriglyceridaemia, diabetes mellitus, diabetic ketoacidosis, hyperglycaemia
  - Hepatic, renal and biliary: liver disease, gallbladder disease, kidney disease, pyoureter
  - Neurological and psychiatric: epilepsy, migraine (including with aura), anxiety disorder, neurotic disorder, dysthymic disorder
  - Metabolic and autoimmune: porphyria (inherited porphyria, porphyrin metabolism disease), systemic lupus erythematosus (including paediatric), asthma (intrinsic and allergic)
  - Other: female breast carcinoma, functional visual loss
- **Drug Interactions:** One interaction was identified: **Sugammadex** (Major, DDInter).

These signals must be confirmed against the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5), with no clinical trials or publications. The direction of effect is also unclear, since hormonal contraceptives can cause amenorrhoea. The SAHPRA package insert safety data has not been obtained, which blocks safety screening.

**To proceed, the following is needed:**
- SAHPRA Professional Information (warnings, contraindications and approved indication text)
- Mechanism of action data (e.g. from DrugBank)
- Systematic literature and trial searches for progestin or contraceptive use in primary and secondary amenorrhoea, clarifying whether the drug treats or causes amenorrhoea
- Assessment of route and formulation suitability, based on the dosage forms in the table under South Africa Market Information
- Review of the knowledge-graph contraindications (cardiovascular, thromboembolic, hepatic, migraine) against the intended patient population

<!-- review:begin za-lic-20261201s-norelgestromin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Assessment of route and formulation suitability, since only a transdermal patch is registered" Removed fixed licence counts or status (review 2026-12-01): they change with the weekly SAHPRA registration data. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData).

<!-- review:end za-lic-20261201s-norelgestromin-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02) |
| 2026-12-01 | “…since only a transdermal patch is registered” → based on the dosage forms in the table | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData) |
| 2026-12-01 | “…(Evra), registered in South Africa…” → status statement removed | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

