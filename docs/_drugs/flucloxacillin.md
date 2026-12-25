---
layout: default
title: Flucloxacillin
parent: Model Prediction Only (L5)
nav_order: 234
drugbank_id: DB00301
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Flucloxacillin"
predicted_indications: ["conjunctivitis", "rheumatoid arthritis", "leprosy", "Prinzmetal angina", "conjunctivitis (disease)", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "thrombotic disease", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
description: "Flucloxacillin: predicted new indication Conjunctivitis (evidence level L5). In South Africa: 21 SAHPRA registrations (13 valid)"
---

# Flucloxacillin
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

## Flucloxacillin: Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Flucloxacillin is an anti-staphylococcal penicillin antibiotic that is marketed in South Africa.
The TxGNN model predicts it may be effective for **conjunctivitis**,
but there are currently **no registered clinical trials** and only **1 publication** (a case report on a different pathogen), so this remains a model prediction with very limited support.

<!-- review:begin za-lic-20261124-flucloxacillin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "marketed in South Africa under six SAHPRA registrations." Removed: the number of registrations stated here did not match the SAHPRA registration data as of 2026-11-23. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124-flucloxacillin-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Conjunctivitis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 13 of 21; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 21 (valid: 13, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, flucloxacillin is a penicillinase-resistant penicillin (a beta-lactam), and it is used against infections caused by Gram-positive bacteria such as *Staphylococcus aureus*. Mechanistically, it may be applicable to bacterial conjunctivitis caused by susceptible organisms.

However, the support is weak. The only paper retrieved is a case report on gonococcal dacryoadenitis. That involves a different pathogen (*Neisseria gonorrhoeae*) and a different site (the lacrimal gland), so it gives no direct evidence for flucloxacillin in conjunctivitis. The high TxGNN score is a prediction only. The model also returned a duplicate "conjunctivitis (disease)" entry (score 0.9969) with the same single reference; the two entries should be consolidated.

Other top-ranked predictions have no plausible mechanistic link or no supporting evidence:
- **Rheumatoid arthritis (0.9983)**: the literature shows flucloxacillin used for joint infections in RA patients, a methotrexate interaction study (no clinically significant interaction), and adverse event reports. None shows efficacy against RA itself.
- **Leprosy, Prinzmetal angina, brachydactyly-syndactyly syndrome, colobomatous microphthalmia-rhizomelic dysplasia syndrome, antithrombin deficiency type 2, factor 5 excess with spontaneous thrombosis**: prediction only, with no trials or literature.
- **Thrombotic disease (0.9967)**: the papers retrieved concern *S. aureus* infections and an adverse event with a different drug, and are not repurposing evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41884366](https://pubmed.ncbi.nlm.nih.gov/41884366/) | 2026 | Case report | Case Reports in Ophthalmology | Gonococcal dacryoadenitis, a rare lacrimal gland complication of hyperacute bacterial conjunctivitis caused by *N. gonorrhoeae*. Does not involve flucloxacillin |

For context, the literature on the second-ranked prediction (rheumatoid arthritis) is limited to safety and pharmacology findings:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8866922](https://pubmed.ncbi.nlm.nih.gov/8866922/) | 1996 | Clinical pharmacology study | Br J Clin Pharmacol | No clinically significant pharmacokinetic interaction between flucloxacillin and methotrexate in 10 RA patients |
| [8610477](https://pubmed.ncbi.nlm.nih.gov/8610477/) | 1995 | Case report (adverse event) | Acta Haematol | Agranulocytosis in an RA patient on long-term flucloxacillin, with relapse on re-challenge |
| [40755703](https://pubmed.ncbi.nlm.nih.gov/40755703/) | 2025 | Case report (adverse event) | Cureus | Fatal SJS/TEN linked to doxycycline or flucloxacillin in a 77-year-old woman |

---

<!-- review:begin za-lt-20261225-flucloxacillin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Flucloxacillin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT02814916](https://clinicaltrials.gov/study/NCT02814916) | Dalbavancin for the Treatment of Acute Bacterial Skin and Skin Structure Infections in Children, Known or Suspected to be Caused by Susceptible Gram-p… | Phase 3 | Completed | 199 | Peermed Clinical Trial Centre /ID# 235514 · Mzansi Ethical Research Center /ID# 236480 | 2017-03-30 – 2024-01-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-flucloxacillin-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 44/20.1.2/0816 | Flucloxacillin 250 oethmaan | capsule | Valid |
| A40/20.1.2/0285 | Flupen | capsule | Valid |
| A50/2.6.5/0687 | Septapen | tablet | Valid (status not confirmed by SAHPRA) |
| T/20.1.2/33 | Sandoz flucloxacillin | capsule | Valid |
| 27/20.1.2/0106 | Macropen | capsule | Valid |

Showing 5 of 21 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status was not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-flucloxacillin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "A sixth registration, 27/20.1.2/0107 (Macropen s, suspension), is also valid. All six registrations are single-ingredient products. Essential Medicines List status was not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-flucloxacillin-1 -->

---

<!-- review:begin za-lf-20261225-flucloxacillin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Flucloxacillin the data hold 21 registrations, of which 13 are current and 8 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 9 |
| Dosage form | suspension | 3 |
| Dosage form | tablet | 1 |
| Pharmacological classification | 20.1.2 Penicillins | 12 |
| Formulation | Single-ingredient product | 8 |
| Formulation | Combination product | 5 |
| Registration holder | Viatris South Africa (Pty) Ltd | 5 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 2 |
| Registration holder | Oethmaan Biosims (Pty) Ltd | 1 |
| Registration holder | Dezzo Trading 392 (Pty) Ltd | 1 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 1 |
| Registration holder | Other items: 2 | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 13 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-flucloxacillin-1 -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

Published case reports found while searching for repurposing evidence describe serious adverse reactions, including agranulocytosis with long-term use and severe cutaneous reactions (SJS/TEN). These are individual reports and do not replace the PI.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted conjunctivitis indication rests on a model score alone. There are no registered trials, and the single publication concerns a different pathogen and site. The package insert safety data are also missing, so safety screening cannot yet proceed.

**To proceed, the following is needed:**
- SAHPRA package insert (warnings, contraindications and approved indications), obtained and reviewed
- Mechanism of action data for flucloxacillin
- Evidence specific to flucloxacillin in bacterial conjunctivitis, such as susceptibility data for common ocular pathogens and any trials
- Assessment of route suitability, since the registered products are oral (tablet, capsule, suspension) and the predicted indication would typically require topical ocular delivery
- Consolidation of the duplicate conjunctivitis entries in the prediction list

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "A sixth registration, 27/20.1.2/0107 (Macropen s, suspension), is also valid. All six registrations are single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Removed: "under six SAHPRA registrations" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 13 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

