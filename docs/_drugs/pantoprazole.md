---
layout: default
title: Pantoprazole
parent: Model Prediction Only (L5)
nav_order: 363
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "PANTOPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Pantoprazole: predicted new indication Duodenal obstruction (evidence level L5). In South Africa: 84 SAHPRA registrations (66 valid)"
---

# Pantoprazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Pantoprazole: Duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Pantoprazole is a proton pump inhibitor (PPI) originally used for peptic ulcer disease, gastro-oesophageal reflux disease (GORD), oesophagitis and Zollinger-Ellison syndrome.
This prediction is largely on-label or closely related to existing uses, so it is better seen as confirmation than as true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Duodenal obstruction |
| TxGNN Prediction Score | 0.9921 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 66 of 84; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 84 (valid: 66, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Proceed with Guardrails |

Other predictions in the data compiled for this report:

| Rank | Predicted Indication | Score | Evidence Level | Recommendation |
|---|---|---|---|---|
| 5 | Duodenal obstruction | 0.9921 | L5 | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pantoprazole: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), label version 2026-11-06; accessed 2026-11-19.) Based on the literature retrieved, pantoprazole is a substituted benzimidazole PPI. It accumulates in the acidic compartment of the parietal cell, is acid-activated, and irreversibly inhibits the gastric H+/K+ ATPase (proton pump). This blocks the final step of acid secretion.

Peptic ulcers are acid-dependent, so suppressing acid allows healing and reduces recurrence. Because this is the same mechanism behind the drug's established peptic ulcer indication, the top prediction is on-label or closely related rather than a new therapeutic area.

The lower-ranked predictions are weaker. Peptic ulcer perforation and gastrojejunal ulcer are plausible only as acid-suppression adjuncts, and the retrieved literature is mostly about general ulcer disease or stress ulcer prophylaxis. For duodenal obstruction, the cause is typically mechanical and there is no clear mechanistic link. Its high model score is not supported by clinical evidence.

## Clinical Trial Evidence

