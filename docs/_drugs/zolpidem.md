---
layout: default
title: Zolpidem
parent: Model Prediction Only (L5)
nav_order: 482
drugbank_id: DB00425
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Zolpidem"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
description: "Zolpidem: predicted new indication Benign paroxysmal torticollis of infancy (evidence level L5). In South Africa: 32 SAHPRA registrations (28 valid)"
---

# Zolpidem
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Zolpidem: Benign paroxysmal torticollis of infancy
{: .text-alpha }

## One-Sentence Summary

Zolpidem is a sedative-hypnotic originally used to treat insomnia.
Note that this is essentially the drug's existing, approved use rather than true repurposing. The data compiled for this report also assessed nine other predicted indications, and none of them has solid supporting evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Benign paroxysmal torticollis of infancy |
| TxGNN Prediction Score | 0.9926 |
| Evidence Level | L5 per the data compiled for this report (based on guidelines, systematic reviews and meta-analyses, plus two completed Phase 3 zolpidem MR insomnia trials; no trial is listed directly under this indication) |
| South Africa Market Status | Marketed (valid licences: 28 of 32; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 32 (valid: 28, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zolpidem: "Zolpidem is a GABA A receptor positive modulator presumed to exert its therapeutic effects in the short-term treatment of insomnia through binding to the benzodiazepine site of α1 subunit containing GABA A receptors, increasing the frequency of chloride channel opening resulting in the inhibition of neuronal excitation." ([DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97), label version 2025-02-07; accessed 2026-11-19.) From the literature compiled for this report, zolpidem is a non-benzodiazepine "Z-drug" that acts as a positive allosteric modulator of GABA-A receptors, binding preferentially to the alpha-1 subunit. This promotes sleep onset.

The predicted indication, a sleep disorder involving difficulty initiating and maintaining sleep, is essentially the same condition as insomnia, the drug's original indication. The prediction is therefore mechanistically coherent, but it is **on-label use, not new repurposing**.

Zolpidem's alpha-1 selectivity also explains why the other predicted indications (for example anxiety, agoraphobia, alcohol withdrawal and seizure-related conditions) are weakly supported. In those conditions zolpidem has little anxiolytic or anticonvulsant activity, and its dependence and sedation risks argue against use.

---

## Clinical Trial Evidence

No clinical trials are listed directly under the top-ranked indication. They are insomnia trials rather than bipolar trials, so they support the on-label insomnia use.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00374777](https://clinicaltrials.gov/study/NCT00374777) | Phase 3 | Completed | 450 | Double-blind, placebo- and nitrazepam-controlled study of zolpidem MR in insomnia associated with schizophrenia and manic-depressive psychosis |
| [NCT00999219](https://clinicaltrials.gov/study/NCT00999219) | Phase 3 | Completed | 55 | Double-blind crossover polysomnography study of zolpidem MR in insomnia, excluding schizophrenia and manic-depressive psychosis |
| [NCT00296790](https://clinicaltrials.gov/study/NCT00296790) | Phase 4 | Completed | 372 | Ambien CR vs placebo for insomnia associated with generalised anxiety disorder, given with escitalopram |
| [NCT06303076](https://clinicaltrials.gov/study/NCT06303076) | Phase 4 | Not yet recruiting | 90 | Tizanidine vs zolpidem 10 mg in primary insomnia (zolpidem as comparator; no results) |

No SANCTR or PACTR identifiers are available in the data compiled for this report.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35843245](https://pubmed.ncbi.nlm.nih.gov/35843245/) | 2022 | Systematic review / network meta-analysis | Lancet | Comparative effectiveness of drug treatments for acute and long-term management of insomnia disorder in adults |
| [27998379](https://pubmed.ncbi.nlm.nih.gov/27998379/) | 2017 | Clinical practice guideline | J Clin Sleep Med | American Academy of Sleep Medicine recommendations for drug treatment of chronic insomnia |
| [31880796](https://pubmed.ncbi.nlm.nih.gov/31880796/) | 2019 | Phase 3 RCT | JAMA Netw Open | Lemborexant vs placebo and zolpidem extended release in older adults with insomnia |
| [22424586](https://pubmed.ncbi.nlm.nih.gov/22424586/) | 2012 | Review | Expert Opin Pharmacother | Zolpidem as a benzodiazepine-receptor agonist and the most widely prescribed hypnotic in the US |
| [29487083](https://pubmed.ncbi.nlm.nih.gov/29487083/) | 2018 | Review | Pharmacol Rev | Insomnia drugs beyond benzodiazepines; notes cognitive impairment, tolerance, falls and dependence with Z-drugs |
| [28671376](https://pubmed.ncbi.nlm.nih.gov/28671376/) | 2017 | Review | Am Fam Physician | Z-drugs reserved for use if first-line agents are ineffective; melatonin and doxepin preferred in older adults |
| [16696581](https://pubmed.ncbi.nlm.nih.gov/16696581/) | 2006 | Drug review | CNS Drugs | Zolpidem extended-release formulation for sleep onset and maintenance |
| [37549414](https://pubmed.ncbi.nlm.nih.gov/37549414/) | 2023 | Review | J Fam Pract | Insomnia management update for primary care |
| [27751669](https://pubmed.ncbi.nlm.nih.gov/27751669/) | 2016 | Review | Clin Ther | Safety and efficacy of sleep medicines in older adults |
| [32406572](https://pubmed.ncbi.nlm.nih.gov/32406572/) | 2020 | Database study | J Sleep Res | Zolpidem overutilisation among Korean patients with insomnia |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/2.2/0651 | Stilnox | tablet | Valid |
| 36/2.2/0087 | Noxidem 10 | tablet | Valid |
| 36/2.2/0095 | Zolpihexal | tablet | Valid |
| 36/2.2/0132 | Adco-zolpidem hemitartrate | tablet | Valid |
| 36/2.2/0328 | Zolnoxs | tablet | Valid |

Showing 5 of 32 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report does not state Essential Medicines List (EML) status.

<!-- review:begin za-lic-20261105-zolpidem-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are valid single-ingredient products. The data compiled for this report does not state Essential Medicines List (EML) status." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-zolpidem-1 -->

---

## Safety Considerations

SAHPRA package-insert warnings and contraindications were not available in the data compiled for this report. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

**Drug interactions:** 100 interactions were identified; the first 20 retrieved are summarised below.
- **Major:** morphine and liposomal morphine (additive CNS and respiratory depression is the expected concern).
- **Moderate:** bupropion, aprepitant, dexamethasone, cimetidine, clarithromycin, dronabinol, nabilone, metoclopramide, miconazole, clotrimazole, glycerol phenylbutyrate, opium, sibutramine, troglitazone.
- **Unknown severity:** calcitriol, vitamin A, phentermine, pantoprazole.

**Safety signals in the literature:** reports of zolpidem dependence, abuse, withdrawal delirium, zolpidem-induced mania, and a population-based association with suicide, as well as falls and fractures in patients with cirrhosis.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
The top-ranked prediction coincides with zolpidem's established insomnia use. It is supported by a guideline, a network meta-analysis, reviews and completed Phase 3 insomnia trials, and the drug is already marketed in South Africa under three registrations. This is a confirmation of on-label use, not a new repurposing opportunity.

**Other predicted indications in the data compiled for this report:**

| Predicted Indication | Score | Evidence Level | Recommendation |
|------|------|------|------|

**To proceed, the following is needed:**
- The SAHPRA-approved package insert, to obtain warnings, contraindications, approved indications and complex-sleep-behaviour precautions.
- Mechanism of action data from DrugBank.
- Prescribing guardrails: short-term use, lowest effective dose, caution in older adults, hepatic impairment, sleep apnoea and substance-use history, and screening for interacting CNS depressants (especially opioids).

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the structured drug record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

