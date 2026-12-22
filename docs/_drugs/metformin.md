---
layout: default
title: Metformin
parent: Model Prediction Only (L5)
nav_order: 316
drugbank_id: DB00331
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Metformin: predicted new indication Focal stiff limb syndrome (evidence level L5). Approved use: Type 2 diabetes mellitus"
monitor_inn: "METFORMIN"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
---

# Metformin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Metformin: From Type 2 Diabetes Mellitus to Focal Stiff Limb Syndrome
{: .text-alpha }

## One-Sentence Summary

Metformin is a widely used oral antidiabetic drug, originally indicated for **type 2 diabetes mellitus**.
The TxGNN model predicts it may be effective for **focal stiff limb syndrome** (score 0.9940),
but there are currently **0 clinical trials** and **0 publications** supporting this prediction. It is a model-only prediction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus |
| Predicted New Indication | Focal stiff limb syndrome |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 207 of 224; 7 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 224 (valid: 207, of which 7 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metformin: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574), label version 2026-09-21; accessed 2026-11-19.) Metformin is a biguanide whose efficacy in type 2 diabetes is well established. It is generally understood to act by reducing hepatic glucose production and improving insulin sensitivity, but this comes from general knowledge, not from the data compiled here.

Focal stiff limb syndrome is a rare condition within the stiff-person spectrum, thought to involve impaired GABAergic inhibition and, in many cases, autoimmune or neurological mechanisms. No plausible pathway from metformin's metabolic effects to this pathology can be established from the available evidence.

The related prediction, classic stiff person syndrome, received an identical score (0.9945). The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. This is a hypothesis about why the model made the prediction, not evidence of efficacy.

**Other predicted indications (all L5, Hold, no trials or literature):**

| Rank | Predicted Indication | TxGNN Score | Comment |
|------|------|------|------|
| 2 | Classic stiff person syndrome | 0.9945 | Possible link via shared diabetes/GAD autoimmunity; no therapeutic rationale |
| 3 | Opsismodysplasia | 0.9940 | Speculative link via insulin/PI3K signalling (INPPL1/SHIP2); benefit unlikely for a congenital structural disease |
| 4 | Thiamine-responsive dysfunction syndrome | 0.9940 | Defect is thiamine transport; standard treatment is thiamine supplementation |
| 5 | Drug-induced localized lipodystrophy | 0.9906 | Plausible insulin-sensitising rationale, but localized injection-related lipodystrophy is a different process |

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

Metformin is marketed in South Africa. The approved indication text was not available for these registrations. Essential Medicines List (EML) status was not available in the data compiled for this report. Five main registrations are shown below.

<!-- review:begin za-lic-20261105-metformin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Metformin is marketed in South Africa with 16 valid SAHPRA registrations (all single-entity records, none cancelled). The approved indication text was not available for these registrations." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-metformin-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/21.2/0046 | Metformin hcl 500 fc kiara (was sandoz m | tablet | Valid |
| 28/21.2/0047 | Metformin hcl 850 fc kiara (was sandoz m | tablet | Valid |
| 33/21.2/0204 | Mylan metformin | tablet | Valid |
| 33/21.2/0205 | Mylan metformin | tablet | Valid |
| 35/21.2/0093 | Metformin 500 Biotech | tablet | Valid |

Showing 5 of 224 registrations (valid registrations first).

<!-- licenses:end -->

The remaining registrations include fixed-dose combinations with other antidiabetic agents (for example Janumet, Synjardy, Xigduo XR and Amaryl Combi).

---

## Safety Considerations

- **Contraindications (TxGNN model output, not label text):** The TxGNN model (deep learning) links metformin to liver failure, liver disease, kidney disease, congestive heart failure, pancreatitis, gallbladder disease, pyoureter, adrenocortical insufficiency, thymus gland disease, and a range of pituitary deficiency and hypogonadotropic hypogonadism conditions. These links may reflect similarities the model learned between related diseases, not biological evidence, and should be verified against the approved label.
- **Drug Interactions:** 100 interactions were identified in total; the 20 reviewed include:
  - **Major:** Acetazolamide, ethanol
  - **Moderate:** Dolutegravir, abemaciclib, phenylephrine, ranitidine, formoterol, pseudoephedrine, ketorolac, nifedipine, epinephrine, ibuprofen, ethinylestradiol, hydrocortisone, salbutamol, hydrochlorothiazide, acetohexamide
  - **Minor:** Acarbose, topical hydrocortisone, topical alclometasone

SAHPRA-approved Professional Information (PI) warnings and contraindications were not available, so please consult the PI before any clinical consideration. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score, with no clinical trials, no literature and no supportable mechanistic link to focal stiff limb syndrome (Evidence Level L5). The high score may reflect similarities the model learned between related diseases, not biological evidence or a therapeutic effect.

**To proceed, the following is needed:**
- SAHPRA package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for metformin (for example from DrugBank)
- A systematic literature search for metformin in stiff-person spectrum disorders
- Preclinical or mechanistic evidence linking metformin to GABAergic or autoimmune pathways in this condition
- Review of the major interactions (acetazolamide, ethanol) and the listed contraindications for the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 16 valid SAHPRA registrations (all single-entity records, none cancelled)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

