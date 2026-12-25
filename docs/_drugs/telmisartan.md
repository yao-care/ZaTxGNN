---
layout: default
title: Telmisartan
parent: Model Prediction Only (L5)
nav_order: 437
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "TELMISARTAN"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
description: "Telmisartan: predicted new indication Prinzmetal angina (evidence level L5). In South Africa: 135 SAHPRA registrations (127 valid)"
---

# Telmisartan
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Telmisartan: Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Telmisartan is an angiotensin receptor blocker (ARB) originally used to treat hypertension and to reduce stroke and cerebrovascular risk.
The TxGNN model's top-ranked prediction is **Prinzmetal angina**, but **no clinical trials and no publications** were found for it, so this is a model prediction only.
The best-supported candidate among the top ten is **intracerebral hemorrhage**, which has **1 completed Phase 3 trial (a combination pill)** and **12 publications**. Because the trial intervention is a combination, its results cannot be attributed to telmisartan alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 127 of 135; 8 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 135 (valid: 127, of which 8 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

**Other top-ranked predictions with evidence (for context):**

| Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|------|------|------|------|
| Cerebral artery occlusion | 0.9995 | L2 | Research question |
| Intracerebral hemorrhage | 0.9993 | L5 | Research question |
| Pulmonary hypertension owing to lung disease and/or hypoxia | 0.9993 | L5 | Hold |

The remaining predictions (brain stem infarction, ABri amyloidosis, pulmonary hypertension with unclear multifactorial mechanism, malignant renovascular hypertension, malignant hypertensive renal disease, Braddock syndrome) have no trials or literature and sit at L5 (Hold).

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for telmisartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the reninangiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10), label version 2026-11-02; accessed 2026-11-19.) Based on known pharmacology, telmisartan blocks the angiotensin II type 1 (AT1) receptor, and preclinical studies also describe partial PPARγ agonism. Its efficacy in hypertension and cardiovascular risk reduction is established.

For **Prinzmetal angina** (coronary vasospasm), a plausible link exists through ARB-mediated vasodilation and endothelial effects. However, nothing in the data compiled for this report supports it, so it should be regarded as a hypothesis only.

The cerebrovascular predictions are more coherent. Telmisartan's original indications already include stroke-related conditions, so **cerebral artery occlusion** and **intracerebral hemorrhage** are largely extensions of an existing indication area rather than independent repurposing discoveries. Animal studies of cerebral ischaemia report reduced infarct volume, oxidative stress and inflammation, with a proposed PPARγ-mediated neuroprotective pathway. In intracerebral hemorrhage, the benefit is likely driven mainly by blood pressure lowering, with possible added anti-inflammatory effects.

---

## Clinical Trial Evidence

No trials are registered for Prinzmetal angina. Currently no related clinical trials registered for the top-ranked prediction.

For the better-supported predictions:

