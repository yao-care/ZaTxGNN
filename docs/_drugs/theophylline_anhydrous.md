---
layout: default
title: Theophylline Anhydrous
parent: Model Prediction Only (L5)
nav_order: 513
evidence_level: L5
indication_count: 6
drugbank_id: DB00277
monitor_inn: "Theophylline"
predicted_indications: ["thrombotic disease", "nasal cavity disease", "laryngotracheitis", "tracheal disease", "pharyngitis", "acute laryngopharyngitis"]
last_modified_at: 2026-12-22
description: "Theophylline Anhydrous: predicted new indication Thrombotic disease (evidence level L5). In South Africa: 38 SAHPRA registrations (22 valid)"
---

# Theophylline Anhydrous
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

## Theophylline Anhydrous: Thrombotic disease
{: .text-alpha }

## One-Sentence Summary

Theophylline anhydrous is a methylxanthine bronchodilator that is marketed in South Africa in single-ingredient and combination products.
The TxGNN model predicts it may be relevant for **thrombotic disease**, but the data compiled for this report contain **0 clinical trials** and **no publication that shows an antithrombotic effect of theophylline**.
This prediction rests on a computational score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombotic disease |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 22 of 38; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 38 (valid: 22, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for theophylline anhydrous: "Theophylline has two distinct actions in the airways of patients with reversible obstruction: smooth muscle relaxation (i.e., bronchodilation) and suppression of the response of the airways to stimuli (i.e., non-bronchodilator prophylactic effects)." ([DailyMed: Theo-24 (theophylline anhydrous) prescribing information, ENDO USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7a108fa0-c230-475f-be93-6f864b98a410), label version 2024-07-08; accessed 2026-12-21.) From general pharmacology, theophylline is a nonselective phosphodiesterase (PDE) inhibitor and an adenosine receptor antagonist. PDE inhibition raises cyclic AMP (cAMP) in platelets, which could in theory reduce platelet aggregation.

This argument is weak. Adenosine A2A receptor antagonism could oppose the cAMP effect, because adenosine normally dampens platelet activation. The retrieved literature does not show any clinical antithrombotic effect of theophylline.

The very high score is therefore a model output and not a sign of clinical support. Much of the retrieved literature only mentions theophylline as a laboratory reagent in blood-sample preparation, or concerns other drugs (ticlopidine, milrinone) and unrelated conditions.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No retrieved paper directly studies theophylline as a treatment for thrombotic disease. The papers below are the closest in topic, and all are indirect.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2780453](https://pubmed.ncbi.nlm.nih.gov/2780453/) | 1989 | Case report | Postgraduate Medical Journal | Fatal theophylline toxicity in a patient with acute pulmonary artery thrombosis; acute right heart failure prolonged the drug's half-life. This concerns toxicity, not benefit. |
| [8981060](https://pubmed.ncbi.nlm.nih.gov/8981060/) | 1996 | Laboratory study | General Pharmacology | Milrinone, another PDE inhibitor, reduced human platelet aggregation and interacted with adenosine. It does not test theophylline. |
| [6771102](https://pubmed.ncbi.nlm.nih.gov/6771102/) | 1980 | Review | CRC Critical Reviews in Biochemistry | Prostacyclin raises platelet cAMP and opposes aggregation. This is background on the pathway only. |
| [8055680](https://pubmed.ncbi.nlm.nih.gov/8055680/) | 1994 | Review | Clinical Pharmacokinetics | Pharmacokinetics of ticlopidine, an antiplatelet drug. It does not involve theophylline. |
| [749930](https://pubmed.ncbi.nlm.nih.gov/749930/) | 1978 | Methods study | British Journal of Haematology | Theophylline is used as a component of the anticoagulant in a platelet factor 4 assay. It is a laboratory reagent, not a treatment. |
| [32824700](https://pubmed.ncbi.nlm.nih.gov/32824700/) | 2020 | Methods study | Cells | Effect of anticoagulation and sample processing on blood microRNA measurement. Not a treatment study. |

---

## South Africa Market Information

Theophylline anhydrous has 38 SAHPRA registrations in the data compiled for this report. Of these, 9 are valid single-ingredient licences, 13 are valid combination products, 16 are cancelled and 1 has an unconfirmed status. None of the records carries approved indication text.

The licences below are single-ingredient products with a valid status.

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 33/10.2/0416 | Theophylline 200 Gdc | tablet | Valid |
| 33/10.2/0417 | Theophylline 300 Gdc | tablet | Valid |
| G1027 | Norstan-ted | tablet | Valid |
| G1028 | Norstan-ted | tablet | Valid |
| K/10.2/311 | Euphyllin retard | Srt | Valid (status not confirmed by SAHPRA) |

Showing 5 of 38 registrations (valid registrations first).

<!-- licenses:end -->

Further valid single-ingredient registrations include Nuelin 125 mg (H/10.2/296) and Kiara Health products (X/10.2/53, X/10.2/54). Euphyllin Retard (K/10.2/311) is listed as valid, but its status is unconfirmed.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

One point from the retrieved literature is relevant. A 1989 case report (PMID 2780453) describes theophylline toxicity that was precipitated by acute pulmonary artery thrombosis with right heart failure, which impaired the drug's metabolism. Theophylline has a narrow therapeutic range, so serum level monitoring is relevant in any setting where clearance may change.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has the highest score among the listed candidates but no supporting clinical or direct experimental evidence, so the evidence level is L5. The mechanism is also ambiguous, because adenosine antagonism could counteract the platelet effect of PDE inhibition. Established antithrombotic drugs already cover this area.

**To proceed, the following is needed:**
- Laboratory data on theophylline's effect on platelet aggregation and thrombosis models, including the adenosine antagonism question
- Any observational data on thrombotic outcomes in patients taking theophylline
- Confirmed mechanism of action data
- Safety information from the SAHPRA Professional Information (warnings and contraindications), which is currently missing from the compiled data

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data are not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Theo-24 (theophylline anhydrous) prescribing information, ENDO USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7a108fa0-c230-475f-be93-6f864b98a410) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

