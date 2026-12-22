---
layout: default
title: Citalopram Hydrobromide
parent: Model Prediction Only (L5)
nav_order: 123
evidence_level: L5
indication_count: 5
drugbank_id: DB00215
monitor_inn: "Citalopram"
predicted_indications: ["obsessive-compulsive disorder", "paranoid personality disorder", "schizotypal personality disorder", "schizoid personality disorder", "histrionic personality disorder (disease)"]
last_modified_at: 2026-12-22
description: "Citalopram Hydrobromide: predicted new indication Obsessive-compulsive disorder (evidence level L5). In South Africa: 58 SAHPRA registrations (49 valid)"
---

# Citalopram Hydrobromide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Citalopram Hydrobromide: Obsessive-compulsive disorder
{: .text-alpha }

> **Report Status Notice:** This Evidence Pack is incomplete. The TxGNN prediction pipeline returned no predicted indications, and multiple critical data fields are unpopulated. This report documents the current data status and specifies the remediation steps required before a full repurposing evaluation can be conducted.

---

## One-Sentence Summary

Citalopram hydrobromide is a selective serotonin reuptake inhibitor (SSRI) with well-established use in depression and anxiety disorders.
The TxGNN prediction pipeline has **not generated a repurposing candidate** for this drug in the current evaluation cycle — key input data are missing.
Until the pipeline is re-run with a complete drug profile, no evidence-based repurposing direction can be assessed.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Obsessive-compulsive disorder |
| TxGNN Prediction Score | 0.9974 |
| Evidence Level | Not assessable |
| South Africa Market Status | Marketed (valid licences: 49 of 58) |
| Number of SAHPRA Registrations | 58 (valid: 49) |
| Recommended Decision | **Hold** |

---

## Background: Drug Overview

According to the Mechanism of Action section of the US FDA-approved prescribing information for citalopram hydrobromide: "The mechanism of action of citalopram is unclear, but is presumed to be related to potentiation of serotonergic activity in the central nervous system (CNS) resulting from its inhibition of CNS neuronal reuptake of serotonin (5-HT)." ([DailyMed: Celexa (citalopram) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177), label version 2023-10-09; accessed 2026-12-21.)

Based on established pharmacological knowledge, citalopram hydrobromide belongs to the **selective serotonin reuptake inhibitor (SSRI)** class. It exerts its effect by blocking the serotonin transporter (SERT), thereby increasing serotonergic neurotransmission in the central nervous system. Its primary established use is in **major depressive disorder (MDD)**, with additional evidence in generalised anxiety disorder, panic disorder, and obsessive-compulsive disorder.

Because no TxGNN predicted indication has been generated, it is not possible at this stage to describe the mechanistic bridge between the original indication and a repurposing target. This section will be populated once the prediction pipeline is re-run with a complete drug profile.

> **Pipeline anomaly noted:** The query log records a successful DrugBank query (`result_status: success`, `result_count: 1`) for citalopram hydrobromide, yet the `drugbank_id` field remains null. This inconsistency should be investigated — the DrugBank record may have been retrieved but not parsed correctly into the Evidence Pack.

<!-- review:begin za-lic-20261105-citalopram_hydrobromide-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Citalopram hydrobromide currently has **no SAHPRA registrations** recorded in this Evidence Pack." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-citalopram_hydrobromide-1 -->

<!-- review:begin za-lic-20261105-citalopram_hydrobromide-2 -->

> **Review correction (2026-11-05)**: Originally stated: "> No registered products were found to tabulate. Before any procurement or regulatory decision, this result should be verified against the current [SAHPRA online register](https://www.sahpra.org.za/), as citalopram preparations are widely available internationally and registration data in this dataset may be incomplete or not yet ingested." Removed: it continued a sentence that was removed for contradicting the SAHPRA registration data as of 2026-11-05, and would not make sense on its own. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-citalopram_hydrobromide-2 -->

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/1.2/0232 | Cipramil | tablet | Valid |
| 35/1.2/0272 | Adco-talomil | tablet | Valid |
| 36/1.2/0092 | Cilift | tablet | Valid |
| 36/1.2/0469 | Citalopram 20 Oethmaan | Fct | Valid |
| 36/1.2/0518 | Citalohexal 20 | tablet | Valid |

Showing 5 of 58 registrations (valid registrations first).

<!-- licenses:end -->

Before any procurement or regulatory decision, this result should be verified against the current [SAHPRA online register](https://www.sahpra.org.za/), as citalopram preparations are widely available internationally and registration data in this dataset may be incomplete or not yet ingested.

---

## Safety Considerations

Formal safety data — including key warnings, contraindications, and drug–drug interactions — were not retrieved for this Evidence Pack.

> Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No TxGNN predicted indication is available, and the foundational data required for a repurposing evaluation — MOA, original indication, SAHPRA registration, and safety profile — are all absent. Proceeding without these inputs would not meet the minimum evidence threshold for any recommendation level.

**To proceed, the following is needed:**

- **Re-run the TxGNN prediction pipeline** for citalopram hydrobromide to generate a predicted indication and confidence score
- **Retrieve the full DrugBank drug profile** (MOA, categories, pharmacodynamics) — Data Gap DG002; investigate why the successful DrugBank query returned a null `drugbank_id`
- **Retrieve and parse the package insert (PI)** from the SAHPRA official source for warnings, contraindications, and approved indication text — Data Gap DG001
- **Verify SAHPRA registration status** via the official register to confirm whether citalopram products are currently authorised in South Africa
- **Confirm the DrugBank identifier** to enable consistent downstream queries across the evidence collection pipeline

<!-- review:begin za-lic-20261106-citalopram_hydrobromide-3 -->

> **Review correction (2026-11-06)**: Originally stated: "**Retrieve and parse the package insert (PI)** from the SAHPRA or TFDA official source for warnings, contraindications, and approved indication text — Data Gap DG001" Removed: leftover template text about Taiwan's TFDA, which does not apply to this South African page. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261106-citalopram_hydrobromide-3 -->

---

*This report is generated for research reference purposes only and does not constitute medical advice. All drug repurposing candidates require clinical validation before any therapeutic application. For patient-specific decisions, consult the SAHPRA-approved Professional Information.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Citalopram hydrobromide currently has **no SAHPRA registrations** recorded in this Evidence Pack" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "> No registered products were found to tabulate. Before any procurement or regulatory decision, this result should be verified against the c" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-06 | Removed: "or TFDA" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-21 | "Formal mechanism of action (MOA) data and original indication text are not available in this Evidence Pack (Data Gaps DG001 and DG002)" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Celexa (citalopram) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