Trials are listed from the top-ranked prediction and the closely related duodenal ulcer prediction (which carries the broader trial set).

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Phase 3 | Completed | 323 | Ilaprazole vs pantoprazole triple therapy for 7 days for H. pylori eradication in gastric/duodenal ulcer; multicentre, double-blind, active-controlled |
| [NCT00374101](https://clinicaltrials.gov/study/NCT00374101) | Phase 3 | Completed | 450 | High vs standard dose PPI after endoscopic therapy for bleeding peptic ulcers; high dose was not better |
| [NCT00261300](https://clinicaltrials.gov/study/NCT00261300) | Phase 3 | Completed | 100 | Long-term pantoprazole in chronic acid-peptic complaints |
| [NCT00843063](https://clinicaltrials.gov/study/NCT00843063) | Phase 4 | Completed | 161 | Famotidine vs pantoprazole to prevent recurrent aspirin-induced ulcer/erosion |
| [NCT02551744](https://clinicaltrials.gov/study/NCT02551744) | Not applicable | Completed | 101 | Pantoprazole vs famotidine to prevent recurrent ulcers in thienopyridine users |
| [NCT02467621](https://clinicaltrials.gov/study/NCT02467621) | Phase 4 | Completed | 3350 | SUP-ICU: PPI stress ulcer prophylaxis in critically ill adults |
| [NCT03998969](https://clinicaltrials.gov/study/NCT03998969) | Phase 3 | Completed | 70 | DA-5204 plus PPI vs PPI alone in GORD (indirect relevance) |
| [NCT00001191](https://clinicaltrials.gov/study/NCT00001191) | Phase 2 | Completed | Not reported | Oral omeprazole and IV pantoprazole in gastric acid hypersecretion (Zollinger-Ellison) |
| [NCT01182597](https://clinicaltrials.gov/study/NCT01182597) | Phase 3 | Unknown | 190 | Oral vs IV PPI in high-risk bleeding peptic ulcers after endoscopic haemostasis |
| [NCT00161096](https://clinicaltrials.gov/study/NCT00161096) | Phase 3 | Unknown | 276 | On-demand vs daily pantoprazole 20 mg in chronic users of acid suppression |

Two further trials (NCT00881413, NCT00839488) were withdrawn or terminated with no or very few participants and are not informative. No SANCTR or PACTR identifiers were available in the data compiled for this report.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7569755](https://pubmed.ncbi.nlm.nih.gov/7569755/) | 1995 | RCT | Scand J Gastroenterol | Pantoprazole vs ranitidine in acute duodenal ulcer |
| [7614102](https://pubmed.ncbi.nlm.nih.gov/7614102/) | 1995 | RCT | Eur J Gastroenterol Hepatol | Double-blind pantoprazole 40 mg vs omeprazole 20 mg in acute duodenal ulcer |
| [31054846](https://pubmed.ncbi.nlm.nih.gov/31054846/) | 2019 | RCT | Gastroenterology | Pantoprazole vs placebo for gastroduodenal events in rivaroxaban/aspirin users |
| [30354950](https://pubmed.ncbi.nlm.nih.gov/30354950/) | 2018 | RCT | N Engl J Med | Pantoprazole in ICU patients at risk of GI bleeding |
| [38252210](https://pubmed.ncbi.nlm.nih.gov/38252210/) | 2024 | Meta-analysis | Dig Dis Sci | Pantoprazole and vonoprazan performed well in preventing ulcer recurrence in low-dose aspirin users |
| [19837071](https://pubmed.ncbi.nlm.nih.gov/19837071/) | 2010 | RCT | Gastroenterology | Famotidine inferior to pantoprazole in preventing aspirin-related ulcer recurrence |
| [10638560](https://pubmed.ncbi.nlm.nih.gov/10638560/) | 2000 | Clinical study | Am J Gastroenterol | Pantoprazole vs ranitidine in duodenal ulcer, Brazilian population |
| [8882382](https://pubmed.ncbi.nlm.nih.gov/8882382/) | 1996 | Review | Drugs | Pantoprazole 40 mg superior to ranitidine and equivalent to omeprazole in short-term ulcer and oesophagitis treatment |
| [38222001](https://pubmed.ncbi.nlm.nih.gov/38222001/) | 2023 | Clinical study | World J Gastrointest Surg | Pantoprazole plus perforation repair for peptic ulcer; design to be confirmed |
| [24833934](https://pubmed.ncbi.nlm.nih.gov/24833934/) | 2012 | Review | Clin Med Insights Gastroenterol | Pantoprazole for peptic ulcer bleeding and rebleeding prevention |

<!-- review:begin za-lt-20261225-pantoprazole-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pantoprazole is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00325676](https://clinicaltrials.gov/study/NCT00325676) | Comparison of the Classical Healing Concept With the Complete Remission Concept After Treatment With Pantoprazole in Adult Patients With Erosive GERD… | Phase 4 | Completed | 639 | Altana Pharma/Nycomed | 2006-06 |
| [NCT01776424](https://clinicaltrials.gov/study/NCT01776424) | Rivaroxaban for the Prevention of Major Cardiovascular Events in Coronary or Peripheral Artery Disease | Phase 3 | Completed | 27395 | Pinelands · Port Elizabeth · Bloemfontein and 5 more | 2013-02-28 – 2021-06-15 |
| [NCT00312806](https://clinicaltrials.gov/study/NCT00312806) | Effect of Pantoprazole on the Symptoms of Acid Reflux Disease in Adult Patients (BY1023/M3-341) | Phase 3 | Completed | 2000 | Altana Pharma/Nycomed | 2006-05 – 2007-07 |
| [NCT00362609](https://clinicaltrials.gov/study/NCT00362609) | Study Evaluating Pantoprazole in Neonates and Preterm Infants With GERD | Phase 3 | Completed | 59 | Panorama · Pietermaritzburg · Durban and 2 more | 2006-07 – 2007-12 |
| [NCT00868296](https://clinicaltrials.gov/study/NCT00868296) | Open Label Safety Study of Enteric-Coated Spheroid Suspension in Infants Aged Less Than 12 Months With Presumed Gastroesophageal Reflux Disease (GERD) | Phase 3 | Completed | 58 | Panorama · Pietermaritzburg · Durban and 2 more | 2006-03 – 2008-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-pantoprazole-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/11.4.3/0407 | Pantoloc | tablet | Valid |
| 34/11.4.3/0005 | Pantoloc | tablet | Valid |
| 38/11.4.3/0060 | Topzole | tablet | Valid |
| 38/11.4.3/0061 | Topzole | tablet | Valid |
| 41/11.4.3/0099 | Peptazol | tablet | Valid |

Showing 5 of 84 registrations (valid registrations first).

<!-- licenses:end -->

Both oral (tablet) and injectable forms are available. Essential Medicines List (EML) status is not covered in the data compiled for this report.

<!-- review:begin za-lic-20261105-pantoprazole-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All four registrations are valid single-ingredient products. Both oral (tablet) and injectable forms are available." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-pantoprazole-1 -->

<!-- review:begin za-lf-20261225-pantoprazole-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Pantoprazole the data hold 84 registrations, of which 66 are current and 18 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 52 |
| Dosage form | injection | 9 |
| Dosage form | vial | 1 |
| Dosage form | solution | 1 |
| Pharmacological classification | 11.4.3 Other | 35 |
| Pharmacological classification | Not Indicated | 7 |
| Formulation | Single-ingredient product | 64 |
| Formulation | Combination product | 2 |
| Registration holder | Cipla Medpro (Pty) Ltd | 8 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 6 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 6 |
| Registration holder | Takeda (Pty) Ltd | 5 |
| Registration holder | Viatris South Africa (Pty) Ltd | 5 |
| Registration holder | Other items: 16 | 35 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 66 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-pantoprazole-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (these are not label text): osteoporosis, postmenopausal osteoporosis, bone fracture and pernicious anaemia. These should be checked against the SAHPRA Professional Information (PI).
- **Drug Interactions**: 100 interactions were identified in the interaction screen. Examples of **Major** interactions include acalabrutinib and atazanavir. **Moderate** interactions include atorvastatin, bosutinib, fenofibrate, hydrochlorothiazide, alpelisib, amphetamine and apalutamide. **Minor** interactions include acetylsalicylic acid, axitinib, bortezomib, brivaracetam and cyanocobalamin. This list is a partial excerpt, and the full list should be reviewed before use.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple Phase 3 trials and several RCTs support pantoprazole in peptic and duodenal ulcer disease, and the product is already marketed in South Africa in oral and injectable forms. Because this is an on-label or closely related use, the main need is safe and appropriate use rather than new efficacy evidence. Other predictions (perforation, gastrojejunal ulcer, duodenogastric reflux) remain research questions, and duodenal obstruction should be put on hold.

**To proceed, the following is needed:**
- SAHPRA PI warnings, contraindications and approved indication text (currently missing, and a blocking gap for safety screening)
- Confirmation of the mechanism of action from a primary source such as DrugBank
- Review of the full interaction list against local co-medications, especially atazanavir and acalabrutinib
- Confirmation of the exact design and comparator of the key trials, since some titles and designs are truncated or unconfirmed

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All four registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-25 | Registration facts for South Africa (counted over 66 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

