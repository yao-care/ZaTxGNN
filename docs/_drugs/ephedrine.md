---
layout: default
title: Ephedrine
parent: Model Prediction Only (L5)
nav_order: 213
drugbank_id: DB01364
evidence_level: L5
indication_count: 2
monitor_inn: "EPHEDRINE"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-11-24
description: "Ephedrine: predicted new indication nasal cavity disease (evidence level L5). In South Africa: 42 SAHPRA registrations (25 valid)"
---

# Ephedrine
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

## Ephedrine: sympathomimetic (indirect alpha/beta-adrenergic agonist) → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Ephedrine is a sympathomimetic drug that promotes norepinephrine release and is marketed in South Africa in single-ingredient products.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but there are **no registered clinical trials** and only **2 low-tier publications** (a 1964 combination-product test and a 2000 uncontrolled observation of a compound spray), neither of which directly establishes efficacy for this disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 25 of 42; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 42 (valid: 25, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ephedrine: "Ephedrine sulfate is a sympathomimetic amine that directly acts as an agonist at α- and β-adrenergic receptors and indirectly causes the release of norepinephrine from sympathetic neurons. Pressor effects by direct alpha- and beta-adrenergic receptor activation are mediated by increases in arterial pressures, cardiac output, and peripheral resistance." ([DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f), label version 2024-09-16; accessed 2026-11-19.) Based on general pharmacology, ephedrine is an indirect-acting sympathomimetic that promotes norepinephrine release and acts on alpha- and beta-adrenergic receptors. Alpha-1 mediated vasoconstriction of nasal mucosal vessels reduces mucosal swelling and congestion, which is mechanistically consistent with a role in nasal cavity disorders.

Because nasal congestion is a feature of many upper-airway conditions, the prediction is largely a broad restatement of familiar decongestant pharmacology rather than a truly novel repurposing idea. This link is inferred from general pharmacology and has not been confirmed by the data compiled for this report.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14211229](https://pubmed.ncbi.nlm.nih.gov/14211229/) | 1964 | Clinical testing (combination product) | Svenska lakartidningen | Experimental clinical testing of an antihistamine (N-hydroxyethylpromethazine chloride) combined with ephedrine hydrochloride in the nasal cavity; no abstract available |
| [11789239](https://pubmed.ncbi.nlm.nih.gov/11789239/) | 2000 | Preliminary observation (uncontrolled) | Zhongguo Zhong xi yi jie he za zhi | Compound rhinitis spray studied in chronic rhinitis; the product is a combination, so the effect of ephedrine alone cannot be separated |

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/5.8/0273 | Flusin | capsule | Valid |
| 29/5.8/0782 | Sinuend | tablet | Valid |
| C0795 | Grippon Cold And Flu Syrup | syrup | Valid |
| C0810 | Colcleer(cold+flu) | tablet | Valid |
| G0533 | Lenazine Forte | syrup | Valid |

Showing 5 of 42 registrations (valid registrations first).

<!-- licenses:end -->

Other products include syrups (Brunacod, Docsed, Dequa-coff, Corbar linctus, Coughcod senior and junior) and a capsule (Flusin). Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-ephedrine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Showing 5 of the 12 valid single-ingredient registrations. Other products include syrups (Brunacod, Docsed, Dequa-coff, Corbar linctus, Coughcod senior and junior) and a capsule (Flusin)." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ephedrine-1 -->

## Safety Considerations

- **Contraindications flagged in the source data (not label text):** hypertension, congestive heart failure, liver disease and liver failure, kidney disease, epilepsy, COPD, peptic and gastric ulcer, hypothyroidism, open-angle glaucoma, inflammatory bowel disease, pancreatitis, gallbladder disease, thrombocytopenia, porphyria, anxiety and related disorders, and psychotic or other mental disorders. These should be checked against the SAHPRA-approved Professional Information (PI).
- **Drug Interactions:** 100 interactions are recorded. Major-level examples include tramadol, amitriptyline, bupropion and methylene blue. Moderate-level examples include metformin, salbutamol, formoterol, methylphenidate, amphetamine, atenolol and atomoxetine.

SAHPRA package insert warnings and contraindications have not yet been retrieved. Please refer to the SAHPRA-approved PI and report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No registered trials and only two low-tier publications involving combination products support this prediction, so no cited study directly establishes ephedrine's efficacy in nasal cavity disease. The evidence is at model-prediction level (L5), and the broad cardiovascular and interaction profile calls for careful review.

**To proceed, the following is needed:**
- Retrieve and review the SAHPRA package insert for warnings and contraindications
- Obtain detailed mechanism of action data from DrugBank
- Search for controlled studies of single-ingredient ephedrine in specific nasal conditions
- Define the specific nasal cavity condition and population of interest, with a cardiovascular safety and interaction review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Showing 5 of the 12 valid single-ingredient registrations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

