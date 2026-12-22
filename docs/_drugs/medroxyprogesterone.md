---
layout: default
title: Medroxyprogesterone
parent: Model Prediction Only (L5)
nav_order: 339
evidence_level: L5
indication_count: 6
drugbank_id: DB00603
monitor_inn: "Medroxyprogesterone acetate"
predicted_indications: ["breast fibrocystic disease", "benign mammary dysplasia", "renal hypoplasia, bilateral", "renal hypoplasia (disease)", "blunt duct adenosis of breast", "apocrine adenosis of breast"]
last_modified_at: 2026-12-22
description: "Medroxyprogesterone: predicted new indication Breast fibrocystic disease (evidence level L5). In South Africa: 21 SAHPRA registrations (16 valid)"
---

# Medroxyprogesterone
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

## Medroxyprogesterone: Breast fibrocystic disease
{: .text-alpha }

## One-Sentence Summary

Medroxyprogesterone is a synthetic progestin that is marketed in South Africa in oral and injectable forms.
The TxGNN model predicts it may be useful for **breast fibrocystic disease**, but **no clinical trials and no publications** were found for this exact term, so the prediction currently rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Breast fibrocystic disease |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 16 of 21) |
| Number of SAHPRA Registrations | 21 (valid: 16) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for medroxyprogesterone: "Depo-Provera CI (medroxyprogesterone acetate [MPA]) inhibits the secretion of gonadotropins which primarily prevents follicular maturation and ovulation and causes thickening of cervical mucus. These actions contribute to its contraceptive effect." ([DailyMed: Depo-Provera (medroxyprogesterone acetate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=199cf13e-0859-4a73-9b45-e700d0cd1049), label version 2026-08-25; accessed 2026-12-21.) Medroxyprogesterone is a progestin, and progestogens play a plausible biological role in hormone-responsive benign breast conditions, so a hormonal rationale can be proposed by analogy.

This link has not been verified. No trials or literature were retrieved for this exact term. Exogenous progestins are also associated with breast risk in some settings, so the direction of effect is uncertain: the drug could help, have no effect, or make the condition worse.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the main prediction.

A search for the closely related term "benign mammary dysplasia" (a near-synonym of fibrocystic breast disease) returned one clinical study, PMID [12841885](https://pubmed.ncbi.nlm.nih.gov/12841885/) (Climacteric, 2003). It compared five hormone replacement regimens in postmenopausal women with benign fibrocystic mastopathy. Its design and the role of medroxyprogesterone cannot be confirmed from the title and abstract available. It is indirect and does not establish efficacy or safety, so it does not change the evidence level.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 38/21.8.2/0188 | Mensera | tablet | Valid |
| 38/21.8.2/0189 | Mensera | tablet | Valid |
| 52/21.8.2/0991 | Mytricon | injection | Valid |
| G2988 | Provera | tablet | Valid |
| S/21.8.2/1 | Provera | tablet | Valid |

Showing 5 of 21 registrations (valid registrations first).

<!-- licenses:end -->

Medroxyprogesterone is marketed in South Africa. The records carry no approved-indication text. Marketed products include oral tablets (e.g. Provera, Mensera) and injectable or pre-filled syringe products (e.g. Mytricon, Sayana, Triclogyn). Licences for combination products do not describe the approval of the single ingredient.

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

One drug-specific point from the data: exogenous progestins are linked to breast risk in some settings, which matters when considering use in a breast condition.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no trials and no direct literature for this disease, which places it at evidence level L5. The direction of effect is uncertain, so it should not move forward on the model score alone.

**To proceed, the following is needed:**
- A systematic literature search for medroxyprogesterone in fibrocystic breast disease and related benign proliferative lesions
- Mechanism of action data for the drug
- SAHPRA Professional Information warnings and contraindications, including breast-related safety
- A review of the Climacteric 2003 study (PMID 12841885) to establish which regimens were used and what was found
- Clarification of whether the related predictions (benign mammary dysplasia, blunt duct adenosis, apocrine adenosis) represent independent signals or a shared model inference

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Depo-Provera (medroxyprogesterone acetate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=199cf13e-0859-4a73-9b45-e700d0cd1049) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

