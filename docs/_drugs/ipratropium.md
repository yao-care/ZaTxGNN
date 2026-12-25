---
layout: default
title: Ipratropium
parent: Model Prediction Only (L5)
nav_order: 270
drugbank_id: DB00332
evidence_level: L5
indication_count: 9
monitor_inn: "Ipratropium"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
last_modified_at: 2026-11-24
description: "Ipratropium: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 31 SAHPRA registrations (17 valid)"
---

# Ipratropium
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

## Ipratropium: Anticholinergic (muscarinic antagonist) → Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Ipratropium is an anticholinergic medicine that blocks muscarinic receptors and is marketed in South Africa in inhaled and nebulised forms.
The TxGNN model predicts it may be useful for **nasal cavity disease**.
Support is thin: **no registered clinical trials** and only **2 publications** were retrieved, neither of which studies this disease directly.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 17 of 31; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 31 (valid: 17, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ipratropium: "Ipratropium bromide is an anticholinergic (parasympatholytic) agent which, based on animal studies, appears to inhibit vagally-mediated reflexes by antagonizing the action of acetylcholine, the transmitter agent released at the neuromuscular junctions in the lung. Anticholinergics prevent the increases in intracellular concentration of Ca++ which is caused by interaction of acetylcholine with the muscarinic receptors on bronchial smooth muscle." ([DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884), label version 2025-11-05; accessed 2026-11-19.) Ipratropium belongs to the anticholinergic class. It blocks muscarinic receptors, which reduces cholinergic stimulation of glands and airway smooth muscle.

In the nose, this mechanism could reduce glandular secretion and runny nose. That makes a benefit in nasal conditions biologically plausible. A systematic review and meta-analysis of intranasal anticholinergics in chronic rhinitis ([PMID 35838014](https://pubmed.ncbi.nlm.nih.gov/35838014/), *The Laryngoscope*, 2023) supports this general idea. However, it concerns chronic rhinitis, a related condition, and not the predicted disease as a whole.

"Nasal cavity disease" is also a very broad category. The prediction score reflects the model's pattern matching and does not show that a specific nasal condition responds to treatment.

---

## Clinical Trial Evidence

Currently no related clinical trials registered. No SANCTR or PACTR entries were identified in the data compiled for this report.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39047643](https://pubmed.ncbi.nlm.nih.gov/39047643/) | 2024 | Preclinical | Colloids and Surfaces B: Biointerfaces | A ROS-responsive hydrogel was tested as a new delivery strategy for ipratropium bromide in allergic rhinitis. It targets mucin (MUC5AC) and aims to reduce the need for frequent nasal sprays and nasal irritation. This is an experimental study in a related condition, not a clinical trial. |
| [42524014](https://pubmed.ncbi.nlm.nih.gov/42524014/) | 2026 | Review | Advanced Pharmaceutical Bulletin | Review of intranasal drug delivery in Parkinson's disease. It covers the nasal route in general and does not test ipratropium for nasal disease. |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 37/10.2.1/0273 | Atrovent HFA 200dose | inhaler | Valid |
| 41/10.2.1/0699 | Tropivent 1ml | vial | Valid (status not confirmed by SAHPRA) |
| 30/10.2.1/0476 | Combivent udv | vial | Valid |
| 33/10.2.1/0270 | Adco-ipratropium  (ni101) | vial | Valid |
| 33/10.2.1/0271 | Adco-ipratropium  (ni201) | vial | Valid |

Showing 5 of 31 registrations (valid registrations first).

<!-- licenses:end -->

Ipratropium is **marketed** in South Africa. The licence status has been verified.

<!-- review:begin za-lic-20261105-ipratropium-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The local records show 14 valid single-ingredient licences and no cancelled ones. The licence status has been verified." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ipratropium-1 -->

- Registered dosage forms are mainly inhalers, nebuliser solutions and inhalation vials, plus nasal sprays.
- The registered nasal sprays (for example Otrivin Plus and Sinustat Duo Nasal Spray) combine ipratropium with xylometazoline, so a single-ingredient nasal use would need a suitable formulation or route to be confirmed.
- The approved indication text is not recorded in the local data.
- A few product names in the records (for example, the one with a capsule form) do not clearly look like ipratropium products. Check these against the SAHPRA register before relying on them.
- Essential Medicines List (EML) status is not covered in the data compiled for this report.

<!-- review:begin za-lic-20261124b-ipratropium-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Registered dosage forms are inhaler, nebuliser solution, vial (inhalation solution), tablet and capsule." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-ipratropium-1 -->

<!-- review:begin za-lic-20261124b-ipratropium-2 -->

> **Review correction (2026-11-24)**: Originally stated: "No nasal spray is among the registered dosage forms, so a nasal use would need a suitable formulation or route to be confirmed." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-ipratropium-2 -->

<!-- review:begin za-lic-20261124b-ipratropium-3 -->

> **Review correction (2026-11-24)**: Originally stated: "(for example, those with tablet or capsule forms)" Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-ipratropium-3 -->

---

<!-- review:begin za-lf-20261225-ipratropium-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Ipratropium the data hold 31 registrations, of which 17 are current and 14 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | vial | 8 |
| Dosage form | solution | 3 |
| Dosage form | inhaler | 2 |
| Dosage form | nebuliser | 2 |
| Dosage form | Mds | 1 |
| Dosage form | metered dose | 1 |
| Pharmacological classification | 10.2.1 Inhalants | 8 |
| Pharmacological classification | 8.2 Anticoagulants | 1 |
| Formulation | Combination product | 14 |
| Formulation | Single-ingredient product | 3 |
| Registration holder | Adcock Ingram Critical Care (Pty) Ltd | 3 |
| Registration holder | Cipla Medpro (Pty) Ltd | 3 |
| Registration holder | Ingelheim Pharmaceuticals (Pty) Ltd û Ferndale | 2 |
| Registration holder | Teva Pharmaceuticals (Pty) Ltd | 1 |
| Registration holder | GlaxoSmithKline Consumer Healthcare SA (Pty) Ltd | 1 |
| Registration holder | Other items: 5 | 5 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 17 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-ipratropium-1 -->

## Safety Considerations

- **Conditions flagged for caution** (from contraindication data that is not taken from label text and needs confirmation against the Professional Information): angle-closure glaucoma and ocular hypertension, benign prostatic hyperplasia and bladder neck obstruction, long QT syndrome and other heart conduction disease, sudden cardiac arrest, myocardial ischaemia and coronary artery disease, hypertension, epilepsy, hyperthyroidism (including Graves disease and thyrotoxicosis), diabetes and diabetic ketoacidosis, potassium deficiency, and metabolic acidosis.
- **Drug interactions:** 100 interactions were recorded. The listed ones are mostly moderate and involve other anticholinergic or antimuscarinic agents, where additive effects are expected. Examples are atropine, hyoscyamine, glycopyrronium, scopolamine, dicyclomine, trospium and aclidinium. Sedating antihistamines such as promethazine and chlorpheniramine also appear on the list.
- **Case-report signals:** one case report describes severe anaphylaxis after ipratropium inhalation ([PMID 8449120](https://pubmed.ncbi.nlm.nih.gov/8449120/)). Another describes unilateral pupil dilation after inhalation ([PMID 40069469](https://pubmed.ncbi.nlm.nih.gov/40069469/)). Nasal use may also cause local irritation.

Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction score is very high (0.9986), but no clinical trial or publication directly studies nasal cavity disease. The evidence is therefore model prediction only (L5).
- The registered forms do not include a nasal route. The package insert warnings and contraindications are also still missing.

**To proceed, the following is needed:**
- Define which specific nasal condition is being targeted, since "nasal cavity disease" is too broad to test.
- Clinical studies of intranasal ipratropium in that condition, including a review of the chronic rhinitis meta-analysis.
- Confirmation of an available nasal formulation and route in South Africa.
- The SAHPRA Professional Information (warnings, contraindications) and detailed mechanism-of-action data.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "The local records show 14 valid single-ingredient licences and no cancelled ones" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |
| 2026-11-24 | Corrected: "Registered dosage forms are inhaler, nebuliser solution, vial (inhalation solution), tablet and capsule." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "No nasal spray is among the registered dosage forms, so a nasal use would need a suitable formulation or route to be confirmed." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "(for example, those with tablet or capsule forms)" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 17 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

