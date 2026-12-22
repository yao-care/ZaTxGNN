---
layout: default
title: Benzylpenicillin
parent: Model Prediction Only (L5)
nav_order: 64
drugbank_id: DB01053
evidence_level: L5
indication_count: 7
monitor_inn: "Benzylpenicillin"
predicted_indications: ["pericoronitis", "gingival recession", "canker sore", "ulcerative stomatitis", "denture stomatitis", "chemotherapy-induced oral mucositis", "leukoplakia of gingiva"]
last_modified_at: 2026-11-24
description: "Benzylpenicillin: predicted new indication pericoronitis (evidence level L5). In South Africa: 25 SAHPRA registrations (22 valid)"
---

# Benzylpenicillin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Benzylpenicillin: Penicillin-class beta-lactam antibacterial → pericoronitis
{: .text-alpha }

## One-Sentence Summary

Benzylpenicillin is a penicillin-class beta-lactam antibiotic, given by injection and marketed in South Africa.
The TxGNN model predicts it may be effective for **pericoronitis**, with a TxGNN score of **0.9936**.
No clinical trials or publications were found for this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | pericoronitis |
| TxGNN Prediction Score | 0.9936 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 22 of 25; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 25 (valid: 22, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for benzylpenicillin: "Penicillins bind to serum proteins, mainly albumin. Therapeutic levels of the penicillins are easily achieved under normal circumstances in extracellular fluid and most other body tissues. Penicillins are distributed in varying degrees into pleural, pericardial, peritoneal, ascitic, synovial, and interstitial fluids." ([DailyMed: Pfizerpen (penicillin g potassium) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=efef4846-9497-41af-8dd6-518f86eca7f2), label version 2026-11-04; accessed 2026-11-19.) Benzylpenicillin belongs to the penicillin class of antibiotics, which act against susceptible bacteria, particularly streptococci and many oral anaerobes.

Pericoronitis is a polymicrobial infection (streptococci and anaerobes) of the soft tissue around a partially erupted tooth. Activity against streptococci and oral anaerobes makes the prediction biologically plausible.

Penicillin-class drugs are already used for odontogenic infections, so this is likely an extension of the existing antibacterial use rather than true repurposing. The high score of 0.9936 is a model prediction only. It is not clinical evidence and does not show that the drug works for this condition.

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
| 56/20.1.2/0384 | Benzathine Benzylpenicillin 1.2Mu Ando | injection | Valid |
| 56/20.1.2/0385 | Benzathine Benzylpenicillin 2.4Mu Ando | injection | Valid |
| 56/20.1.2/0929 | Benpen 1Mu | injection | Valid |
| 56/20.1.2/0930 | Benpen 5Mu | injection | Valid |
| A/20.1.2/626 | Benzyl Penicillin Fresenius 1Mu | injection | Valid |

Showing 5 of 25 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-benzylpenicillin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are single-ingredient products and both are currently valid. Essential Medicines List status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-benzylpenicillin-1 -->

---

## Safety Considerations

- **Drug Interactions**: 21 interactions were recorded in the data compiled for this report (20 are itemised there). The main ones are:
  - **Major**: Methotrexate
  - **Moderate**: Warfarin, Dicoumarol, Doxycycline, Minocycline, Tetracycline, Oxytetracycline, Demeclocycline, Chloramphenicol, Ethinylestradiol, Mycophenolic acid, Picosulfuric acid, Iodide I-123, Iodide I-131
  - **Minor**: Clarithromycin, Erythromycin
  - **Unknown severity**: Salbutamol, Acyclovir, Gentamicin, Levothyroxine

Label warnings and contraindications from the SAHPRA Professional Information were not available. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is plausible because the drug is active against the bacteria involved. However, there are no trials or publications for pericoronitis, so the evidence level is L5 and the prediction is not yet supported by clinical data.

**To proceed, the following is needed:**
- SAHPRA Professional Information (warnings, contraindications and approved indications) for the registered products
- Mechanism of action data
- A literature and trial search specific to pericoronitis, including how it compares with existing odontogenic infection treatment
- Confirmation of whether the use is already covered by existing labelling
- A review of the methotrexate interaction (major) and the anticoagulant interactions (warfarin, dicoumarol) before any use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are single-ingredient products and both are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pfizerpen (penicillin g potassium) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=efef4846-9497-41af-8dd6-518f86eca7f2) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

