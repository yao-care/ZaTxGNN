---
layout: default
title: Fluoxetine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 245
evidence_level: L5
indication_count: 8
drugbank_id: DB00472
monitor_inn: "Fluoxetine"
predicted_indications: ["paranoid personality disorder", "schizotypal personality disorder", "schizoid personality disorder", "histrionic personality disorder (disease)", "benign paroxysmal torticollis of infancy", "manic bipolar affective disorder", "phobic disorder", "Ohdo syndrome and variants"]
last_modified_at: 2026-12-22
description: "Fluoxetine Hydrochloride: predicted new indication Paranoid personality disorder (evidence level L5). In South Africa: 26 SAHPRA registrations (19 valid)"
---

# Fluoxetine Hydrochloride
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

## Fluoxetine Hydrochloride: Paranoid personality disorder
{: .text-alpha }

## One-Sentence Summary

Fluoxetine is a selective serotonin reuptake inhibitor (SSRI) that the TxGNN model predicts may be effective for **paranoid personality disorder**. The data compiled for this report include **no clinical trials** and no publication showing that fluoxetine works in this condition, so the prediction is currently unsupported by direct evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Paranoid personality disorder |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 19 of 26; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 26 (valid: 19, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluoxetine hydrochloride: "Although the exact mechanism of fluoxetine is unknown, it is presumed to be linked to its inhibition of CNS neuronal uptake of serotonin." ([DailyMed: fluoxetine prescribing information, Unit Dose Solutions, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6239d247-c1f6-0a6f-e063-6394a90a4b91), label version 2026-12-09; accessed 2026-12-21.) Fluoxetine belongs to the SSRI class, which increases serotonin signalling by blocking its reuptake. The data do not establish a specific serotonergic mechanism for paranoid personality disorder.

The case for the prediction rests mainly on neighbouring conditions. Paranoid personality disorder is one of the cluster A personality disorders, along with schizoid and schizotypal personality disorder. A 12-week open-label study in 22 patients with borderline or schizotypal personality disorder, or both, reported less self-injury and lower symptom checklist scores with fluoxetine ([PMID 1853957](https://pubmed.ncbi.nlm.nih.gov/1853957/)). It had no blinding, its authors called for controlled trials, and it did not study paranoid personality disorder.

The model score should therefore be read as a hypothesis to test. The top-ranked scores for several personality disorders are identical, so the score does not distinguish paranoid personality disorder from these related conditions.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of these publications reports a fluoxetine treatment result for paranoid personality disorder. They provide background or indirect information only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12524634](https://pubmed.ncbi.nlm.nih.gov/12524634/) | 2003 | Analysis of a randomised trial | Comprehensive Psychiatry | 183 depressed patients treated with fluoxetine or nortriptyline, including 30 with borderline and 53 with other personality disorders. The available abstract text does not give results for paranoid personality disorder. |
| [29955451](https://pubmed.ncbi.nlm.nih.gov/29955451/) | 2016 | Review | The Mental Health Clinician | Reviews drug treatment of cluster A personality disorders, including paranoid personality disorder. The available abstract text reports no fluoxetine findings. |
| [36853245](https://pubmed.ncbi.nlm.nih.gov/36853245/) | 2023 | Review | JAMA | Review of borderline personality disorder, a different condition. |
| [12214786](https://pubmed.ncbi.nlm.nih.gov/12214786/) | 2002 | Before-and-after treatment study | Psychological Medicine | Assessed the stability of personality disorder diagnoses in depressed outpatients treated with fluoxetine. The available abstract text gives no results. |

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 30/1.2/0024 | Lorien | capsule | Valid |
| 30/1.2/0356 | Fluoxetine Biotech 20 | capsule | Valid |
| 30/1.2/0503 | Prozac | tablet | Valid (status not confirmed by SAHPRA) |
| 31/1.2/0575 | A-Lennon Fluoxetine | capsule | Valid (status not confirmed by SAHPRA) |
| 31/1.2/0638 | Prohexal | capsule | Valid |

Showing 5 of 26 registrations (valid registrations first).

<!-- licenses:end -->

Fluoxetine is marketed in South Africa. Valid single-ingredient registrations include capsules, tablets and effervescent tablets for oral use.

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

One case report, identified by its title, describes transient psychosis with psychogenic polydipsia in a patient with schizotypal features who was taking fluoxetine ([PMID 9664779](https://pubmed.ncbi.nlm.nih.gov/9664779/)). A single case cannot establish causation, but psychiatric status should be monitored in any study of this patient group.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score, but there are no clinical trials and no demonstrated effect of fluoxetine in paranoid personality disorder. This does not justify off-label use for this condition.

**To proceed, the following is needed:**
- A targeted literature and trial registry search (including SANCTR and PACTR) for fluoxetine or other SSRIs in paranoid and other cluster A personality disorders
- Full-text review of the cluster A treatment review (PMID 29955451)
- Warnings and contraindications from the SAHPRA-approved PI, which are needed before any safety screening
- Detailed mechanism of action data and a plausible biological link to the condition
- A drug interaction assessment, as the search returned no interaction records and this does not show that there are none
- If the above are supportive, an exploratory controlled study with defined outcomes and psychiatric safety monitoring

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data were not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fluoxetine prescribing information, Unit Dose Solutions, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6239d247-c1f6-0a6f-e063-6394a90a4b91) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

