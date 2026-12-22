---
layout: default
title: Phenytoin Sodium
parent: Model Prediction Only (L5)
nav_order: 423
evidence_level: L5
indication_count: 3
drugbank_id: DB00252
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-22
description: "Phenytoin Sodium: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In South Africa: 14 SAHPRA registrations (12 valid)"
---

# Phenytoin Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Phenytoin Sodium: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenytoin sodium is a sodium channel blocker (anticonvulsant) with a long record of use in neurology. The TxGNN model predicts it may be useful for **trigeminal nerve neoplasm**, but there are **no registered clinical trials** and the two retrieved publications address trigeminal neuralgia and Sturge-Weber syndrome, not trigeminal nerve tumours, so this prediction has essentially no supporting evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 12 of 14; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 14 (valid: 12, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for phenytoin sodium: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb), label version 2026-11-30; accessed 2026-12-21.) Phenytoin is generally known to block voltage-gated sodium channels and stabilise hyperexcitable neuronal membranes.

That mechanism could plausibly relieve neuropathic facial pain, which is symptom control. It is not an anti-tumour effect, and nothing in the data supports a mechanistic link to tumour biology. The high score most likely reflects proximity to trigeminal neuralgia in the model's network of relationships rather than independent evidence for neoplasm. This prediction should be treated as a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | Overview of medical and surgical treatments for trigeminal neuralgia; does not address trigeminal nerve tumours |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | An Esp Pediatr | 14 cases of Sturge-Weber syndrome reviewed for clinical features and treatment response; not a trigeminal nerve neoplasm study |

Neither publication directly studies the predicted disease.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| B0554 | Epanutin | capsule | Valid |
| B0884 | Phenytoin sod | tablet | Valid |
| G/2.5/101 | Epanutin Infatabs | tablet | Valid (status not confirmed by SAHPRA) |
| 45/2.5/0493 | Phlexy vial 5ml | injection | Valid |
| 56/2.5/0269 | Phenpatin 50Mg/Ml | injection | Valid |

Showing 5 of 14 registrations (valid registrations first).

<!-- licenses:end -->

The approved indication text is not recorded in the local data. Several of the single-ingredient licences are valid; one of them (G/2.5/101) has a status that could not be confirmed. Other registrations cover injection, suspension and solution forms.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

Phenytoin is known to have a narrow therapeutic index and non-linear pharmacokinetics. The absence of recorded drug interactions in the compiled data most likely reflects a data gap rather than an absence of interactions.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The score is very high (0.9999), but there are no clinical trials and no publication studying phenytoin in trigeminal nerve neoplasm. The mechanism (sodium channel blockade) offers symptom relief at most, not an anti-tumour effect.

**To proceed, the following is needed:**
- Any study or case evidence that directly addresses phenytoin in trigeminal nerve tumours
- Mechanism of action data and a plausible anti-tumour rationale
- SAHPRA Professional Information (warnings, contraindications, interactions) for safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

