---
layout: default
title: Donepezil
parent: Model Prediction Only (L5)
nav_order: 195
drugbank_id: DB00843
evidence_level: L5
indication_count: 8
monitor_inn: "Donepezil"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "benign shuddering attacks", "extrapyramidal and movement disease", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "lingual-facial-buccal dyskinesia"]
last_modified_at: 2026-11-20
description: "Donepezil: predicted new indication Psychogenic movement disorders (evidence level L5). In South Africa: 42 SAHPRA registrations (37 valid)"
---

# Donepezil
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Donepezil: Cholinesterase inhibitor → psychogenic movement disorders
{: .text-alpha }

## One-Sentence Summary

Donepezil is a cholinesterase inhibitor that is marketed in South Africa. The TxGNN model predicts it may be useful for **psychogenic movement disorders**, with a score of 0.9923. **No clinical trials and no publications** directly support this prediction, so it rests on the model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Psychogenic movement disorders |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 37 of 42; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 42 (valid: 37, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for donepezil: "Current theories on the pathogenesis of the cognitive signs and symptoms of Alzheimer’s disease attribute some of them to a deficiency of cholinergic neurotransmission. Donepezil hydrochloride is postulated to exert its therapeutic effect by enhancing cholinergic function." ([DailyMed: Aricept (donepezil hydrochloride) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e451e1-e4d7-4439-a675-c5457ba20975), label version 2021-12-30; accessed 2026-11-19.) Donepezil is a cholinesterase inhibitor, and cholinergic modulation of the basal ganglia is plausible in some movement disorders.

For this specific prediction, that rationale is weak. Functional (psychogenic) movement disorders have no established link to cholinergic pathophysiology. The only support is the high model score, and no studies were identified to back it.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 32/5.3/0315 | Aricept | tablet | Valid |
| 32/5.3/0316 | Aricept | tablet | Valid |
| 41/5.3/0836 | Ariknow 10 | Fct | Valid |
| 41/5.3/0837 | Ran Donepezil 5 | tablet | Valid |
| 41/5.3/0838 | Ran Donepezil 10 | tablet | Valid |

Showing 5 of 42 registrations (valid registrations first).

<!-- licenses:end -->

This is a single-ingredient product with a valid registration. Essential Medicines List status is not available in the data compiled for this report.

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the screening. Examples from the first 20 listed:
  - **Major**: Bupropion.
  - **Moderate**: anticholinergic or antispasmodic agents (atropine, hyoscyamine, glycopyrronium, clidinium, dicyclomine), the H2 blockers famotidine, ranitidine and cimetidine, as well as dexamethasone, metronidazole, loperamide, dolasetron, picosulfuric acid and polyethylene glycol.
  - **Minor**: aprepitant, acetylsalicylic acid, lorcaserin, clarithromycin.
- **Conditions requiring caution** (recorded as contraindication relations, not taken from label text): epilepsy, asthma, bladder neck obstruction, active peptic ulcer disease, sick sinus syndrome, atrioventricular block.

Label warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available. Please consult the PI, and report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no trials or publications, and there is no recognised mechanistic link between cholinesterase inhibition and functional movement disorders. Donepezil can also cause or worsen movement symptoms.

**To proceed, the following is needed:**
- Any clinical or mechanistic study that directly addresses psychogenic movement disorders
- The SAHPRA Professional Information, with its warnings and contraindications
- Mechanism of action data for donepezil
- A safety assessment for the target population, including the movement-related adverse effects of cholinesterase inhibitors

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aricept (donepezil hydrochloride) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e451e1-e4d7-4439-a675-c5457ba20975) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

