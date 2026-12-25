---
layout: default
title: Naproxen
parent: Model Prediction Only (L5)
nav_order: 337
drugbank_id: DB00788
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "NAPROXEN"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome"]
description: "Naproxen: predicted new indication Brachydactyly-syndactyly syndrome (evidence level L5). In South Africa: 39 SAHPRA registrations (25 valid)"
---

# Naproxen
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Naproxen: Brachydactyly-syndactyly syndrome
{: .text-alpha }

## One-Sentence Summary

Naproxen is a non-steroidal anti-inflammatory drug (NSAID) originally used for inflammatory and musculoskeletal conditions such as rheumatoid arthritis, osteoarthritis, gout, bursitis, tendinitis and migraine.
The TxGNN model predicts it may be effective for **brachydactyly-syndactyly syndrome**,
but there are **no clinical trials and no publications** supporting this prediction, so it remains a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Brachydactyly-syndactyly syndrome |
| TxGNN Prediction Score | 0.9935 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 25 of 39) |
| Number of SAHPRA Registrations | 39 (valid: 25) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for naproxen: "Naproxen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of NAPRELAN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893), label version 2026-01-08; accessed 2026-11-19.) Naproxen is generally known as a non-selective COX-1/COX-2 inhibitor, which reduces prostaglandin-mediated inflammation and pain. This general pharmacology is background knowledge and was not part of the supplied record.

Brachydactyly-syndactyly syndromes are congenital limb malformations with developmental or genetic origins. Reducing inflammation through prostaglandin inhibition would not be expected to correct a structural skeletal defect. **No mechanistic link is supported by the available data.**

The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between this condition and related diseases, such as the musculoskeletal terms among naproxen's original indications, not biological evidence. Prenatal NSAID exposure is also a safety concern, not a therapeutic rationale.

Other top-ranked predictions show the same pattern (all L5, no trials, no literature, no mechanistic link):

| Rank | Predicted Disease | TxGNN Score |
|------|------|------|
| 2 | Colobomatous microphthalmia-rhizomelic dysplasia syndrome | 0.9922 |
| 3 | Acromesomelic dysplasia, Hunter-Thompson type | 0.9917 |
| 4 | Brachyolmia-amelogenesis imperfecta syndrome | 0.9906 |

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin za-lt-20261225-naproxen-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Naproxen is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00807846](https://clinicaltrials.gov/study/NCT00807846) | A Study To Evaluate The Effects Of Celecoxib (Celebrex®) Or Naproxen On Blood Pressure In Pediatric Subjects | Phase 4 | Completed | 201 | Clinical Research Unit | 2009-09 – 2012-12 |
| [NCT03161093](https://clinicaltrials.gov/study/NCT03161093) | A Study to Determine the Safety and the Efficacy of Fasinumab Compared to Placebo and Naproxen for Treatment of Adults With Pain From Osteoarthritis o… | Phase 3 | Completed | 3307 | Tread Research-Tygerberg Hospital · Welkom Clinical trial Centre · Wits Clinical Research and 16 more | 2017-08-17 – 2021-08-27 |
| [NCT01343303](https://clinicaltrials.gov/study/NCT01343303) | A Multiple Dose Study to Evaluate the Safety, Tolerability, Pharmacokinetics, and Pharmacodynamics of JNJ-39439335 in Patients With Osteoarthritis | Phase 1 | Completed | 43 | George | 2011-03 – 2011-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-naproxen-1 -->

## South Africa Market Information

Naproxen is marketed in South Africa. Approved indication text and manufacturer details were not available in the data compiled for this report. Essential Medicines List (EML) status was not available either.

<!-- review:begin za-lic-20261105-naproxen-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Naproxen is marketed in South Africa with 6 valid single-ingredient registrations. Approved indication text and manufacturer details were not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-naproxen-1 -->

<!-- review:begin za-lic-20261105-naproxen-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Note: Dormicum is listed under naproxen in the compiled registration data, but it is a brand name usually associated with midazolam and is an injection. This entry should be verified against the SAHPRA register before being relied upon." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-naproxen-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/3.1/0437 | Nafasol ec-250 | tablet | Valid |
| 27/3.1/0438 | Nafasol ec | tablet | Valid |
| 27/3.1/0534 | Be-Tabs Naproxen | tablet | Valid |
| 28/3.1/0038 | Napinflam | tablet | Valid |
| 28/3.1/0044 | Naproscript | tablet | Valid |
| 30/3.1/0374 | Synflex | tablet | Valid |

Showing 6 of 39 registrations (valid registrations first).

<!-- licenses:end -->

Available routes: oral (tablet) and injectable (injection).

---

<!-- review:begin za-lf-20261225-naproxen-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Naproxen the data hold 39 registrations, of which 25 are current and 14 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 22 |
| Dosage form | suppository | 1 |
| Pharmacological classification | 3.1 Antirheumatics (anti-inflammatory agents) | 24 |
| Pharmacological classification | 2.7 Antipyretics or antipyretic and anti-inflammatory analgesics | 1 |
| Formulation | Single-ingredient product | 20 |
| Formulation | Combination product | 5 |
| Registration holder | Pharmacare Limited û Woodmead | 5 |
| Registration holder | Ascendis Pharma (Pty) Ltd | 4 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 3 |
| Registration holder | Oethmaan Biosims (Pty) Ltd | 2 |
| Registration holder | Biotech Laboratories (Pty) Ltd | 2 |
| Registration holder | Other items: 7 | 9 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 25 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-naproxen-1 -->

## Safety Considerations

Package-insert warnings and contraindications were not available. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

**Knowledge-graph contraindication signals** (from drug-disease contraindication edges, not label text):
- Cardiovascular: hypertension, congestive heart failure, coronary artery disease, myocardial infarction, stroke and cerebrovascular disorders
- Hepatic and renal: liver disease and failure, kidney disease
- Haematological: blood coagulation disease, anaemia, hemoglobinopathy
- Other: epilepsy, diabetes mellitus, diabetic ketoacidosis, osteoporosis, obesity, gallbladder disease, benign prostatic hyperplasia, substance abuse/dependence

**Drug interactions** (DDInter; 100 interactions recorded, the 20 shown below were all rated Moderate):
- Acid-suppressing agents: famotidine, ranitidine, cimetidine, rabeprazole, dexlansoprazole
- Corticosteroids: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide
- Antidiabetic agents: metformin, chlorpropamide
- Other NSAIDs and aminosalicylates: acetylsalicylic acid, mesalazine, balsalazide
- Others: aprepitant, potassium citrate, potassium bicarbonate, picosulfuric acid, polyethylene glycol (3350 with electrolytes)

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests solely on a model score. There are no clinical trials or publications, and no plausible mechanism by which an NSAID would modify a congenital skeletal malformation. The safety profile also includes concerns, notably prenatal NSAID exposure.

**To proceed, the following is needed:**
- SAHPRA package insert warnings and contraindications (a blocking gap for safety screening)
- Verified mechanism of action data from DrugBank
- A biological rationale linking COX inhibition to the pathology of brachydactyly-syndactyly syndrome
- Any preclinical or clinical evidence in the predicted condition
- Verification of the Dormicum registration entry against the SAHPRA register

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 6 valid single-ingredient registrations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Note: Dormicum is listed under naproxen in the compiled registration data, but it is a brand name usually associated with midazolam and is a" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893) |
| 2026-12-25 | Registration facts for South Africa (counted over 25 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

