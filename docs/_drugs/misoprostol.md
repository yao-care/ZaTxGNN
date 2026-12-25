---
layout: default
title: Misoprostol
parent: Model Prediction Only (L5)
nav_order: 328
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Misoprostol: predicted new indication Amenorrhea (evidence level L5). Approved use: Not available"
monitor_inn: "MISOPROSTOL"
predicted_indications: ["amenorrhea (disease)", "atypical coarctation of aorta"]
---

# Misoprostol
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

## Misoprostol: From Its Registered Use (Indication Text Not Available) to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Misoprostol is a prostaglandin E1 analogue, registered in South Africa as single-ingredient tablets (for example Cytotec) and in combination products (for example Arthrotec). The registered indication text is not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **amenorrhea**, but there are **no registered clinical trials** and only **7 publications** retrieved. These concern pregnancy termination and uterine bleeding rather than treatment of amenorrhea itself, so the prediction is supported by **model output only**.

<!-- review:begin za-lic-20261124b-misoprostol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "registered in South Africa in combination tablets (Arthrotec and Arthrotec 50)." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-misoprostol-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (the SAHPRA registration entries contain no indication text) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9964 |
| Evidence Level | L5 (no clinical trials; the retrieved literature is indirect, so the data provide no direct evidence for amenorrhea) |
| South Africa Market Status | Marketed (valid licences: 6 of 7) |
| Number of SAHPRA Registrations | 7 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for diclofenac sodium and misoprostol (a combination product containing misoprostol): "Misoprostol Misoprostol is a synthetic PGE1 analog with gastric antisecretory and mucosal protective properties. Misoprostol can increase bicarbonate and mucus production, but it has been shown at doses 200 mcg and above that are also antisecretory." ([DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3), label version 2026-08-31; accessed 2026-11-19.) Based on general pharmacological knowledge, misoprostol is a prostaglandin E1 analogue that causes uterine contraction and cervical ripening.

The retrieved literature concerns medical abortion, missed abortion and abnormal uterine bleeding. Amenorrhea appears in these papers mainly as clinical context (for example, "amenorrhea ≤35 days" describing early pregnancy), not as a condition being treated. The link between misoprostol and amenorrhea is therefore **indirect**.

