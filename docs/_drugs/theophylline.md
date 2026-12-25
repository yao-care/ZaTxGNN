---
layout: default
title: Theophylline
parent: Model Prediction Only (L5)
nav_order: 444
drugbank_id: DB00277
evidence_level: L5
indication_count: 6
monitor_inn: "THEOPHYLLINE"
predicted_indications: ["thrombotic disease", "nasal cavity disease", "laryngotracheitis", "tracheal disease", "pharyngitis", "acute laryngopharyngitis"]
last_modified_at: 2026-11-24
description: "Theophylline: predicted new indication Thrombotic disease (evidence level L5). In South Africa: 38 SAHPRA registrations (22 valid)"
---

# Theophylline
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

## Theophylline: Thrombotic disease
{: .text-alpha }

## One-Sentence Summary

Theophylline is a bronchodilator whose knowledge-graph-recorded uses are asthma, bronchitis, emphysema and related airway diseases.
The TxGNN model predicts it may be useful for **thrombotic disease**, but there are **0 registered clinical trials** and **no publication that directly tests theophylline in thrombosis**. This prediction rests on the computational score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombotic disease |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 22 of 38; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 38 (valid: 22, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for theophylline: "Theophylline has two distinct actions in the airways of patients with reversible obstruction: smooth muscle relaxation (i.e., bronchodilation) and suppression of the response of the airways to stimuli (i.e., non-bronchodilator prophylactic effects)." ([DailyMed: Theo-24 (theophylline anhydrous) prescribing information, ENDO USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7a108fa0-c230-475f-be93-6f864b98a410), label version 2024-07-08; accessed 2026-11-19.) Theophylline is generally known as a non-selective phosphodiesterase (PDE) inhibitor and adenosine receptor antagonist.

In theory, PDE inhibition raises cyclic AMP (cAMP) in platelets, which could reduce platelet aggregation. This gives a weak mechanistic rationale for thrombosis. However, adenosine antagonism may work against the antiplatelet effect of adenosine, so the net effect is uncertain.

The retrieved literature does not test theophylline in thrombosis. Most items concern platelet biology, blood sampling methods or other drugs (such as ticlopidine and milrinone). The high TxGNN score is a computational prediction only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of the retrieved publications directly studies theophylline for thrombotic disease. The items below are the most relevant indirect ones.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8055680](https://pubmed.ncbi.nlm.nih.gov/8055680/) | 1994 | Review | Clin Pharmacokinet | Pharmacokinetics of ticlopidine, an antiplatelet drug; not about theophylline |
| [6771102](https://pubmed.ncbi.nlm.nih.gov/6771102/) | 1980 | Review | CRC Crit Rev Biochem | Prostaglandins, platelets and atherosclerosis; prostacyclin raises platelet cAMP |
| [8981060](https://pubmed.ncbi.nlm.nih.gov/8981060/) | 1996 | Other | Gen Pharmacol | Milrinone, a PDE inhibitor, reduces platelet aggregation via cAMP and interacts with adenosine |
| [4776567](https://pubmed.ncbi.nlm.nih.gov/4776567/) | 1973 | Other | Minerva Cardioangiol | Theophylline nicotinate derivative in chronic obliterating peripheral arteriopathy (no abstract) |
| [749930](https://pubmed.ncbi.nlm.nih.gov/749930/) | 1978 | Other | Br J Haematol | Theophylline used only as an anticoagulant additive in a platelet factor 4 assay |

---

<!-- review:begin za-lt-20261225-theophylline-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Theophylline is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00003808](https://clinicaltrials.gov/study/NCT00003808) | Theophylline in Treating Patients With In Situ, Stage I, or Stage II Chronic Lymphocytic Leukemia | Phase 2 | Completed | – | Pretoria Academic Hospital | 1999-08-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-theophylline-1 -->

## South Africa Market Information

Approved indication text is not available in the local licence records. The data compiled for this report does not state Essential Medicines List (EML) status.

<!-- review:begin za-lic-20261105-theophylline-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 8 registrations are single-ingredient products with valid status. The data compiled for this report does not state Essential Medicines List (EML) status." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-theophylline-1 -->

<!-- review:begin za-lic-20261105-theophylline-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Three further valid registrations are not shown: Alcophyllex (G720 (OM)), Diatussin (biotussin) (G1276 (OM)) and Actophlem (W/10.1/0194)." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-theophylline-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 33/10.2/0416 | Theophylline 200 Gdc | tablet | Valid |
| 33/10.2/0417 | Theophylline 300 Gdc | tablet | Valid |
| G1027 | Norstan-ted | tablet | Valid |
| G1028 | Norstan-ted | tablet | Valid |
| K/10.2/311 | Euphyllin retard | Srt | Valid (status not confirmed by SAHPRA) |

Showing 5 of 38 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-theophylline-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Theophylline the data hold 38 registrations, of which 22 are current and 16 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | syrup | 10 |
| Dosage form | tablet | 5 |
| Dosage form | Srt | 4 |
| Dosage form | liquid | 1 |
| Pharmacological classification | 10.2 Bronchodilators | 8 |
| Pharmacological classification | A 1002, BRONCHODILATORS | 5 |
| Pharmacological classification | 10.1 Antitussives and expectorants | 3 |
| Pharmacological classification | A 1001, ANTITUSSIVES AND EXPECTORANTS | 3 |
| Pharmacological classification | A 100202, BRONCHODILATORS, OTHER | 1 |
| Formulation | Combination product | 13 |
| Formulation | Single-ingredient product | 9 |
| Registration holder | Adcock Ingram Limited | 7 |
| Registration holder | Gulf Drug Company (Pty) Ltd | 5 |
| Registration holder | Pharmacare Limited û Woodmead | 4 |
| Registration holder | Kiara Health (Pty) Ltd | 2 |
| Registration holder | THE PREMIER PHARMACEUTICAL CO LTD | 1 |
| Registration holder | Other items: 2 | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 22 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-theophylline-1 -->

## Safety Considerations

- **Contraindication-type relations recorded in the knowledge graph (not label text)**: hypertension, liver failure and liver disease, epilepsy, anxiety and other mental disorders, porphyria, kidney disease, hypothyroidism, peptic ulcer disease, open-angle glaucoma, psychotic disorders, diabetes mellitus and diabetic ketoacidosis, benign prostatic hyperplasia, thrombocytopenia, neutropenia and agranulocytosis, among others.
- **Drug Interactions** (100 interactions recorded; examples shown):
  - **Major**: bupropion.
  - **Moderate**: H2 blockers and proton pump inhibitors (famotidine, ranitidine, cimetidine, omeprazole, rabeprazole), macrolides (clarithromycin), tetracyclines (doxycycline, minocycline, tetracycline), corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), activated charcoal and some bowel preparations.
  - **Minor**: ephedrine.
- Theophylline has a narrow therapeutic window, and its blood levels are affected by many interacting drugs.

Please refer to the SAHPRA-approved Professional Information (PI) for official warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a computational score. There are no trials, no literature directly studying theophylline in thrombotic disease, and the mechanism is conflicting (PDE inhibition versus adenosine antagonism). The safety data, including many drug interactions and a narrow therapeutic window, call for caution.

**To proceed, the following is needed:**
- Preclinical or clinical data on theophylline's effect on platelet function or thrombosis
- Mechanism of action data and a clearer analysis of the net antiplatelet effect
- SAHPRA Professional Information warnings and contraindications
- Review of safety in patients with thrombosis, who often take interacting drugs

---

## Other Predicted Indications (Brief Note)

For context, the other predictions in the data compiled for this report are:
- **Nasal cavity disease** (score 0.9953): one small clinical study of slow-release theophylline on nasal allergen challenge in allergic rhinitis (PMID 9648963). The design could not be confirmed, so this is a research question only.
- **Tracheal disease** (0.9949): in vitro tracheal relaxation data, a retrospective veterinary series in dogs, and reviews of methylxanthines for preterm extubation. No human trials in tracheal disease.
- **Laryngotracheitis, pharyngitis and acute laryngopharyngitis** (0.9951, 0.9946 and 0.9935): computational predictions only, with no supporting clinical evidence.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 8 registrations are single-ingredient products with valid status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Three further valid registrations are not shown: Alcophyllex (G720 (OM)), Diatussin (biotussin) (G1276 (OM)) and Actophlem (W/10.1/0194)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Theo-24 (theophylline anhydrous) prescribing information, ENDO USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7a108fa0-c230-475f-be93-6f864b98a410) |
| 2026-12-25 | Registration facts for South Africa (counted over 22 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

