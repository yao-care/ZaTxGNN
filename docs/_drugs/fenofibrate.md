---
layout: default
title: Fenofibrate
parent: Model Prediction Only (L5)
nav_order: 224
evidence_level: L5
indication_count: 1
monitor_inn: "FENOFIBRATE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-24
description: "Fenofibrate: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). Approved use: Hypertriglyceridaemia, hyperlipidaemia, familial hyperlipidaemia…"
---

# Fenofibrate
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

## Fenofibrate: From Hyperlipidaemia to Cholesterol-Ester Transfer Protein Deficiency
{: .text-alpha }

## One-Sentence Summary

Fenofibrate is a lipid-lowering drug used in hypertriglyceridaemia, hyperlipidaemia and related familial lipid disorders.
The TxGNN model predicts it may be relevant for **cholesterol-ester transfer protein (CETP) deficiency**, but there are **no registered clinical trials** and only **3 publications** (all preclinical or mechanistic, none studying the disease itself), so the evidence is very weak.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertriglyceridaemia, hyperlipidaemia, familial hyperlipidaemia, familial combined hyperlipidaemia and hypoalphalipoproteinaemia (relations recorded in the knowledge graph; the local registration lists no indication text) |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 13 of 13) |
| Number of SAHPRA Registrations | 13 (valid: 13) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fenofibrate: "The active moiety of Antara is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor." ([DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce), label version 2025-10-01; accessed 2026-11-19.) Based on known information, fenofibrate is a PPAR-alpha agonist. It lowers triglycerides and raises HDL cholesterol, and in mice it upregulates genes involved in HDL remodelling, such as phospholipid transfer protein (PMID 11342537).

CETP deficiency is characterised by markedly raised HDL cholesterol and impaired cholesteryl ester transfer. The overlap with fenofibrate is therefore in lipoprotein metabolism. However, the direction of effect is questionable. Fenofibrate already raises HDL-C, so it would not correct the high HDL-C of CETP deficiency. CETP deficiency is also generally regarded as a lipid-profile abnormality rather than a condition that clearly needs treatment.

The only study combining the two themes (PMID 20332533) tested CETP *inhibition* together with PPAR-alpha agonism in transgenic mice. That is a different context from CETP deficiency as a disease. The very high TxGNN score most likely reflects network proximity within lipid-metabolism pathways rather than a true therapeutic rationale.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Preclinical | J Cardiovasc Pharmacol Ther | In human ApoB100/CETP transgenic mice, the CETP inhibitor torcetrapib and fenofibrate were tested for effects on lipid profiles; CETP inhibition combined with PPAR-alpha agonism raised HDL-C and lowered LDL-C |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Mechanistic/Preclinical | J Biol Chem | Fenofibrate induced the phospholipid transfer protein gene, accounting for HDL enlargement in treated mice |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Mechanistic/Preclinical | Front Physiol | Plasma HDL-C did not correlate with faecal cholesterol or cholesterol efflux capacity, suggesting HDL function matters more than HDL-C level |

None of these studies directly addresses CETP deficiency as a disease.

---

<!-- review:begin za-lt-20261225-fenofibrate-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Fenofibrate is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00261352](https://clinicaltrials.gov/study/NCT00261352) | GALLANT 14 Tesaglitazar vs. Metformin and Fenofibrate | Phase 3 | Terminated | 1000 | Research Site | 2005-03 – 2006-12 |
| [NCT00362206](https://clinicaltrials.gov/study/NCT00362206) | Comparison of the Combination of Fenofibrate and Simvastatin Versus Pravastatin | Phase 3 | Completed | 423 | Site 10 · Site 9 · Site 14 and 10 more | 2006-09 – 2008-09 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :7100002 | 2018-05-31 – 2022-08-05 |
| [NCT02890992](https://clinicaltrials.gov/study/NCT02890992) | An 8-Week Dose-Finding Study to Evaluate the Efficacy and Safety of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterol… | Phase 2 | Completed | 42 | Investigational Site Number 7100001 | 2016-09-15 – 2019-02-22 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-fenofibrate-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 30/7.5/0494 | Lipanthyl | capsule | Valid |
| 56/7.5/0613 | Lipfeno | capsule | Valid |
| 52/7.5/0769 | Pravafen 40/160Mg | capsule | Valid |
| 41/7.5/0556 | Lipanthyl 160 mg | tablet | Valid |
| 41/7.5/0848 | Tricor 160 mg | tablet | Valid |

Showing 5 of 13 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-fenofibrate-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Note: the data compiled for this report records one valid registration. The product name suggests it may contain more than one active ingredient, so this registration should not be taken as describing how single-ingredient fenofibrate is approved. Essential Medicines List status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-fenofibrate-1 -->

---

<!-- review:begin za-lf-20261225-fenofibrate-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Fenofibrate the data hold 13 registrations, of which 13 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 7 |
| Dosage form | capsule | 6 |
| Pharmacological classification | 7.5 Serum-cholesterol reducers and | 3 |
| Formulation | Single-ingredient product | 7 |
| Formulation | Combination product | 6 |
| Registration holder | Abbott Laboratories S.A. (Pty) Ltd | 8 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 4 |
| Registration holder | Activo Health (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 13 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-fenofibrate-1 -->

## Safety Considerations

**Contraindication relations recorded in the knowledge graph** (not taken from label text) include:
- Liver failure and liver disease
- Pancreatitis
- Gallbladder disease, cholelithiasis and cholecystolithiasis
- Muscle disorders: myopathy, muscular disease, rhabdomyolysis
- Impaired renal function
- Blood disorders: thrombocytopenia, anaemia, leukopenia, agranulocytosis, neutropenia and related congenital neutropenias

**Drug Interactions:** 100 interactions were found in total. The records listed are all of Moderate severity:
- Sulfonylureas: acetohexamide, chlorpropamide, glimepiride, glipizide, glyburide
- Insulins: multiple formulations (human, aspart, degludec, detemir, glargine, glulisine, lispro and others), which may affect glycaemic control
- Chenodeoxycholic acid
- Esomeprazole

For full warnings and contraindications, refer to the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction rests on model score alone. No clinical trials exist, and the three publications are preclinical or mechanistic and do not study CETP deficiency, so the evidence level is L5. The expected direction of effect (further HDL-C elevation in a condition already marked by high HDL-C) does not support a treatment benefit, and it is unclear that the condition needs treatment.

**To proceed, the following is needed:**
- Clear clinical justification that CETP deficiency requires treatment, and a defined therapeutic goal
- Human data (case series or trials) in patients with CETP deficiency
- Mechanism of action data for fenofibrate
- SAHPRA Professional Information warnings and contraindications for the single-ingredient products

<!-- review:begin za-lic-20261112-fenofibrate-1 -->

> **Review correction (2026-11-12)**: Originally stated: ", as the only local registration appears to be for a product that may contain more than one active ingredient" Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-06. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261112-fenofibrate-1 -->

<!-- review:begin za-lic-20261124b-fenofibrate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "SAHPRA Professional Information warnings and contraindications for the single-ingredient product" Corrected: this next-step item stated a fixed number of registrations that does not match the SAHPRA registration data as of 2026-11-23; the number was removed and the suggested step is unchanged. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-fenofibrate-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Note: the data compiled for this report records one valid registration. The product name suggests it may contain more than one active ingred" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-12 | Removed: "as the only local registration appears to be for a product that may contain more than one active ingredient" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce) |
| 2026-11-24 | Corrected: "SAHPRA Professional Information warnings and contraindications for the single-ingredient product" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 13 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

