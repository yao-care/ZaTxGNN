---
layout: default
title: Lisinopril
parent: Model Prediction Only (L5)
nav_order: 299
drugbank_id: DB00722
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "LISINOPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
description: "Lisinopril: predicted new indication Pulmonary hypertension owing to lung disease and/or hypoxia (evidence level L5). In South Africa: 68 SAHPRA registrations (42 valid)"
---

# Lisinopril
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Lisinopril: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## One-Sentence Summary

Lisinopril is an ACE inhibitor originally used for hypertension and myocardial infarction.
The TxGNN model's top-ranked prediction is **posterolateral myocardial infarction**, but this is a subtype of an already-approved indication and not a true repurposing signal. The only new indication with direct clinical publications is **chronic pulmonary heart disease** (2 small clinical studies, no registered clinical trials).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pulmonary hypertension owing to lung disease and/or hypoxia |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 (top-ranked prediction); L3 for chronic pulmonary heart disease |
| South Africa Market Status | Marketed (valid licences: 42 of 68; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 68 (valid: 42, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold (top-ranked prediction); research question for chronic pulmonary heart disease |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lisinopril: "Lisinopril inhibits angiotensin-converting enzyme (ACE) in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c), label version 2025-12-16; accessed 2026-11-19.) Lisinopril is an ACE inhibitor, and its efficacy in hypertension and myocardial infarction is established. By blocking the renin-angiotensin system (RAS), it reduces afterload and limits adverse cardiac remodelling.

**Top-ranked predictions (MI subtypes).** Posterolateral, posteroinferior and septal myocardial infarction are anatomical subtypes of myocardial infarction, which lisinopril already treats. The high scores reflect the known parent indication, not a new repurposing opportunity. The same applies to malignant renovascular hypertension and malignant hypertensive renal disease, which fall within the approved hypertension indication.

**Chronic pulmonary heart disease.** This is the most interesting candidate. RAS activity contributes to pulmonary vascular tone and remodelling, and lowering right-ventricular afterload is mechanistically plausible. Two Russian-language clinical studies report that lisinopril attenuated pulmonary hypertension and improved right-ventricular function. They appear small and likely uncontrolled, so confirmatory controlled trials are needed.

**Pulmonary hypertension (lung disease/hypoxia).** The link is plausible but weak. The 15 publications retrieved are mostly preclinical or off-topic (fish physiology, retinopathy of prematurity, skeletal muscle). One rat study suggests endothelin, not angiotensin II, drives the hypoxic pulmonary artery response. ACE inhibitors are not established therapy for this indication.

**Other predictions** (pulmonary hypertension with unclear mechanism, Braddock syndrome, a rare COL4A1-related syndrome) are model predictions only, with no supporting evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for any of the predicted indications.

---

## Literature Evidence

Literature for the most relevant indication, chronic pulmonary heart disease. Study types are from preliminary classification and design could not be confirmed.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17047621](https://pubmed.ncbi.nlm.nih.gov/17047621/) | 2006 | Clinical study (likely small/uncontrolled) | Kardiologiia | Lisinopril 10 mg/day attenuated pulmonary hypertension and improved right-ventricular systolic function and diastolic filling in heart failure with ischaemic heart disease and COPD |
| [14524095](https://pubmed.ncbi.nlm.nih.gov/14524095/) | 2003 | Clinical study (likely small/uncontrolled) | Problemy tuberkuleza i boleznei legkikh | Lisinopril in chronic cor pulmonale (no abstract available) |
| [26895877](https://pubmed.ncbi.nlm.nih.gov/26895877/) | 2016 | Review/Commentary | European Journal of Pediatrics | Discusses ACE inhibitor use in paediatric chronic heart failure despite limited data |
| [20852161](https://pubmed.ncbi.nlm.nih.gov/20852161/) | 2010 | Case report (safety) | Am J Health-Syst Pharm | Severe bradycardia and hypotension with concomitant tizanidine and lisinopril |

Other indications:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39018146](https://pubmed.ncbi.nlm.nih.gov/39018146/) | 2024 | Case report | JPMA | ACE inhibitor plus coenzyme Q10 as adjunctive treatment in ventricular septal rupture after late-onset MI (indirect evidence for septal MI) |
| [10456287](https://pubmed.ncbi.nlm.nih.gov/10456287/) | 1999 | Preclinical | Fundam Clin Pharmacol | In rat pulmonary arteries, endothelin rather than angiotensin II drives the hypoxic contractile response (weakens the rationale for hypoxic pulmonary hypertension) |

---

## South Africa Market Information

Approved indication text is not available in the data compiled for this report. Several products are lisinopril/hydrochlorothiazide combinations, judging by their names (for example, the "co" and "Lisoretic" products). Essential Medicines List status could not be determined from the available data.

<!-- review:begin za-lic-20261105-lisinopril-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 9 registrations are valid, single-ingredient entries in tablet form (oral). Approved indication text is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-lisinopril-1 -->

<!-- review:begin za-lic-20261105-lisinopril-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Four further registrations are not listed here: Lisoretic 20/12.5, Lisoretic 10/12.5, Zestozide 20, and Lisinopril co unicorn 10mg/12.5mg." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-lisinopril-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 33/7.1.3/0513 | Adco-zetomax | tablet | Valid |
| 33/7.1.3/0514 | Adco-zetomax | tablet | Valid |
| 33/7.1.3/0515 | Adco-zetomax | tablet | Valid |
| 35/7.1.3/0209 | Sinopren | tablet | Valid |
| 35/7.1.3/0210 | Sinopren | tablet | Valid |

Showing 5 of 68 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-lisinopril-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Lisinopril the data hold 68 registrations, of which 42 are current and 26 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 42 |
| Pharmacological classification | 7.1.3 Other hypotensives | 39 |
| Formulation | Single-ingredient product | 28 |
| Formulation | Combination product | 14 |
| Registration holder | Adcock Ingram Limited | 6 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 6 |
| Registration holder | Unicorn Pharmaceuticals (Pty) Ltd | 6 |
| Registration holder | Viatris South Africa (Pty) Ltd | 5 |
| Registration holder | AstraZeneca Pharmaceuticals (Pty) Ltd | 4 |
| Registration holder | Other items: 5 | 12 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 42 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-lisinopril-1 -->

## Safety Considerations

**Contraindications and conditions of concern (from the knowledge graph, not label text):** angioedema (including hereditary and ACE-inhibitor-induced), kidney disease, liver disease and hepatic encephalopathy, pancreatitis, gallbladder disease, aortic stenosis, hypotensive disorders, systemic lupus erythematosus and connective tissue disease, diabetes mellitus and diabetic ketoacidosis, potassium deficiency, neutropenia and agranulocytosis, hyperparathyroidism and bone disease.

**Drug Interactions** (100 interactions identified; selected examples):
- **Major:** potassium citrate and potassium bicarbonate (risk of hyperkalaemia)
- **Moderate:** corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), antidiabetic agents (metformin, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide), acetylsalicylic acid, morphine, bupropion, dronabinol, and bowel preparations (picosulfuric acid, polyethylene glycol with electrolytes)

**Additional cautions from the evidence:**
- Bilateral renal artery stenosis or a solitary kidney: ACE inhibitors can precipitate acute kidney injury.
- Renal function and potassium monitoring is required.
- A published case report describes severe hypotension and bradycardia when tizanidine is combined with lisinopril.
- Rare ACE-inhibitor-induced small bowel angioedema has been reported and can be hard to diagnose.

Please refer to the SAHPRA-approved Professional Information (PI) for official warnings and contraindications, which were not available in the data compiled for this report. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The top-ranked predictions (MI subtypes, malignant hypertension variants) are already covered by lisinopril's existing indications, so they are not new repurposing opportunities.
- Chronic pulmonary heart disease is the only genuinely new candidate with direct clinical publications, but those are small, probably uncontrolled studies with no registered trials. It is best handled as a research question and not a Go decision.
- Pulmonary hypertension due to lung disease or hypoxia has weak and partly contradictory mechanistic support.

**To proceed, the following is needed:**
- SAHPRA Professional Information (PI) for official warnings, contraindications and approved indications
- Mechanism of action data
- Full-text review of PMID 17047621 and 14524095 to confirm design, sample size and outcomes
- A controlled trial of lisinopril in chronic pulmonary heart disease, with renal function, potassium and blood pressure monitoring
- Confirmation of Essential Medicines List status

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 9 registrations are valid, single-ingredient entries in tablet form (oral)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Four further registrations are not listed here: Lisoretic 20/12.5, Lisoretic 10/12.5, Zestozide 20, and Lisinopril co unicorn 10mg/12.5mg" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c) |
| 2026-12-25 | Registration facts for South Africa (counted over 42 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

