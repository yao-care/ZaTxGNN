---
layout: default
title: Procaine Hydrochloride
parent: Moderate Evidence (L3-L4)
nav_order: 441
evidence_level: L4
indication_count: 10
drugbank_id: DB00721
monitor_inn: "Procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa"]
last_modified_at: 2026-12-22
description: "Procaine Hydrochloride: predicted new indication Methemoglobinemia (evidence level L4). In South Africa: 22 SAHPRA registrations (17 valid)"
---

# Procaine Hydrochloride
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **10** 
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

## Procaine Hydrochloride: Methemoglobinemia
{: .text-alpha }

## One-Sentence Summary

Procaine hydrochloride is an ester-type local anaesthetic. The TxGNN model assigns it a score of 0.9950 for **methemoglobinemia**. No clinical trials are registered for this use, and the five publications retrieved describe procaine and related local anaesthetics as a **cause** of methemoglobinemia rather than a treatment for it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Methemoglobinemia |
| TxGNN Prediction Score | 0.9950 |
| Evidence Level | L4 (the publications address methemoglobinemia directly, but as an adverse effect, not as a therapeutic benefit) |
| South Africa Market Status | Marketed (valid licences: 17 of 22; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 22 (valid: 17, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of procaine hydrochloride as: Sodium channel alpha subunit blocker ([ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841), CC BY-SA 3.0; accessed 2026-12-21.) Procaine is a local anaesthetic that blocks nerve conduction, and nothing in that action suggests it would treat a disorder of haemoglobin oxidation.

The literature points the other way. Case reports describe methemoglobinaemia after intravenous procaine (1970) and after lignocaine (1965). A 1987 clinical study examined the effect of intravenous procaine anaesthesia on methemoglobin levels. The high score is therefore most likely a computational association between the drug and the condition, not a signal of therapeutic benefit. Using procaine to treat methemoglobinemia would run against the published evidence and raise a safety concern.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Five publications were retrieved. Four are relevant and listed below. The fifth, a 1968 placental-transfer study of procaine, does not address methemoglobinemia. No abstracts were available for the case reports and the 1987 study, so the findings below are summarised from titles only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | Case report | Acta Physiol Latino Am | Methemoglobinemia due to intravenous procaine (procaine as the cause) |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | Case report | Lancet | Methaemoglobinaemia following lignocaine, a related local anaesthetic |
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | Clinical study | Zhonghua Wai Ke Za Zhi | Effect of intravenous procaine anaesthesia on methemoglobin levels; full text needed to confirm results |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | Review | Drugs | General review of rational use of local anaesthetics; not specific to this prediction |

## South Africa Market Information

Procaine hydrochloride is marketed in South Africa. The table lists the single-ingredient registrations only. Combination products also contain procaine, but their licences do not describe how procaine alone is approved, so they are not listed. No approved-indication text is recorded for these entries in the local data.

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| A/20.1.2/442 | Bio-Cillin | injection | Valid |
| B/20.1.2/20 | Procillin 20Ml | injection | Valid (status not confirmed by SAHPRA) |
| 00/21.1/2 | Ultraject | suspension | Valid |
| 20/17.1.11/01 | Shotapen La | Not recorded | Valid |
| 83/254 | Peni La Phenix | suspension | Valid |

Showing 5 of 22 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

- **Literature-reported signal**: Procaine and related local anaesthetics have been reported to induce methemoglobinemia, which is directly relevant to this prediction.

Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials exist for this use, and the available literature shows procaine causing methemoglobinemia, not treating it. The prediction appears to reflect a computational association, not a therapeutic rationale.

**To proceed, the following is needed:**
- Any mechanistic or clinical evidence showing therapeutic benefit, which the literature retrieved so far does not provide
- Full-text review of the 1987 clinical study (PMID 3691245) to confirm the direction of the effect on methemoglobin levels
- Mechanism of action data for procaine hydrochloride
- The SAHPRA Professional Information warnings and contraindications for the single-ingredient products

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data for procaine hydrochloride is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

