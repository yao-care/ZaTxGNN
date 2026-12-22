---
layout: default
title: Clomipramine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 133
evidence_level: L5
indication_count: 8
drugbank_id: DB01242
monitor_inn: "Clomipramine"
predicted_indications: ["anxiety disorder", "benign paroxysmal torticollis of infancy", "schizotypal personality disorder", "histrionic personality disorder (disease)", "schizoid personality disorder", "paranoid personality disorder", "agoraphobia", "attention deficit-hyperactivity disorder"]
last_modified_at: 2026-12-22
description: "Clomipramine Hydrochloride: predicted new indication Anxiety disorder (evidence level L5). In South Africa: 20 SAHPRA registrations (13 valid)"
---

# Clomipramine Hydrochloride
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

## Clomipramine Hydrochloride: Anxiety disorder
{: .text-alpha }

## One-Sentence Summary

Clomipramine hydrochloride is a tricyclic antidepressant (TCA) classically used for obsessive-compulsive disorder (OCD), major depressive disorder, and related conditions. The current Evidence Pack contains **no TxGNN predictions** and carries two unresolved data gaps of Blocking/High severity, preventing a meaningful repurposing evaluation from being completed. This report documents what is available, identifies what is missing, and recommends actions before any repurposing pathway can be assessed.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Anxiety disorder |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | Unable to determine — no predictions present |
| South Africa Market Status | Marketed (valid licences: 13 of 20) |
| Number of SAHPRA Registrations | 20 (valid: 13) |
| Recommended Decision | **Hold** |

> **Note:** While the Evidence Pack does not populate original indications, clomipramine hydrochloride is internationally recognised (DrugBank DB01242) as a TCA approved for OCD, major depressive disorder, panic disorder, phobias, and cataplexy associated with narcolepsy. This contextual background is drawn from published pharmacological sources, not from the Evidence Pack data.

---

## Why No Predictions Are Available

The TxGNN prediction pipeline did not return any repurposing candidates for this drug. Based on the Evidence Pack metadata, at least two factors likely prevented prediction generation:

**1. Missing DrugBank ID**
The `drugbank_id` field is null. TxGNN relies on DrugBank identifiers to anchor a drug within the knowledge graph (KG). Without a valid DrugBank node, no drug–disease links can be traversed or scored. The internationally assigned ID for clomipramine is **DB01242** — confirming this mapping in the pipeline should resolve this blocker.

**2. Missing Mechanism of Action**
According to the Clinical Pharmacology section of the US FDA-approved prescribing information for clomipramine hydrochloride: "Clomipramine (CMI) is presumed to influence obsessive and compulsive behaviors through its effects on serotonergic neuronal transmission. The actual neurochemical mechanism is unknown, but CMI's capacity to inhibit the reuptake of serotonin (5-HT) is thought to be important." ([DailyMed: Anafranil (clomipramine hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4074b555-7635-41a9-809d-fae3b3610059), label version 2024-11-26; accessed 2026-12-21.)

**3.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 35/1.2/0253 | Clomidep | tablet | Valid |
| B1532 | Anafranil | tablet | Valid |
| C/1.2/182 | Anafranil | tablet | Valid |
| W/1.2/140 | Anafranil sr | Srt | Valid |
| 33/1.2/0473 | Micro-Clomipramine | injection | Valid |

Showing 5 of 20 registrations (valid registrations first).

<!-- licenses:end -->

A manual verification against the SAHPRA online register is recommended before concluding that no locally registered product exists.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA via the MedSafety reporting system.

> **Note on known safety profile (international sources):** Clomipramine belongs to the tricyclic antidepressant class and carries well-characterised risks including QTc prolongation, anticholinergic effects (urinary retention, constipation, dry mouth), sedation, lowered seizure threshold, and black-box warnings around suicidality in paediatric and young adult populations. These are not drawn from the Evidence Pack and must be verified against the approved South African PI before clinical use.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack is structurally incomplete — no TxGNN predictions were generated, the DrugBank mapping is absent, mechanism of action data is unavailable, and SAHPRA registration status is unconfirmed. There is insufficient evidence to evaluate any repurposing pathway at this time.

**To proceed, the following is needed:**

1. **Confirm DrugBank ID** — Map clomipramine hydrochloride to DrugBank DB01242 and re-run the TxGNN prediction pipeline
2. **Retrieve SAHPRA PI** — Download the approved Professional Information (PI) document from the SAHPRA website to populate warnings, contraindications, and indication text
3. **Verify South African market status** — Cross-check SAHPRA's online medicine register directly for clomipramine-containing products (including generics)
4. **Re-run predictions** — Once DrugBank mapping is confirmed, re-run KG and DL prediction modules to generate a ranked list of repurposing candidates
5. **Initiate evidence collection** — After candidates are generated, run ClinicalTrials.gov, PubMed, and SANCTR/PACTR searches for the top-ranked indication
6. **Check Essential Medicines List (EML) status** — Confirm whether clomipramine or its class appears on the South African EML, which would affect access and formulary planning

---

*This report is for research reference only and does not constitute medical advice. All drug repurposing candidates require clinical validation before therapeutic application.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "MOA data is listed as unavailable" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Anafranil (clomipramine hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4074b555-7635-41a9-809d-fae3b3610059) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

