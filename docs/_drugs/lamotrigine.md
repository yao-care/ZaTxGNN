---
layout: default
title: Lamotrigine
parent: Model Prediction Only (L5)
nav_order: 286
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Lamotrigine: predicted new indication Trigeminal nerve neoplasm (evidence level L5). Approved use: Epilepsy (partial epilepsy…"
monitor_inn: "LAMOTRIGINE"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia"]
---

# Lamotrigine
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

## Lamotrigine: From Epilepsy to Trigeminal Nerve Neoplasm
{: .text-alpha }

## One-Sentence Summary

Lamotrigine is an anti-seizure medicine originally used for epilepsy, including partial epilepsy and Lennox-Gastaut syndrome.
The TxGNN model's top-ranked prediction is trigeminal nerve neoplasm, but the evidence does not support it. The best-supported candidate in the data is **trigeminal neuralgia**, with **2 completed clinical trials** (both small) and **about 18 publications**, including an EAN 2019 guideline.

> This report covers the top-ranked prediction (trigeminal nerve neoplasm) and the best-supported prediction (trigeminal neuralgia), because they differ.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Epilepsy (partial epilepsy, Lennox-Gastaut syndrome). No approved indication text is available from the SAHPRA registrations. |
| Predicted New Indication (top-ranked) | Trigeminal nerve neoplasm |
| Predicted New Indication (best-supported) | Trigeminal neuralgia |
| TxGNN Prediction Score | Trigeminal nerve neoplasm: 0.9997; trigeminal neuralgia: 0.9989 |
| Evidence Level | Trigeminal nerve neoplasm: L5; trigeminal neuralgia: L2 |
| South Africa Market Status | Marketed (valid licences: 91 of 116; 6 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 116 (valid: 91, of which 6 not confirmed by SAHPRA) |
| Recommended Decision | Trigeminal nerve neoplasm: Hold; trigeminal neuralgia: Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lamotrigine: "The precise mechanism(s) by which lamotrigine exerts its anticonvulsant action are unknown. In animal models designed to detect anticonvulsant activity, lamotrigine was effective in preventing seizure spread in the maximum electroshock (MES) and pentylenetetrazol (scMet) tests, and prevented seizures in the visually and electrically evoked after-discharge (EEAD) tests for antiepileptic activity." ([DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4), label version 2026-10-12; accessed 2026-11-19.) In the literature, lamotrigine is described as blocking voltage-gated sodium channels and reducing glutamate release. This is the same broad mechanism class as carbamazepine and oxcarbazepine, the first-line drugs for trigeminal neuralgia.

**Trigeminal neuralgia (best-supported):** Trigeminal neuralgia involves ectopic, hyperexcitable nerve discharges, so a sodium-channel-blocking anti-seizure drug is mechanistically plausible. The EAN 2019 guideline positions lamotrigine as an add-on or alternative option, not a first-line agent.

**Trigeminal nerve neoplasm (top-ranked):** The high score (0.9997) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, such as trigeminal neuralgia, not biological evidence. The retrieved literature concerns trigeminal neuralgia and a cavernous malformation case, not tumour treatment. Lamotrigine has no anti-tumour rationale, so this prediction should be regarded as an artefact of the model.

**Other predictions (summarised):** The remaining predictions are mostly reflex seizure types. They extend the approved epilepsy use, but evidence is weak.

| Predicted Indication | Evidence Level | Evidence Summary | Stance |
|------|------|------|------|
| Startle epilepsy | L3 | Small case series (n=4 and n=6) report benefit as add-on therapy; no controlled trials | Research question |
| Reading seizures | L4 | General reviews only; startle reports are indirectly relevant; lamotrigine can worsen myoclonic seizures in some syndromes | Research question |
| Thinking seizures | L4 | General epilepsy and Lennox-Gastaut reviews only | Research question |
| Audiogenic seizures | L4 | Animal models only; no human clinical population | Hold |
| Micturition-induced seizures | L4 | General epilepsy reviews only | Hold |
| Eating seizures | L4 | No literature showing lamotrigine treating this condition | Hold |
| Orgasm-induced seizures | L5 | No trials or literature | Hold |

---

## Clinical Trial Evidence

No clinical trials were registered for trigeminal nerve neoplasm. The trials below are for trigeminal neuralgia.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00203229](https://clinicaltrials.gov/study/NCT00203229) | NA | Completed | 20 | Double-blind, placebo-controlled add-on study of lamotrigine in trigeminal neuralgia; safety and efficacy in reducing attacks. Small sample limits power. |
| [NCT00913107](https://clinicaltrials.gov/study/NCT00913107) | Phase 2/3 | Completed | 21 | Head-to-head comparison of lamotrigine and carbamazepine in trigeminal neuralgia. Directly relevant, but too small to be confirmatory. |

No SANCTR or PACTR identifiers were available in the data compiled for this report.

---

## Literature Evidence

Selected from the trigeminal neuralgia results (priority given to guidelines and systematic reviews). No literature supports lamotrigine as a treatment for trigeminal nerve neoplasm.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30860637](https://pubmed.ncbi.nlm.nih.gov/30860637/) | 2019 | Guideline | Eur J Neurol | European Academy of Neurology guideline on trigeminal neuralgia management |
| [37892981](https://pubmed.ncbi.nlm.nih.gov/37892981/) | 2023 | Systematic review | Biomedicines | Umbrella review of drugs for trigeminal neuralgia, their efficacy and side effects |
| [38870050](https://pubmed.ncbi.nlm.nih.gov/38870050/) | 2024 | Review | Expert Rev Neurother | Carbamazepine and oxcarbazepine remain effective but limited by adverse effects; newer anticonvulsants may be adjuncts |
| [34108244](https://pubmed.ncbi.nlm.nih.gov/34108244/) | 2021 | Review | Pract Neurol | Practical guide to diagnosis and medical and surgical treatment |
| [31908187](https://pubmed.ncbi.nlm.nih.gov/31908187/) | 2020 | Review | Mol Pain | Pathophysiology and pharmacological treatments |
| [30178160](https://pubmed.ncbi.nlm.nih.gov/30178160/) | 2018 | Review | Drugs | Current and innovative drug options for typical and atypical trigeminal neuralgia |
| [38246671](https://pubmed.ncbi.nlm.nih.gov/38246671/) | 2024 | Review | No Shinkei Geka | Carbamazepine first-line; lamotrigine among off-label alternatives in Japan |
| [11903537](https://pubmed.ncbi.nlm.nih.gov/11903537/) | 2001 | Review | Headache | Anti-epileptic drugs in cluster headache and trigeminal neuralgia |
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | Overview of trigeminal neuralgia treatments (retrieved for the neoplasm prediction; not tumour treatment) |
| [30650431](https://pubmed.ncbi.nlm.nih.gov/30650431/) | 2018 | Case report | Stereotact Funct Neurosurg | Gamma Knife radiosurgery for trigeminal neuralgia caused by a cavernous malformation (not lamotrigine) |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/2.5/0303 | Lamictin p5 | effervescent tablet | Valid |
| 29/2.5/0304 | Lamictin p25 | effervescent tablet | Valid |
| 29/2.5/0305 | Lamictin P100 | effervescent tablet | Valid (status not confirmed by SAHPRA) |
| 29/2.5/0472 | Lamictin | tablet | Valid |
| 32/2.5/0460 | Lamictin P200 | effervescent tablet | Valid (status not confirmed by SAHPRA) |

Showing 5 of 116 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status was not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-lamotrigine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are valid single-ingredient oral products. Essential Medicines List status was not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-lamotrigine-1 -->

---

<!-- review:begin za-lf-20261225-lamotrigine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Lamotrigine the data hold 116 registrations, of which 91 are current and 25 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 86 |
| Dosage form | effervescent tablet | 4 |
| Pharmacological classification | 2.5 Anticonvulsants, including anti-epileptics | 75 |
| Formulation | Single-ingredient product | 91 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 22 |
| Registration holder | MERCK GENERICS RSA (PTY) LTD | 10 |
| Registration holder | GlaxoSmithKline South Africa (Pty) Limited | 6 |
| Registration holder | Dr ReddyÆs Laboratories (Pty) Ltd | 4 |
| Registration holder | Unichem SA (Pty) Ltd | 4 |
| Registration holder | Other items: 10 | 39 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 91 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-lamotrigine-1 -->

## Safety Considerations

- **Contraindications / conditions flagged in the knowledge graph (not label text):** anxiety disorder, neurotic disorder, dysthymic disorder, liver disease, gallbladder disease, thrombocytopenia, neutropenia, agranulocytosis, anaemia (including macrocytic and aplastic anaemia), pancytopenia, and non-infectious meningitis. These need verification against the SAHPRA Professional Information (PI).
- **Drug Interactions:** 100 interactions were recorded. Those rated Moderate include morphine (including liposomal), opium, dronabinol, nabilone, metoclopramide and orlistat. Metformin is rated Minor. Others, such as omeprazole, pantoprazole and doxycycline, are of unknown severity.

Please refer to the SAHPRA-approved PI for warnings and contraindications, and report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision:**
- **Trigeminal nerve neoplasm: Hold**
- **Trigeminal neuralgia: Proceed with Guardrails**

**Rationale:**
- The neoplasm prediction has no supporting evidence and no anti-tumour rationale (L5), so it should not be pursued.
- For trigeminal neuralgia, two completed small trials (one Phase 2/3 against carbamazepine) and guideline support as an add-on or alternative option make this a plausible extension (L2). The trials are too small for confirmatory (L1) evidence, and lamotrigine is not first-line.

**To proceed, the following is needed:**
- Review of the SAHPRA PI (warnings and contraindications), which was a blocking data gap for safety screening.
- Detailed mechanism of action data.
- Approved indication text for the SAHPRA registrations, and confirmation of the Essential Medicines List status.
- Larger, adequately powered controlled trials in trigeminal neuralgia, including comparison with carbamazepine or oxcarbazepine.
- A review of the haematological and hepatic flags noted above, with a monitoring plan.
- Checking for SANCTR/PACTR registered trials.
- A literature appraisal of startle epilepsy if that indication is to be pursued.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are valid single-ingredient oral products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data was not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4) |
| 2026-12-25 | Registration facts for South Africa (counted over 91 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

