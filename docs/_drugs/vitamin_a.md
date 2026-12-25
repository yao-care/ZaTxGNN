---
layout: default
title: Vitamin A
parent: Model Prediction Only (L5)
nav_order: 473
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Vitamin A: predicted new indication Congenital prothrombin deficiency (evidence level L5). Approved use: Vitamin deficiency disorder"
monitor_inn: "Vitamin A"
predicted_indications: ["congenital prothrombin deficiency", "biotin metabolic disease", "non-syndromic esophageal malformation", "injury", "cell proliferation disorder", "florid cemento-osseous dysplasia", "segmental odontomaxillary dysplasia", "perinatal disease", "disease by subcellular system affected", "radiation or chemically induced disorder"]
---

# Vitamin A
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

## Vitamin A: From Vitamin Deficiency Disorder to Congenital Prothrombin Deficiency
{: .text-alpha }

## One-Sentence Summary

Vitamin A is a fat-soluble vitamin, originally used to treat vitamin deficiency disorders, including vitamin A deficiency.
The TxGNN model (deep learning)'s top-ranked prediction is **congenital prothrombin deficiency**, but there are **0 clinical trials** and **0 publications** supporting this direction. It is a model-based prediction only.
Among the other predictions, **perinatal disease** (vitamin A in very low birth weight infants) has the most substantial evidence and is discussed below as a more promising direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Vitamin deficiency disorder; vitamin A deficiency (SAHPRA licence indication text is not available) |
| Predicted New Indication | Congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 17 of 35; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 35 (valid: 17, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, vitamin A (retinol) acts through its active metabolite retinoic acid, which signals via nuclear receptors to regulate cell differentiation, epithelial integrity, immunity and vision. Its efficacy in correcting vitamin A deficiency is well established.

For the top-ranked prediction, **congenital prothrombin deficiency**, there is no clear mechanistic link. This is a monogenic defect of coagulation factor II, and vitamin A is not known to influence prothrombin synthesis (unlike vitamin K). The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so the prediction should be treated with caution.

Other predictions in the data set vary in plausibility:
- **Perinatal disease**: plausible. Vitamin A supports lung epithelial development, and preterm infants have low hepatic stores. Several Cochrane reviews of supplementation in very low birth weight infants report a reduction in bronchopulmonary dysplasia or oxygen requirement, though the benefit is modest and the evidence relates to specific conditions rather than the broad category.
- **Injury**: partly plausible (wound healing and epithelial repair), but the trials address neonatal outcomes and the term is too broad.
- **Non-syndromic esophageal malformation**: retinoic acid is important in foregut development, but a structural malformation is unlikely to be treated by supplementation.
- **Biotin metabolic disease, cell proliferation disorder, radiation or chemically induced disorder, segmental odontomaxillary dysplasia, florid cemento-osseous dysplasia, disease by subcellular system affected**: no meaningful mechanistic or clinical support, or the term is too non-specific to evaluate.

---

## Clinical Trial Evidence

For the top-ranked prediction (congenital prothrombin deficiency): Currently no related clinical trials registered.

For context, trials found for other predicted indications (none test the top-ranked prediction):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01115478](https://clinicaltrials.gov/study/NCT01115478) | NA | Completed | 2500 | Zinc and/or vitamin A supplementation to reduce placental malaria and adverse pregnancy outcomes (perinatal disease) |
| [NCT01203488](https://clinicaltrials.gov/study/NCT01203488) | Phase 1/2 | Completed | 807 | Randomised trial of higher-dose vitamin A in extremely low birth weight infants, assessing survival without bronchopulmonary dysplasia and sepsis risk (injury) |
| [NCT02102711](https://clinicaltrials.gov/study/NCT02102711) | NA | Completed | 62 | Oral vitamin A in neonates under 1500 g to prevent bronchopulmonary dysplasia and retinopathy of prematurity; efficacy and tolerability (injury) |
| [NCT04000789](https://clinicaltrials.gov/study/NCT04000789) | NA | Unknown | 96 | Vitamin A, vitamin E and sodium hyaluronate eye drops versus sodium hyaluronate alone in diabetic retinopathy with dry eye (cell proliferation disorder) |

---

## Literature Evidence

For the top-ranked prediction (congenital prothrombin deficiency): Currently no related literature available.

For context, the most relevant publications retrieved for the best-supported prediction (perinatal disease):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27552058](https://pubmed.ncbi.nlm.nih.gov/27552058/) | 2016 | Meta-analysis | Cochrane Database Syst Rev | Vitamin A supplementation to prevent mortality and morbidity in very low birth weight infants |
| [21975731](https://pubmed.ncbi.nlm.nih.gov/21975731/) | 2011 | Meta-analysis | Cochrane Database Syst Rev | Earlier update of the same review; low vitamin A status at birth is linked to chronic lung disease |
| [22742601](https://pubmed.ncbi.nlm.nih.gov/22742601/) | 2012 | Systematic review and meta-analysis | Paediatr Perinat Epidemiol | Effects of vitamin A and carotenoid supplementation in pregnancy on maternal, neonatal and infant outcomes |
| [25222155](https://pubmed.ncbi.nlm.nih.gov/25222155/) | 2014 | Review | JAMA Pediatrics | Vitamin A shortage and risk of bronchopulmonary dysplasia |
| [17952233](https://pubmed.ncbi.nlm.nih.gov/17952233/) | 2007 | Burden estimate | S Afr Med J | Burden of disease attributable to vitamin A deficiency in South African children and pregnant women (2000) |
| [34105132](https://pubmed.ncbi.nlm.nih.gov/34105132/) | 2021 | Meta-analysis | J Spec Oper Med | Safety signal: higher vitamin A intake and bone fracture risk |
| [40901583](https://pubmed.ncbi.nlm.nih.gov/40901583/) | 2025 | Review | World J Hepatol | Vitamin A toxicity and liver pathology (hypervitaminosis A) |

---

<!-- review:begin za-lt-20261225-vitamin_a-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Vitamin A is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00133419](https://clinicaltrials.gov/study/NCT00133419) | Micronutrients and Enteric Infections in African Children | Phase 2 | Completed | 516 | Africa Centre for Health and Population Studies | 2006-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-vitamin_a-1 -->

## South Africa Market Information

Vitamin A is marketed in South Africa. Approved indication text is not available in the data compiled for this report. Essential Medicines List (EML) status was not available in the data.

<!-- review:begin za-lic-20261105-vitamin_a-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Vitamin A is marketed in South Africa in 9 valid registrations, all as single-ingredient entries. Approved indication text is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-vitamin_a-1 -->

<!-- review:begin za-lic-20261105-vitamin_a-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Other registrations: neonatal TPN (exclusion under Section 36 and Section 14), Gericomplex (capsule), Spiriva Respimat inhaler (listing as returned in the data) and Filibon (capsule)." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-vitamin_a-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 30/22.1/0201 | Vitalipid novum infant 10ml pdv00001l | infusion | Valid |
| 36/22.1/0508 | Cernevit | infusion | Valid |
| A/21.8.1/743 | Menoflush | tablet | Valid |
| H2062 (ACT 101) | Filibon | capsule | Valid (status not confirmed by SAHPRA) |
| H2466 | Complenatal Ff | capsule | Valid (status not confirmed by SAHPRA) |

Showing 5 of 35 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-vitamin_a-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Vitamin A the data hold 35 registrations, of which 17 are current and 18 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 6 |
| Dosage form | infusion | 3 |
| Dosage form | tablet | 3 |
| Dosage form | vial | 1 |
| Dosage form | solution | 1 |
| Pharmacological classification | 22.1 Multivitamins and multivitamins with minerals | 3 |
| Pharmacological classification | 22.1.4 Vitamin B-complex with Vitamin C | 3 |
| Pharmacological classification | A 220104, VITAMINS B-COMPLEX WITH VITAMIN C | 2 |
| Pharmacological classification | A 2201, MULTIVITAMINS AND MULTIVITAMINS WITH MINERALS | 2 |
| Pharmacological classification | 21.8.1 Oestrogens | 1 |
| Pharmacological classification | Other items: 3 | 3 |
| Formulation | Combination product | 16 |
| Formulation | Single-ingredient product | 1 |
| Registration holder | Biotech Laboratories (Pty) Ltd | 3 |
| Registration holder | Fresenius Kabi South Africa (Pty) Ltd | 2 |
| Registration holder | Pharmaceutical Enterprises (Pty) Ltd | 2 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Adcock Ingram Critical Care (Pty) Ltd | 1 |
| Registration holder | Other items: 5 | 5 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 17 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-vitamin_a-1 -->

## Safety Considerations

**Contraindications (TxGNN model output, not label text):** The TxGNN model (deep learning) links vitamin A with caution or contraindication in the following conditions: kidney disease, liver disease, gallbladder disease, peptic ulcer disease, sarcoidosis, hypercalcaemia, nephrocalcinosis, nephrolithiasis, primary hyperoxaluria, sickle cell anaemia, hemolytic anaemia, hereditary haemochromatosis, haemosiderosis, Wilson disease, hyperphosphataemia, inflammatory bowel disease (including ulcerative colitis), gastroenteritis, hypervitaminosis, and arteriosclerosis obliterans. These associations come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Drug Interactions:** 68 interactions were identified. Main ones:
- **Major:** isotretinoin, acitretin, tretinoin (additive retinoid toxicity), and tetracycline-class antibiotics (doxycycline, minocycline, tetracycline, oxytetracycline, demeclocycline, omadacycline, eravacycline, sarecycline)
- **Moderate:** bexarotene, bile acid sequestrants (cholestyramine, colesevelam, colestipol), sevelamer, selpercatinib
- **Minor:** orlistat

**Literature safety signals:** high intake is associated with increased fracture risk and hepatotoxicity. Vitamin A is also teratogenic at high doses in pregnancy (general pharmacological knowledge; confirm in the PI).

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, congenital prothrombin deficiency, has no trials, no literature and no plausible mechanism (L5). Vitamin A is widely marketed in South Africa, but the SAHPRA label warnings and contraindications are not available, so safety screening cannot proceed. Of the other predictions, perinatal disease (very low birth weight infants) has the strongest support (Cochrane meta-analyses, a large completed trial) and may be worth pursuing as a separate research question rather than the headline prediction.

**To proceed, the following is needed:**
- Download and review the SAHPRA Professional Information for warnings, contraindications and approved indications (currently a blocking gap)
- Detailed mechanism of action data (e.g. from DrugBank)
- If pursuing the perinatal direction: a focused evaluation of vitamin A supplementation in very low birth weight infants, including dose, route (intramuscular supply and dosing limits) and benefit-risk, in the South African context
- A dose-limit and toxicity monitoring plan (hepatic, bone, pregnancy) for any new use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "in 9 valid registrations, all as single-ingredient entries" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Other registrations: neonatal TPN (exclusion under Section 36 and Section 14), Gericomplex (capsule), Spiriva Respimat inhaler (listing as r" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 17 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

