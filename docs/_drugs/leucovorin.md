---
layout: default
title: Leucovorin
parent: Model Prediction Only (L5)
nav_order: 290
drugbank_id: DB00650
evidence_level: L5
indication_count: 2
monitor_inn: "Leucovorin"
predicted_indications: ["primary hyperoxaluria", "congenital intrinsic factor deficiency"]
last_modified_at: 2026-11-20
description: "Leucovorin: predicted new indication primary hyperoxaluria (evidence level L5). In South Africa: 6 SAHPRA registrations (6 valid)"
---

# Leucovorin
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

## Leucovorin: Reduced folate (folinic acid) → primary hyperoxaluria
{: .text-alpha }

## One-Sentence Summary

Leucovorin is a reduced folate (folinic acid) that supports one-carbon metabolism and is marketed in South Africa as an injection.
The TxGNN model predicts it may be useful for **primary hyperoxaluria**, but **no clinical trials and no publications** were found in the data compiled for this report to support this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | primary hyperoxaluria |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 6 of 6; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 6 (valid: 6, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for leucovorin: "High-Dose Methotrexate Therapy Leucovorin is a mixture of the diastereoisomers of the 5-formyl derivative of tetrahydrofolic acid (THF). The biologically active compound of the mixture is the (-)- l isomer, known as Citrovorum factor or (-)-folinic acid." ([DailyMed: Vykoura (leucovorin calcium) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d122b875-435e-4e00-b945-7a0546df95c2), label version 2026-03-12; accessed 2026-11-19.) Leucovorin is a reduced folate that bypasses the dihydrofolate reductase step and supports one-carbon metabolism.

No established link between this pathway and oxalate production or glyoxylate handling, which underlie primary hyperoxaluria, is supported by the data compiled. The high TxGNN score is a model-based prediction only and should not be read as evidence of efficacy. Any mechanistic rationale would need to be developed and tested from scratch.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/8.3/0359 | Ca leucovorin faulding 5ml | injection | Valid |
| S/22.1.4/0344 | Rescuvolin Powder For Injection 15 Mg | injection | Valid (status not confirmed by SAHPRA) |
| 27/8.3/0151 | Abic leucovorin | injection | Valid |
| 27/8.3/0152 | Abic Leucovorin 200Mg/20Ml | injection | Valid |
| 27/8.3/0153 | Abic leucovorin 300mg/30ml | injection | Valid |

Showing 5 of 6 registrations (valid registrations first).

<!-- licenses:end -->

This is a single-ingredient product with a valid registration. Essential Medicines List (EML) status was not available in the data compiled for this report.

---

## Cytotoxicity

Leucovorin is a rescue and modulating agent rather than an antineoplastic. This section does not apply.

---

## Safety Considerations

- **Drug Interactions**: 100 potential interactions were identified in the interaction screening. Examples include pancrelipase (Moderate) and sulfasalazine (Minor). Most other listed pairs, including pantoprazole, omeprazole, metformin, morphine, doxycycline and vancomycin, have an unclassified severity level ("Unknown"), so their clinical relevance needs checking.

For warnings and contraindications, please refer to the SAHPRA-approved Professional Information (PI). The label text was not available in the data compiled for this report. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. No trials or publications address primary hyperoxaluria, and no mechanistic link to oxalate metabolism is supported. The evidence level is therefore L5.

**To proceed, the following is needed:**
- A literature and trial search that directly addresses leucovorin or folate metabolism in primary hyperoxaluria
- A clear mechanistic hypothesis linking reduced folate to oxalate or glyoxylate handling, with preclinical support
- Mechanism of action data for leucovorin
- The SAHPRA Professional Information, to complete the safety review (warnings and contraindications)
- Review of the interaction list, with severity assessed for pairs currently marked "Unknown"

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vykoura (leucovorin calcium) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d122b875-435e-4e00-b945-7a0546df95c2) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

