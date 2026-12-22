---
layout: default
title: Alfuzosin Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 21
evidence_level: L5
indication_count: 10
drugbank_id: DB00346
monitor_inn: "Alfuzosin"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly", "allergic urticaria", "persistent fetal circulation syndrome", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia"]
last_modified_at: 2026-12-22
description: "Alfuzosin Hydrochloride: predicted new indication Ambras type hypertrichosis universalis congenita (evidence level L5). In South Africa: 4 SAHPRA registrations (2 valid)"
---

# Alfuzosin Hydrochloride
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

## Alfuzosin Hydrochloride: Ambras type hypertrichosis universalis congenita
{: .text-alpha }

---

## One-Sentence Summary

Alfuzosin Hydrochloride is a selective alpha-1 adrenergic receptor antagonist, widely recognised for treating lower urinary tract symptoms associated with Benign Prostatic Hyperplasia (BPH).
The TxGNN model **did not generate any repurposing predictions** for this drug in the current evaluation run, most likely because no DrugBank ID was resolved and the mechanism of action data is absent.
This evidence pack is incomplete; critical data gaps prevent a full repurposing assessment, and a **Hold** decision is recommended until the gaps are remediated.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ambras type hypertrichosis universalis congenita |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | N/A – model returned no candidates |
| South Africa Market Status | Marketed (valid licences: 2 of 4) |
| Number of SAHPRA Registrations | 4 (valid: 2) |
| Recommended Decision | **Hold** |

---

## Why No Prediction Was Generated

The TxGNN knowledge graph links a drug to disease nodes via its DrugBank ID. For this evaluation run, no DrugBank ID was resolved for Alfuzosin Hydrochloride, and the mechanism of action (MOA) field is unpopulated.

Based on established pharmacology, Alfuzosin Hydrochloride is a post-synaptic alpha-1 adrenoceptor antagonist. It selectively relaxes smooth muscle in the prostate, prostate capsule, prostatic urethra, and bladder neck, reducing bladder outlet resistance. This mechanism is well-characterised and is associated with a known DrugBank entry (DB00346 — to be verified and populated). Once the identifier is resolved, TxGNN may identify mechanistically plausible repurposing candidates in conditions involving adrenergic signalling, such as hypertension, Raynaud's phenomenon, or post-traumatic stress disorder — all areas where alpha-1 antagonists have been explored in the literature.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 41/5.2/0740 | Alfuwin xl | tablet | Valid |
| A40/5.2/0392 | Rantral mr | tablet | Valid |
| 35/5.2/0074 | Xatral xl | tablet | Cancelled |
| 51/5.2/0717 | Osfuzal Xr | tablet | Cancelled |

<!-- licenses:end -->

> **Note for evaluators:** Alfuzosin extended-release tablets (e.g., Xatral XL 10 mg) are approved in multiple jurisdictions including the EU, US (FDA), and Australia (TGA). A formal SAHPRA registration search is recommended to confirm whether any products hold or previously held South African registration.

---

## Safety Considerations

No SAHPRA-approved Professional Information (PI) data, key warnings, or contraindication records were retrieved in this evaluation run.

> Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

For reference, the following are well-known safety considerations for alpha-1 antagonists of this class that evaluators should verify against the official PI:

- **First-dose hypotension**: Orthostatic hypotension risk, particularly in elderly patients or those on antihypertensives
- **QT prolongation**: Class effect concern at higher exposures; caution with concomitant QT-prolonging agents
- **Intraoperative Floppy Iris Syndrome (IFIS)**: Risk during cataract surgery; ophthalmologist notification required prior to any ocular procedure
- **Hepatic impairment**: Contraindicated in severe hepatic impairment due to altered metabolism

These points are for contextual awareness only and **must not be used in clinical decision-making** until confirmed from the official SAHPRA PI.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN model returned no repurposing candidates because the DrugBank ID was not resolved and the MOA data is absent — both blocking inputs for the prediction pipeline. The drug is also currently unregistered with SAHPRA, and all safety data fields are unpopulated. This evidence pack cannot support a repurposing evaluation in its current state.

**To proceed, the following is needed:**

- [ ] **Resolve DrugBank ID**: Confirm and populate the DrugBank identifier for Alfuzosin Hydrochloride (expected: DB00346)
- [ ] **Retrieve MOA data**: Query the DrugBank API using the confirmed ID to populate mechanism of action fields
- [ ] **Retrieve safety data**: Download and parse the SAHPRA-approved PI (or nearest jurisdiction equivalent) to extract key warnings, contraindications, and drug interactions
- [ ] **Re-run TxGNN predictions**: Execute the full prediction pipeline with the resolved DrugBank ID
- [ ] **Confirm SAHPRA registration status**: Conduct a direct search on the SAHPRA online register to verify historical or current product licences
- [ ] **Re-issue evidence pack**: Once data gaps DG001 and DG002 are resolved, regenerate the full evidence pack and re-trigger this report

---

> ⚠️ **YMYL Disclaimer**: This report is generated for research reference purposes only and does not constitute medical advice. All drug repurposing candidates require clinical validation before any application. Clinicians should refer to the SAHPRA-approved Professional Information for prescribing guidance.
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

