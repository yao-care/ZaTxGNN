---
layout: default
title: Duloxetine
parent: Model Prediction Only (L5)
nav_order: 207
drugbank_id: DB00476
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Duloxetine: predicted new indication Benign paroxysmal torticollis of infancy (evidence level L5). Approved use: Major depressive disorder (also anxiety disorder, fibromyalgia…"
monitor_inn: "DULOXETINE"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "obsessive-compulsive disorder", "paranoid personality disorder", "histrionic personality disorder (disease)", "schizotypal personality disorder", "schizoid personality disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type"]
---

# Duloxetine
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

## Duloxetine: From Major Depressive Disorder to Benign Paroxysmal Torticollis of Infancy
{: .text-alpha }

## One-Sentence Summary

Duloxetine is an antidepressant (a serotonin-norepinephrine reuptake inhibitor, SNRI) used for depression, anxiety disorders, fibromyalgia and related pain or urinary conditions.
The TxGNN model predicts it may be effective for **benign paroxysmal torticollis of infancy**, but **no clinical trials and no publications** currently support this direction. The score is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Major depressive disorder (also anxiety disorder, fibromyalgia, myofascial pain syndrome, female stress incontinence) |
| Predicted New Indication | Benign paroxysmal torticollis of infancy |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 29 of 36; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 36 (valid: 29, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

The original indications are not taken from the SAHPRA records compiled for this report, because they contain no approved indication text.

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for duloxetine: "Although the exact mechanisms of the antidepressant, central pain inhibitory and anxiolytic actions of duloxetine in humans are unknown, these actions are believed to be related to its potentiation of serotonergic and noradrenergic activity in the CNS." ([DailyMed: Duloxetine Delayed-Release (duloxetine hydrochloride) prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00628e5e-4c5b-2573-e063-6294a90a0e3b), label version 2026-08-20; accessed 2026-11-19.) Duloxetine belongs to the SNRI class, and its efficacy in depression and anxiety is established. However, no mechanistic route to benign paroxysmal torticollis of infancy is evident.

This condition is an episodic disorder of infancy, often linked to variants in the *CACNA1A* calcium channel gene. It is unrelated to depression or pain in any established way, and no plausible duloxetine mechanism has been identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Safety in this age group is also a serious concern. Duloxetine carries a boxed warning for suicidality in young patients, and it has no established paediatric use in infants.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 41/1.2/1029 | Cymgen | capsule | Valid |
| 41/1.2/1030 | Cymgen | capsule | Valid |
| 44/1.2/0114 | Yelate | capsule | Valid |
| 44/1.2/0115 | Yelate | capsule | Valid |
| 44/1.2/0116 | Drl duloxetine | capsule | Valid |

Showing 5 of 36 registrations (valid registrations first).

<!-- licenses:end -->

No Essential Medicines List (EML) information was available.

<!-- review:begin za-lic-20261105-duloxetine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient products, and none are cancelled. No Essential Medicines List (EML) information was available." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-duloxetine-1 -->

## Safety Considerations

- **Boxed warning (class warning):** Antidepressants carry a boxed warning for increased suicidality in children, adolescents and young adults. This is highly relevant to any infant or paediatric use.
- **Contraindications and risk conditions (knowledge graph, not label text):** The knowledge graph links duloxetine to these conditions:
  - Cardiovascular and autonomic: hypertension, orthostatic hypotension, postural orthostatic tachycardia syndrome, multiple system atrophy.
  - Neurological and psychiatric: epilepsy, bipolar disorder and major affective disorder, serotonin syndrome, neuroleptic malignant syndrome, substance abuse/dependence.
  - Liver and gallbladder: liver disease, cirrhosis, fatty liver disease, hepatitis, gallbladder disease.
  - Other: angle-closure glaucoma, blood coagulation disease, hyperglycaemia, syndrome of inappropriate ADH secretion (including nephrogenic).
- **Drug interactions:** 100 interactions were recorded. The **Major** ones in the data reviewed are:
  - bupropion
  - lorcaserin
  - diethylpropion
  - dolasetron
  - dexfenfluramine

  **Moderate** interactions include:
  - acetylsalicylic acid (bleeding risk)
  - morphine
  - epinephrine
  - cimetidine
  - dronabinol
  - diphenoxylate and difenoxin
  - the bowel-preparation products picosulfuric acid and polyethylene glycol

  Interactions with the acid-suppressant drugs famotidine, ranitidine, rabeprazole and dexlansoprazole, and with the antacids aluminium hydroxide and calcium carbonate, are Minor.

Label warnings and contraindications from the SAHPRA Professional Information (PI) were not retrieved. Please refer to the SAHPRA-approved PI for full safety information. Report adverse drug reactions to SAHPRA.

## Other Predicted Indications Worth Noting

The top-ranked prediction has no supporting evidence, but two lower-ranked predictions do:

| Predicted Indication | Evidence Level | Supporting Evidence |
|------|------|------|
| Obsessive-compulsive disorder | L2 | A double-blind augmentation trial in resistant OCD ([PMID 27811556](https://pubmed.ncbi.nlm.nih.gov/27811556/)), an open-label study ([PMID 25637377](https://pubmed.ncbi.nlm.nih.gov/25637377/)), and a small completed Phase 4 trial ([NCT00464698](https://clinicaltrials.gov/study/NCT00464698), n=20). All are small, and there is no Phase 3 RCT. |
| Agoraphobia | L5 | Open-label and small clinical reports in panic disorder ([PMID 19228176](https://pubmed.ncbi.nlm.nih.gov/19228176/), [PMID 24294001](https://pubmed.ncbi.nlm.nih.gov/24294001/)). Nothing is specific to agoraphobia. |

Both are classed as research questions. The remaining predictions (personality disorders, Ohdo syndrome and variants, ligneous conjunctivitis) have no trials or literature and no supported mechanism.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no trials, no literature and no plausible mechanism. The target population is infants, for whom duloxetine has no established use and a boxed suicidality warning applies.

**To proceed, the following is needed:**
- Detailed mechanism of action data (MOA) and a testable biological hypothesis linking duloxetine to the condition
- The SAHPRA Professional Information (PI) warnings and contraindications
- Any preclinical or case-level evidence in this condition
- A paediatric safety assessment before any further consideration
- Consider prioritising the OCD prediction (L2), which has the most supporting evidence among the predictions reviewed

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient products, and none are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Duloxetine Delayed-Release (duloxetine hydrochloride) prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00628e5e-4c5b-2573-e063-6294a90a0e3b) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