A plausible but unproven idea is that misoprostol might induce uterine evacuation or withdrawal bleeding in selected pregnancy-related amenorrhea. That is a different clinical goal from treating amenorrhea as a disorder. The very high TxGNN score is a computational prediction only and should not be read as clinical support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of these papers tests misoprostol as a treatment for amenorrhea. They are listed for context only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27678099](https://pubmed.ncbi.nlm.nih.gov/27678099/) | 2017 | RCT | Reprod Sci | 744 women with ultra-early pregnancy (amenorrhea ≤35 days) received low-dose mifepristone with hospital-administered vs self-administered misoprostol for medical abortion |
| [25394644](https://pubmed.ncbi.nlm.nih.gov/25394644/) | 2015 | RCT (dose-ranging) | Reprod Sci | 2,500 women with ultra-early pregnancy received mifepristone 50–150 mg followed by oral misoprostol 200 µg; primary endpoint was complete abortion without surgery |
| [26405260](https://pubmed.ncbi.nlm.nih.gov/26405260/) | 2015 | Cohort | Hum Reprod | Low-dose mifepristone plus misoprostol before expected menstruation, studied for preventing unintended pregnancy |
| [29974571](https://pubmed.ncbi.nlm.nih.gov/29974571/) | 2018 | Cohort | J Obstet Gynaecol Res | Safety and efficacy of low-dose mifepristone with self-administered misoprostol for early pregnancy termination |
| [1486304](https://pubmed.ncbi.nlm.nih.gov/1486304/) | 1992 | Review | BMJ | Medical management of missed abortion and anembryonic pregnancy |
| [26001691](https://pubmed.ncbi.nlm.nih.gov/26001691/) | 2015 | Review | J Obstet Gynaecol Can | Endometrial ablation in the management of abnormal uterine bleeding |
| [37113350](https://pubmed.ncbi.nlm.nih.gov/37113350/) | 2023 | Case report | Cureus | Acute fatty liver of pregnancy in a woman presenting with amenorrhea; not a misoprostol treatment study |

<!-- review:begin za-lt-20261225-misoprostol-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Misoprostol is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00124540](https://clinicaltrials.gov/study/NCT00124540) | Misoprostol for Preventing Postpartum Hemorrhage | N/A | Completed | 1200 | Tembisa Hospital · Rob Ferreira Hospital · Dora Nginza Hospital | 2005-08 – 2007-10 |
| [NCT01597726](https://clinicaltrials.gov/study/NCT01597726) | Cervical Priming Before Dilation & Evacuation | N/A | Completed | 159 | Tygerberg Hospital | 2012-05 – 2013-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-misoprostol-1 -->

## South Africa Market Information

The data compiled for this report do not include indication text, manufacturer details or Essential Medicines List (EML) status.

<!-- review:begin za-lic-20261105-misoprostol-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient entries. The data compiled for this report do not include indication text, manufacturer details or Essential Medicines List (EML) status." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-misoprostol-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| S/11.10/392 | Misoprostol pfizer (cytotec) | tablet | Valid |
| 32/3.1/0353 | Arthrotec | tablet | Valid |
| 54/21.12/0619 | Medabon Co | Kit | Valid |
| 55/11.10/0503 | Acemiso | tablet | Valid |
| 55/21.12/0760 | Acegyne | tablet | Valid |

Showing 5 of 7 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-misoprostol-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Misoprostol the data hold 7 registrations, of which 6 are current and 1 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 5 |
| Dosage form | Kit | 1 |
| Pharmacological classification | 11.10 Others | 1 |
| Pharmacological classification | 3.1 Antirheumatics (anti-inflammatory agents) | 1 |
| Pharmacological classification | 21.12 Hormone inhibitors and | 1 |
| Formulation | Single-ingredient product | 4 |
| Formulation | Combination product | 2 |
| Registration holder | Ruby Pharmaceuticals (Pty) Ltd | 3 |
| Registration holder | Pfizer Laboratories (Pty) Ltd | 2 |
| Registration holder | Ranbaxy Pharmaceutical (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 6 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-misoprostol-1 -->

## Safety Considerations

**Contraindications suggested by the knowledge graph.** These come from the TxGNN knowledge graph (drug–disease contraindication links), not from the label text, so they must be checked against the SAHPRA Professional Information (PI). Listed conditions include:
- Cardiovascular: hypertension, congestive heart failure, myocardial infarction, stroke and cerebrovascular disorders, coronary thrombosis, heart disease
- Hepatic: liver failure, liver disease, drug-induced liver injury, gallbladder disease
- Gastrointestinal: inflammatory bowel disease, active peptic ulcer disease
- Respiratory: asthma (including intrinsic and allergic asthma)
- Haematological: blood coagulation disease, hemoglobinopathy, anaemia (including macrocytic anaemia)
- Other: substance abuse/dependence, non-infectious meningitis

**Drug interactions.** 100 interactions were found in the DDInter database. The main ones among those retrieved:
- **Major:** dinoprostone (topical)
- **Moderate:** magnesium-containing antacids (magnesium oxide, magnesium carbonate, magnesium hydroxide, magaldrate) and quinapril
- **Minor:** sodium citrate, aluminium hydroxide, calcium carbonate, sodium bicarbonate and naproxen

**Pregnancy.** Misoprostol has uterotonic activity and is contraindicated in pregnancy. First-trimester exposure has been associated with congenital anomalies. This matters for any use in women of reproductive age with amenorrhea, since pregnancy is a common cause and must be excluded first.

The SAHPRA package insert warnings and contraindications were not available for this report. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The 0.9964 TxGNN score has no direct clinical support. There are no registered trials, and the retrieved literature concerns pregnancy termination rather than treating amenorrhea. The safety profile, especially pregnancy-related risks, also works against this use. Because the SAHPRA label warnings could not be reviewed, safety screening cannot proceed.

**To proceed, the following is needed:**
- Download and review the SAHPRA package inserts for Arthrotec and Arthrotec 50 (warnings, contraindications and approved indications)
- Mechanism of action data from DrugBank
- A defined clinical rationale: which type of amenorrhea, and what treatment goal (for example, withdrawal bleeding vs uterine evacuation)
- Controlled clinical evidence for the amenorrhea indication
- A pregnancy-exclusion and contraception strategy for women of reproductive age
- Clarification of whether the registered Arthrotec products (which contain a second active ingredient) are appropriate for any investigation, or whether a single-ingredient misoprostol product would be needed

*Note on the second prediction (atypical coarctation of aorta, score 0.9930):* there is no clinical or literature evidence (L5), and the safety signal runs in the opposite direction. The decision for this prediction is also **Hold**.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient entries" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3) |
| 2026-11-24 | Corrected: "registered in South Africa in combination tablets (Arthrotec and Arthrotec 50)." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 6 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

