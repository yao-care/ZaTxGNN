---
layout: default
title: Fluoxetine
parent: Model Prediction Only (L5)
nav_order: 236
drugbank_id: DB00472
evidence_level: L5
indication_count: 8
monitor_inn: "FLUOXETINE"
predicted_indications: ["paranoid personality disorder", "schizotypal personality disorder", "schizoid personality disorder", "histrionic personality disorder (disease)", "benign paroxysmal torticollis of infancy", "manic bipolar affective disorder", "phobic disorder", "Ohdo syndrome and variants"]
last_modified_at: 2026-11-24
description: "Fluoxetine: predicted new indication Paranoid personality disorder (evidence level L5). In South Africa: 26 SAHPRA registrations (19 valid)"
---

# Fluoxetine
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

## Fluoxetine: Paranoid personality disorder
{: .text-alpha }

## One-Sentence Summary

Fluoxetine is an SSRI that is already marketed in South Africa. The TxGNN model predicts it may be relevant for **paranoid personality disorder**, but **no clinical trials** and no fluoxetine-specific publications currently support this direction. The evidence is based on model prediction only.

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

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluoxetine: "Although the exact mechanism of PROZAC is unknown, it is presumed to be linked to its inhibition of CNS neuronal uptake of serotonin." ([DailyMed: Prozac (fluoxetine hydrochloride) prescribing information, Dista Products Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c88f33ed-6dfb-4c5e-bc01-d8e36dd97299), label version 2026-01-08; accessed 2026-11-19.) Fluoxetine belongs to the SSRI class, which increases serotonergic signalling. Mechanistically, this could help with anxiety, low mood or irritability that sometimes accompany cluster A personality disorders (paranoid, schizoid and schizotypal).

There is no evidence that fluoxetine acts on the core paranoid features, such as pervasive distrust and suspiciousness. The very high TxGNN score most likely reflects the disease's closeness to other psychiatric conditions in the model's network, not disease-specific data. The prediction should therefore be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29955451](https://pubmed.ncbi.nlm.nih.gov/29955451/) | 2016 | Review | The Mental Health Clinician | Reviews drug treatment of cluster A personality disorders, which include paranoid personality disorder. It is a general review and not a fluoxetine-specific efficacy study. |
| [36853245](https://pubmed.ncbi.nlm.nih.gov/36853245/) | 2023 | Review | JAMA | Review of borderline personality disorder. It covers a related but different personality disorder. |
| [12214786](https://pubmed.ncbi.nlm.nih.gov/12214786/) | 2002 | Review | Psychological Medicine | Personality disorder diagnoses were assessed in depressed outpatients before and after fluoxetine treatment. It looks at how diagnoses change with treatment of depression. |
| [12524634](https://pubmed.ncbi.nlm.nih.gov/12524634/) | 2003 | Cohort (within a randomised trial) | Comprehensive Psychiatry | Compared depressed patients with and without borderline or other personality disorders in a fluoxetine/nortriptyline trial. It does not address paranoid personality disorder specifically. |
| [17637578](https://pubmed.ncbi.nlm.nih.gov/17637578/) | 2000 | Cohort | CNS Spectrums | Social anxiety and premorbid personality disorders in patients with paranoid schizophrenia treated with clozapine. It is not about fluoxetine. |
| [21371699](https://pubmed.ncbi.nlm.nih.gov/21371699/) | 2011 | Cohort | Comprehensive Psychiatry | Compares childhood-, teenage- and adult-onset depression. Only indirectly related. |
| [26703328](https://pubmed.ncbi.nlm.nih.gov/26703328/) | 2016 | Case-based review | Journal of Developmental and Behavioral Pediatrics | Psychiatric diagnoses in polycystic ovarian syndrome. Not relevant to fluoxetine treatment of this disorder. |

None of these publications tests fluoxetine in paranoid personality disorder.

## South Africa Market Information

Fluoxetine is marketed in South Africa.

<!-- review:begin za-lic-20261105-fluoxetine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Fluoxetine is marketed in South Africa. Of the 3 single-ingredient registrations, 1 is valid and 2 are cancelled. The registered dosage form is oral capsule." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fluoxetine-1 -->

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

## Safety Considerations

Label-based warnings and contraindications are not available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

**Drug Interactions:** The interaction screening returned 100 recorded interactions. The following are classed as **Major**:
- Bupropion
- Lorcaserin
- Diethylpropion
- Dolasetron
- Palonosetron
- Eliglustat
- Cisapride

Many other interactions are classed as Moderate, for example aspirin, morphine, clarithromycin and several laxatives and antidiabetic agents. Review the full interaction list before any use.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction rests on a very high model score alone. There are no clinical trials and no publications testing fluoxetine in paranoid personality disorder, so the evidence level is L5.
- Any rationale is limited to treating accompanying anxiety or depressive symptoms, not the core paranoid features.

**To proceed, the following is needed:**
- Mechanism of action data for fluoxetine
- Controlled studies of fluoxetine in paranoid personality disorder, or at least well-designed studies of its use for comorbid symptoms in cluster A personality disorders
- The SAHPRA Professional Information (warnings, contraindications and approved indication text) for the valid registration
- An interaction-management plan, particularly for the Major interactions listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Of the 3 single-ingredient registrations, 1 is valid and 2 are cancelled. The registered dosage form is oral capsule" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Prozac (fluoxetine hydrochloride) prescribing information, Dista Products Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c88f33ed-6dfb-4c5e-bc01-d8e36dd97299) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