**Intracerebral hemorrhage**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02699645](https://clinicaltrials.gov/study/NCT02699645) | Phase 3 | Completed | 1671 | TRIDENT: low-dose triple-pill BP-lowering strategy vs standard care for preventing recurrent stroke after ICH. Combination pill, not telmisartan alone |
| [NCT03783754](https://clinicaltrials.gov/study/NCT03783754) | NA | Terminated | 4 | TRIDENT MRI sub-study; too small to interpret |
| [NCT03785067](https://clinicaltrials.gov/study/NCT03785067) | Phase 3 | Terminated | 1 | TRIDENT cognitive sub-study (memory decline); too small to interpret |

**Cerebral artery occlusion**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01075698](https://clinicaltrials.gov/study/NCT01075698) | Phase 4 | Completed | 1228 | Open-label (PROBE) trial of telmisartan vs ordinary therapy in high-risk hypertensive patients, looking at biomarkers and cardiovascular events; outcomes not provided |
| [NCT03783754](https://clinicaltrials.gov/study/NCT03783754) | NA | Terminated | 4 | TRIDENT MRI sub-study; uninformative |
| [NCT03785067](https://clinicaltrials.gov/study/NCT03785067) | Phase 3 | Terminated | 1 | TRIDENT cognitive sub-study; uninformative |

No SANCTR or PACTR identifiers were found in the data compiled for this report.

---

## Literature Evidence

No publications were found for Prinzmetal angina. Currently no related literature available for the top-ranked prediction.

**Intracerebral hemorrhage (selected)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42019018](https://pubmed.ncbi.nlm.nih.gov/42019018/) | 2026 | RCT report | N Engl J Med | Triple low-dose antihypertensive single pill after ICH (TRIDENT); results not verifiable from the data available here |
| [34994269](https://pubmed.ncbi.nlm.nih.gov/34994269/) | 2022 | Trial protocol | Int J Stroke | TRIDENT rationale and design |
| [24636673](https://pubmed.ncbi.nlm.nih.gov/24636673/) | 2014 | RCT secondary analysis | Int J Stroke | Ischaemic and haemorrhagic stroke recurrence by race-ethnic group in PRoFESS |
| [17538008](https://pubmed.ncbi.nlm.nih.gov/17538008/) | 2007 | Preclinical | J Pharmacol Exp Ther | AT1 blockade with telmisartan reduced apoptosis, inflammation and oxidative stress in rat ICH |
| [27078703](https://pubmed.ncbi.nlm.nih.gov/27078703/) | 2016 | Preclinical | Neurol Res | Telmisartan reduced oxidative stress and vasospasm after subarachnoid haemorrhage in animals |

**Cerebral artery occlusion (selected)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19604102](https://pubmed.ncbi.nlm.nih.gov/19604102/) | 2009 | Preclinical | J Neurotrauma | Telmisartan reduced infarct volume and peri-infarct cPLA2 in rat MCAO |
| [32992165](https://pubmed.ncbi.nlm.nih.gov/32992165/) | 2020 | Preclinical | J Stroke Cerebrovasc Dis | PPARγ activation by telmisartan inhibited Egr-1 and reduced brain injury |
| [24650592](https://pubmed.ncbi.nlm.nih.gov/24650592/) | 2014 | Preclinical | Pharmacol Biochem Behav | Non-hypotensive telmisartan plus nimodipine gave synergistic neuroprotection |
| [21901125](https://pubmed.ncbi.nlm.nih.gov/21901125/) | 2011 | Preclinical | PLoS One | Telmisartan, ramipril and their combination in rat stroke models |
| [41341617](https://pubmed.ncbi.nlm.nih.gov/41341617/) | 2025 | Preclinical | Toxicol Rep | Telmisartan attenuated cerebral ischaemia-reperfusion neurotoxicity via Nrf2/HO-1 |

For cerebral artery occlusion, all retrieved studies are animal studies. For pulmonary hypertension owing to lung disease and/or hypoxia, the literature is indirect (mouse intermittent-hypoxia models and high-altitude blood pressure studies) and does not evaluate pulmonary hypertension in humans.

---

<!-- review:begin za-lt-20261225-telmisartan-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Telmisartan is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00153101](https://clinicaltrials.gov/study/NCT00153101) | Effectiveness and Safety of Ramipril Alone Compared With Telmisartan Alone and in Combination With Ramipril in Patients at High Risk for Cardiovascula… | Phase 4 | Completed | 31546 | 502.373.1553 Boehringer Ingelheim Investigational Site · 502.373.1552 Boehringer Ingelheim Investigational Site · 502.373.1550 Boehringer Ingelheim Investigational Site and 12 more | 2001-11 |
| [NCT00240474](https://clinicaltrials.gov/study/NCT00240474) | A Comparison of Telmisartan + Hydrochlorothiazide With Amlodipine + Hydrochlorothiazide in the Control of Blood Pressure in Older Patients With Predom… | Phase 4 | Completed | 1000 | Boehringer Ingelheim Investigational Site | 2002-12 – 2004-03 |
| [NCT00274612](https://clinicaltrials.gov/study/NCT00274612) | Prospective Randomised Investigation of the Safety and Efficacy of Micardis® vs Ramipril Using ABPM | Phase 4 | Completed | 801 | Boehringer Ingelheim Investigational Site · Health Emporium · 1 Military Hospital | 2002-10 – 2003-11 |
| [NCT00316095](https://clinicaltrials.gov/study/NCT00316095) | Combination of Telmisartan and Simvastatin in the Treatment of Hypertension and Hypercholesterolemia | Phase 3 | Completed | 1695 | Boehringer Ingelheim Investigational Site | 2006-04 – 2007-08 |
| [NCT00281580](https://clinicaltrials.gov/study/NCT00281580) | Telmisartan (Micardis) and Amlodipine (Norvasc) - Factorial Design Study for the Treatment of Hypertension | Phase 3 | Completed | 1461 | 1235.1.314 Boehringer Ingelheim Investigational Site · 1235.1.302 Boehringer Ingelheim Investigational Site · 1235.1.306 Boehringer Ingelheim Investigational Site and 11 more | 2006-04 |
| [NCT00558428](https://clinicaltrials.gov/study/NCT00558428) | Telmisartan/Amlodipine (80/5) vs. Telmisartan/Amlodipine (40/5) vs. Amlodipine 10 or 5 in Resistant Hypertension | Phase 3 | Completed | 1098 | 1235.5.27003 Boehringer Ingelheim Investigational Site · 1235.5.27006 Boehringer Ingelheim Investigational Site · 1235.5.27009 Boehringer Ingelheim Investigational Site and 6 more | 2007-10 |
| [NCT00614380](https://clinicaltrials.gov/study/NCT00614380) | Open Label Study Telmisartan and Amlodipine in Hypertension | Phase 3 | Completed | 976 | 1235.7.27003 Boehringer Ingelheim Investigational Site · 1235.7.27006 Boehringer Ingelheim Investigational Site · 1235.7.27009 Boehringer Ingelheim Investigational Site and 7 more | 2008-01 |
| [NCT00239369](https://clinicaltrials.gov/study/NCT00239369) | Telmisartan80/HCTZ25 Versus Telmisartan80/HCTZ12.5 in Hypertension Not Responding to Telmisartan80/HCTZ12.5 | Phase 3 | Completed | 713 | Boehringer Ingelheim Investigational Site | 2005-10 – 2006-08 |
| [NCT00877929](https://clinicaltrials.gov/study/NCT00877929) | Telmisartan Fixed Dose Combination vs Amlodipine in Hypertensive Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 706 | 1235.21.27005 Boehringer Ingelheim Investigational Site · 1235.21.27007 Boehringer Ingelheim Investigational Site · 1235.21.27004 Boehringer Ingelheim Investigational Site and 4 more | 2009-02 |
| [NCT00267943](https://clinicaltrials.gov/study/NCT00267943) | Open-label Follow-up Trial of Fixed Dose Combination of Telmisartan + Hydrochlorothiazide in Hypertensive Patients | Phase 3 | Completed | 639 | Boehringer Ingelheim Investigational Site | 2006-01 – 2007-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-telmisartan-1 -->

## South Africa Market Information

Telmisartan is marketed in South Africa. Approved indication text and manufacturer details were not available in the data compiled for this report. Essential Medicines List (EML) status could not be determined from the available data.

<!-- review:begin za-lic-20261105-telmisartan-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Telmisartan is marketed in South Africa with 17 valid registrations (all valid, none cancelled). Approved indication text and manufacturer details were not available in the data compiled for this report." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-telmisartan-1 -->

<!-- review:begin za-lic-20261105-telmisartan-2 -->

> **Review correction (2026-11-05)**: Originally stated: "The remaining 12 registrations include fixed-dose combinations with hydrochlorothiazide or amlodipine (e.g. Telpres Plus, Stytem, Co-pritor, Co-Telza, Amtelip, Ticarda Plus)." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-telmisartan-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 33/7.1.3/0020 | Micardis | tablet | Valid |
| 33/7.1.3/0021 | Micardis | tablet | Valid |
| 33/7.1.3/0022 | Pritor | tablet | Valid |
| 33/7.1.3/0023 | Pritor | tablet | Valid |
| 45/7.1.3/0606 | Mizart | tablet | Valid |

Showing 5 of 135 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-telmisartan-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Telmisartan the data hold 135 registrations, of which 127 are current and 8 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 103 |
| Dosage form | Fct | 15 |
| Dosage form | Tabs | 4 |
| Dosage form | uncoated tablet | 3 |
| Dosage form | solution | 2 |
| Pharmacological classification | 7.1.3 Other hypotensives | 50 |
| Pharmacological classification | Not Indicated | 4 |
| Pharmacological classification | 5.3 Cholinomimetics (cholinergics) | 2 |
| Formulation | Combination product | 75 |
| Formulation | Single-ingredient product | 52 |
| Registration holder | Ingelheim Pharmaceuticals (Pty) Ltd û Ferndale | 12 |
| Registration holder | Innovata Pharmaceuticals | 12 |
| Registration holder | Pharma Dynamics (Pty) Ltd | 8 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 8 |
| Registration holder | Cipla Medpro (Pty) Ltd | 8 |
| Registration holder | Other items: 18 | 71 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 127 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-telmisartan-1 -->

## Safety Considerations

**Contraindications / conditions of concern.** No label-based warnings or contraindications were available. The knowledge graph links telmisartan to caution or contraindication in the following conditions, which are not label text and should be checked against the SAHPRA-approved Professional Information (PI):
- Hepatic: liver failure, liver disease, hepatic coma and encephalopathy, cholestasis (including familial and benign recurrent forms), gallbladder disease, pancreatitis
- Renal: kidney disease, anuria, renal artery obstruction, nephrocalcinosis
- Metabolic: potassium deficiency, diabetes mellitus, diabetic ketoacidosis, hyperuricaemia, gout, hypercalcaemia, hyperparathyroidism, phosphorus metabolism disorders
- Other: hypotensive disorder, systemic lupus erythematosus (including paediatric), neonatal jaundice, pyoureter

Several of these likely reflect the hydrochlorothiazide-containing combination products. Renal artery stenosis is particularly relevant to the renovascular hypertension predictions.

**Drug interactions.** The interaction screen returned 100 interactions in total; examples from the first 20 are listed:
- **Major:** potassium citrate and potassium bicarbonate (risk of hyperkalaemia)
- **Moderate:** corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), acetylsalicylic acid, SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin), insulin (human, aspart), exenatide, bupropion, morphine, dronabinol, and bowel-preparation agents (sodium sulfate, picosulfuric acid, polyethylene glycol with electrolytes)

Refer to the SAHPRA-approved PI for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold** (for the top-ranked prediction, Prinzmetal angina)

**Rationale:**
- Prinzmetal angina is supported by a model score alone, with no trials or literature (L5). Cerebral artery occlusion and intracerebral hemorrhage are better supported (L2) but are largely extensions of telmisartan's existing stroke-related indication. The Phase 3 TRIDENT trial tested a triple-pill combination, so benefit cannot be attributed to telmisartan, and the animal data have not been confirmed in humans.
- These two cerebrovascular candidates may be pursued as research questions rather than as new indications.

**To proceed, the following is needed:**
- SAHPRA PI warnings and contraindications, which is a blocking gap for safety screening
- Detailed mechanism of action data
- Verification of the TRIDENT results (NCT02699645, PMID 42019018) and whether they support telmisartan-containing therapy
- For Prinzmetal angina, any clinical or mechanistic evidence
- Approved indication text and EML status for the South African registrations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 17 valid registrations (all valid, none cancelled)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "The remaining 12 registrations include fixed-dose combinations with hydrochlorothiazide or amlodipine (e.g. Telpres Plus, Stytem, Co-pritor," | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10) |
| 2026-12-25 | Registration facts for South Africa (counted over 127 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

