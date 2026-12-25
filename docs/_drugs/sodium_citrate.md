---
layout: default
title: Sodium Citrate
parent: Model Prediction Only (L5)
nav_order: 423
drugbank_id: DB09154
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Sodium citrate"
predicted_indications: ["papillary conjunctivitis", "nasal cavity disease", "stomach disease", "postgastrectomy syndrome", "gastroduodenitis", "familial visceral myopathy", "rosacea conjunctivitis", "allergic urticaria"]
description: "Sodium Citrate: predicted new indication Papillary conjunctivitis (evidence level L5). In South Africa: 100 SAHPRA registrations (69 valid)"
---

# Sodium Citrate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Sodium Citrate: Papillary conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Sodium citrate is a buffering and antacid agent, originally associated with peptic ulcer disease, gastro-oesophageal reflux disease and dyspepsia, and also found in cough and cold preparations.
The TxGNN model predicts it may be effective for **papillary conjunctivitis**, its top-ranked prediction.
There are **no clinical trials and no publications** for this prediction, so the signal is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Papillary conjunctivitis |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 69 of 100; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 100 (valid: 69, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, sodium citrate acts as an antacid and buffering agent. Its use in gastric acid-related conditions is plausible, and it appears in several cough and cold products.

No plausible mechanism links this buffering action to papillary conjunctivitis, which is usually driven by contact lens or foreign-body irritation and allergic mechanisms. The high score (0.9995, model rank 522) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the list are also weakly supported:

- **Nasal cavity disease** sits close to the cold, rhinitis and pharyngitis indications. Its score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It has no trials or publications.
- **Stomach disease** (the only prediction with some biologically plausible mechanism, acid buffering) has only indirect literature, mostly preclinical gastric cancer work combining 3-bromopyruvate with sodium citrate.
- **Gastroduodenitis and intestinal obstruction** have only weak or off-topic literature.
- **Postgastrectomy syndrome, familial visceral myopathy, rosacea conjunctivitis and allergic urticaria** have no evidence and no supported mechanism.

## Clinical Trial Evidence

Currently no related clinical trials registered for papillary conjunctivitis. No trials were found for any of the other top-ranked predictions either.

## Literature Evidence

Currently no related literature available for papillary conjunctivitis.

For the best-supported alternative prediction (stomach disease), the retrieved literature is mostly indirect:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1777551](https://pubmed.ncbi.nlm.nih.gov/1777551/) | 1991 | Clinical study | Aliment Pharmacol Ther | A glucose and sodium citrate formulation of azapropazone reduced gastric mucosal damage in rats, with a trend to less faecal blood loss in volunteers; therapeutic efficacy was unchanged |
| [25316860](https://pubmed.ncbi.nlm.nih.gov/25316860/) | 2014 | Community RCT | J Infect Dis | Buffer solution given to counter stomach acidity and improve the response to oral poliovirus vaccine in Bangladesh |
| [26708213](https://pubmed.ncbi.nlm.nih.gov/26708213/) | 2016 | Preclinical | Oncol Rep | 3-bromopyruvate plus sodium citrate inhibited glycolysis and induced apoptosis in gastric cancer cells and slowed orthotopic tumour growth |
| [27163639](https://pubmed.ncbi.nlm.nih.gov/27163639/) | 2016 | In vitro | Biochem Biophys Res Commun | The same combination induced apoptosis in a gastric cancer cell line |
| [29115645](https://pubmed.ncbi.nlm.nih.gov/29115645/) | 2018 | Animal xenograft | Oncol Rep | 18F-FDG PET/CT in a mouse gastric xenograft model used to assess glycolysis-targeted therapy |
| [7086102](https://pubmed.ncbi.nlm.nih.gov/7086102/) | 1982 | Clinical study | J Clin Gastroenterol | Most patients with active duodenal ulcers did not develop ulcer-type pain on gastroduodenal acidification |

These items do not demonstrate efficacy of sodium citrate for any predicted indication. Several other retrieved items were off-topic and are not listed.

## South Africa Market Information

Approved indication text and manufacturer are not available in the data compiled for this report, and Essential Medicines List status was not available either. Most products are syrups, which suggests sodium citrate is mainly marketed as an ingredient in cough and cold preparations.

<!-- review:begin za-lic-20261105-sodium_citrate-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 14 registrations are valid single-ingredient entries. Approved indication text and manufacturer are not available in the data compiled for this report, and Essential Medicines List status was not available either." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-sodium_citrate-1 -->

<!-- review:begin za-lic-20261105-sodium_citrate-2 -->

> **Review correction (2026-11-05)**: Originally stated: "The remaining nine registrations include further cough syrups (Tussitot cough, Alcophyllex, Diatussin, Actophlem, Coughcod senior and junior, Mucosolv expectorant), Astrapain forte tablets, and Sabax balanced ophthalmic salt solution." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-sodium_citrate-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/10.1/0013 | Amcough | solution | Valid |
| 28/10.1/0206 | Bronchoped | syrup | Valid |
| D/8.2/262 | Fenwal Acd Solution Usp Formula A (500 Ml) | solution | Valid |
| G/10.1/1110 | Broncleer for children | syrup | Valid |
| G/10.1/1112 | Broncleer With Codeine Cough Syrup | syrup | Valid |

Showing 5 of 100 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-sodium_citrate-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Sodium Citrate the data hold 100 registrations, of which 69 are current and 31 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | syrup | 21 |
| Dosage form | solution | 10 |
| Dosage form | granules | 5 |
| Dosage form | sachet | 4 |
| Dosage form | liquid | 4 |
| Dosage form | vial | 1 |
| Dosage form | talbet | 1 |
| Dosage form | tablet | 1 |
| Dosage form | Other items: 4 | 4 |
| Pharmacological classification | A 1001, ANTITUSSIVES AND EXPECTORANTS | 19 |
| Pharmacological classification | 10.1 Antitussives and expectorants | 13 |
| Pharmacological classification | 18.3 Ion-exchange preparations | 9 |
| Pharmacological classification | 8.2 Anticoagulants | 6 |
| Pharmacological classification | 24. Mineral substitutes, electrolytes | 5 |
| Pharmacological classification | Other items: 6 | 9 |
| Formulation | Combination product | 67 |
| Formulation | Single-ingredient product | 2 |
| Registration holder | Adcock Ingram Limited | 13 |
| Registration holder | Adcock Ingram Critical Care (Pty) Ltd | 8 |
| Registration holder | Resmed Healthcare | 6 |
| Registration holder | Pharmacare Limited û Woodmead | 4 |
| Registration holder | Cipla Medpro (Pty) Ltd | 4 |
| Registration holder | Other items: 23 | 32 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 69 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-sodium_citrate-1 -->

## Safety Considerations

**Drug Interactions** (100 interactions were recorded; those shown are from the first 20 reviewed):

- **Major:** aluminium hydroxide.
- **Moderate:** doxycycline, minocycline, tetracycline, levofloxacin, iron, acetylsalicylic acid, rosuvastatin, acalabrutinib, ephedrine (including nasal) and pseudoephedrine.
- **Minor:** sulfonylureas (acetohexamide, chlorpropamide, glipizide, glyburide, tolazamide, tolbutamide), lactulose and misoprostol.

**Conditions flagged in the knowledge graph as contraindications** (not label text; confirm against the PI):

- Hypertension.
- Impaired renal function and anuria.
- Metabolic acidosis.
- Adrenal insufficiency, including Addison disease.
- Coronary artery disease and myocardial infarction.
- Angle-closure glaucoma and ocular hypertension.
- Benign prostatic hyperplasia.
- Pancreatitis.
- Hypercalcaemia and nephrocalcinosis.
- Rhabdomyolysis.

Several of these may reflect the other components of combination products (for example sympathomimetics) rather than sodium citrate itself.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for papillary conjunctivitis rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no trials or publications, and no plausible mechanism. The evidence level is L5. Even the better-supported gastric predictions have only indirect or preclinical evidence (L4).

**To proceed, the following is needed:**
- Mechanism of action data for sodium citrate.
- SAHPRA package insert warnings and contraindications, which are currently missing and block safety screening.
- Approved indication text for each registration, to clarify which products are single-agent and which are combinations.
- A mechanistic rationale and preclinical or clinical evidence for the ocular indication, or a review of whether a gastric or upper airway indication would be a better-supported candidate.
- Assessment of route compatibility, since an ophthalmic indication would need an appropriate formulation.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 14 registrations are valid single-ingredient entries" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "The remaining nine registrations include further cough syrups (Tussitot cough, Alcophyllex, Diatussin, Actophlem, Coughcod senior and junior" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 69 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

