---
layout: default
title: Tramadol Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 525
evidence_level: L5
indication_count: 9
drugbank_id: DB00193
monitor_inn: "Tramadol"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "juvenile idiopathic arthritis", "juvenile arthritis due to defect in LACC1", "rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis"]
last_modified_at: 2026-12-22
description: "Tramadol Hydrochloride: predicted new indication Acromesomelic dysplasia, Hunter-Thompson type (evidence level L5). In South Africa: 82 SAHPRA registrations (75 valid)"
---

# Tramadol Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Tramadol Hydrochloride: Acromesomelic dysplasia, Hunter-Thompson type
{: .text-alpha }

## One-Sentence Summary

Tramadol hydrochloride is a centrally acting opioid analgesic that is widely marketed in South Africa.
The TxGNN model predicts it may be relevant to **acromesomelic dysplasia, Hunter-Thompson type**, with a very high score of 0.9999.
**No clinical trials and no publications** were found for this prediction, so the evidence is at model-prediction level only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acromesomelic dysplasia, Hunter-Thompson type |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 75 of 82; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 82 (valid: 75, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tramadol hydrochloride: "Tramadol Hydrochloride Extended-Release Capsules contain tramadol, an opioid agonist, and an inhibitor of reuptake of norepinephrine and serotonin. Although its mode of action is not completely understood, from animal tests, at least two complementary mechanisms appear applicable: binding of parent and M1 metabolite to mu-opioid receptors and weak inhibition of reuptake of norepinephrine and serotonin." ([DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9), label version 2026-01-23; accessed 2026-12-21.) Tramadol is generally described as a mu-opioid receptor agonist that also inhibits serotonin and noradrenaline reuptake.

Acromesomelic dysplasia, Hunter-Thompson type, is a genetic skeletal dysplasia caused by loss-of-function variants in *CDMP1/GDF5*, which disrupt skeletal development. We found **no credible mechanistic link** between tramadol and this condition. At most, tramadol could provide symptomatic pain relief. It has no disease-modifying rationale.

The high TxGNN score is a model output only. No trial or published study in the data compiled supports it, so it should not be read as clinical support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 31/2.9/0646 | Tramal sr | Srt | Valid |
| 31/2.9/0647 | Tramal sr | Srt | Valid |
| 32/2.9/0652 | Tramahexal | capsule | Valid |
| 37/2.9/0532 | Dolotram | capsule | Valid |
| 37/2.9/0596 | Domadol | capsule | Valid |

Showing 5 of 82 registrations (valid registrations first).

<!-- licenses:end -->

Tramadol hydrochloride is currently marketed in South Africa. Valid SAHPRA registrations exist for single-ingredient products in several dosage forms, including capsules, tablets, sustained-release tablets and injectables. Marketing authorisation for these products does not extend to the predicted indication, and none of the licence records supply approved-indication text for this prediction.

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

## Other Listed Predictions

The model also lists the following predictions. All have a TxGNN score of at least 0.9990, no trials or publications, and evidence level L5. Each has the same limited rationale: tramadol might at most relieve pain and has no disease-modifying role.

| Predicted Disease | TxGNN Score | Evidence Level |
|------|------|------|
| brachyolmia-amelogenesis imperfecta syndrome | 0.9999 | L5 |
| myosclerosis | 0.9999 | L5 |
| brachyolmia | 0.9999 | L5 |
| pseudoachondroplasia | 0.9998 | L5 |
| juvenile idiopathic arthritis | 0.9992 | L5 |
| juvenile arthritis due to defect in LACC1 | 0.9992 | L5 |
| rheumatoid nodulosis | 0.9992 | L5 |
| rheumatoid factor-positive polyarticular juvenile idiopathic arthritis | 0.9990 | L5 |

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no trials or publications, and no plausible disease-modifying mechanism. Tramadol could at most offer symptomatic analgesia, which does not justify a repurposing programme for this condition.

**To proceed, the following is needed:**
- Any clinical or preclinical study directly addressing this disease
- A plausible mechanistic rationale linking tramadol to the pathophysiology of the condition
- Mechanism-of-action data for tramadol in the compiled dataset
- SAHPRA Professional Information (PI) warnings and contraindications, to complete safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

