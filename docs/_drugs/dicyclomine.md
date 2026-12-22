---
layout: default
title: Dicyclomine
parent: Model Prediction Only (L5)
nav_order: 175
drugbank_id: DB00804
evidence_level: L5
indication_count: 2
monitor_inn: "DICYCLOMINE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)"]
last_modified_at: 2026-11-24
description: "Dicyclomine: predicted new indication Cauda equina syndrome (evidence level L5). In South Africa: 36 SAHPRA registrations (15 valid)"
---

# Dicyclomine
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

## Dicyclomine: Antimuscarinic antispasmodic → cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Dicyclomine is an antimuscarinic antispasmodic that relaxes smooth muscle.
The TxGNN model predicts it may be relevant to **cauda equina syndrome**, with a prediction score of **0.9966**.
However, **no clinical trials and no publications** were found in the data compiled for this report, so this remains a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 15 of 36; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 36 (valid: 15, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dicyclomine: "Dicyclomine relieves smooth muscle spasm of the gastrointestinal tract. Animal studies indicate that this action is achieved via a dual mechanism: a specific anticholinergic effect (antimuscarinic) at the acetylcholine-receptor sites with approximately 1/8 the milligram potency of atropine ( in vitro, guinea pig ileum); and a direct effect upon smooth muscle (musculotropic) as evidenced by dicyclomine’s antagonism of bradykinin- and histamine-induced spasms of the isolated guinea pig ileum." ([DailyMed: dicyclomine hydrochloride prescribing information, Slate Run Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20a1ccf-2f3a-4872-811e-d93fb56b8e83), label version 2026-11-13; accessed 2026-11-19.) Based on general pharmacology, dicyclomine is an antimuscarinic (anticholinergic) agent that relaxes smooth muscle.

Cauda equina syndrome often presents with bladder dysfunction, such as urinary retention or overflow incontinence, caused by disrupted sacral nerve supply. A possible but speculative link is symptomatic modulation of detrusor overactivity through antimuscarinic action.

There are important reasons for caution. Anticholinergic drugs may worsen urinary retention, which is the more typical bladder presentation in this condition. Cauda equina syndrome is a surgical emergency that requires urgent decompression, not symptomatic drug therapy. The high score is a model output only and is not backed by any study in the compiled data.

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
| 27/11.4.2/0009 | Amgel | suspension | Valid |
| 32/11.4.2/0211 | Co-gel | suspension | Valid |
| 46/11.4.2/008 | Meddev | syrup | Valid (status not confirmed by SAHPRA) |
| E0746 | Spasmogel | suspension | Valid |
| E1246 | Medigel | suspension | Valid |

Showing 5 of 36 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status is not recorded in the compiled data.

<!-- review:begin za-lic-20261105-dicyclomine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All four registrations are single-ingredient products and currently valid. Essential Medicines List (EML) status is not recorded in the compiled data." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-dicyclomine-1 -->

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were recorded. Among those listed, most are moderate in severity. Examples include:
  - Other anticholinergic or antimuscarinic agents (aclidinium, hyoscyamine, amitriptyline, chlorpheniramine, acrivastine, phenyltoloxamine)
  - Opioids and CNS depressants (fentanyl, alfentanil, codeine, dihydrocodeine, tramadol, ethanol)
  - Others (botulinum toxin type A, acebutolol, acetylcholine, galantamine, amantadine, loperamide)
  - Minor: acetaminophen, hydrochlorothiazide

Label-based warnings and contraindications were not available in the compiled data. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. There are no trials or publications, and the mechanism raises a clinical concern, since anticholinergics may worsen urinary retention and the condition needs surgical treatment.

**To proceed, the following is needed:**
- Mechanism of action data for dicyclomine
- Published or registered studies that directly address cauda equina syndrome
- SAHPRA Professional Information warnings and contraindications for safety screening
- Clinical expert review of whether symptomatic antimuscarinic therapy has any role in this condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All four registrations are single-ingredient products and currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: dicyclomine hydrochloride prescribing information, Slate Run Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20a1ccf-2f3a-4872-811e-d93fb56b8e83) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

