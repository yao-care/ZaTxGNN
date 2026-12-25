---
layout: default
title: Phenylalanine
parent: Model Prediction Only (L5)
nav_order: 371
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Phenylalanine: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not stated in the registration data compiled for this report"
monitor_inn: "PHENYLALANINE"
predicted_indications: ["sclerosing cholangitis", "congenital prothrombin deficiency"]
---

# Phenylalanine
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

## Phenylalanine: From Amino Acid Nutritional Component to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Phenylalanine is an essential amino acid. In South Africa it is registered as a component of parenteral nutrition and peritoneal dialysis solutions.
The TxGNN model predicts it may be effective for **Sclerosing Cholangitis**, but there are **no registered clinical trials** and only **3 publications**, none of which show a therapeutic effect.
The prediction is therefore computational only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the registration data compiled for this report (the SAHPRA registrations are amino acid-containing infusion products) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9943 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 17 of 26; 5 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 26 (valid: 17, of which 5 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

<!-- review:begin za-lic-20261124b-phenylalanine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "(all 11 SAHPRA registrations are amino acid-containing infusion products)" Corrected: the number of registrations stated in this cell did not match the SAHPRA registration data as of 2026-11-23; the number was removed (the product description was checked against every registration). The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-phenylalanine-1 -->

---

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not currently available. Based on known information, phenylalanine is an essential amino acid that is a component of multi-ingredient parenteral nutrition and dialysis products. A therapeutic mechanism for sclerosing cholangitis has not been established.

The data compiled for this report show no direct mechanistic link. The only loosely related paper (2005) studied plasma tyrosine, a phenylalanine metabolite, in relation to fatigue in primary biliary cirrhosis and primary sclerosing cholangitis. It describes an association with a symptom, not a treatment effect. A plausible but unproven hypothesis is that aromatic amino acid metabolism is altered in cholestatic liver disease. That points to a possible biomarker role rather than a therapeutic one.

Supplementing phenylalanine in a liver disease with impaired hepatic amino acid metabolism could also carry risk. The high TxGNN score should therefore be treated as a hypothesis-generating signal only.

A second prediction, **congenital prothrombin deficiency** (score 0.9926), has no trials and no literature. Phenylalanine has no known role in prothrombin synthesis or function, so this prediction is likely a TxGNN model (deep learning) artefact.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15790420](https://pubmed.ncbi.nlm.nih.gov/15790420/) | 2005 | Cohort | BMC Gastroenterology | Examined the relationship between plasma tyrosine and fatigue in primary biliary cirrhosis and primary sclerosing cholangitis. This is an association with a symptom, not a treatment effect. |
| [32025163](https://pubmed.ncbi.nlm.nih.gov/32025163/) | 2020 | Cohort (metabolomic) | J Clin Exp Hepatol | Serum metabolic signature of cholangiocarcinoma versus benign hepatobiliary disease. Biomarker study, not relevant to treatment. |
| [2103382](https://pubmed.ncbi.nlm.nih.gov/2103382/) | 1990 | Preclinical/assay | J Gastroenterol Hepatol | Radioimmunoassay of a formylated peptide (fMLP) showing enterohepatic circulation. Not relevant to phenylalanine as a treatment. |

---

## South Africa Market Information

Approved indication text is not available in the data compiled for this report. Essential Medicines List (EML) status was not available. The five main registrations are shown below.

<!-- review:begin za-lic-20261105-phenylalanine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 11 registrations are currently valid single-entity registrations. Approved indication text is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-phenylalanine-1 -->

<!-- review:begin za-lic-20261105-phenylalanine-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Other registrations include Numeta G16E, Smofkabiven, Smofkabiven Peripheral, Nutriflex Omega Specialized, Nutriflex Lipid Special 625ml and Adco-Ipratropium (ni201). The Adco-Ipratropium entry is listed as a vial and looks unusual for a phenylalanine-containing product, so its link to this drug should be verified." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-phenylalanine-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 37/25.2/0501 | Oliclinomel N4-550E 2500ml 3bfoh1r79sa | infusion | Valid (status not confirmed by SAHPRA) |
| 37/25.2/0503 | Oliclinomel N6 900E 2000ml 3blog1r79sa | infusion | Valid (status not confirmed by SAHPRA) |
| 37/25.2/0504 | Oliclinomel N7 1000E 2000ml 3bgog1r79sa | infusion | Valid (status not confirmed by SAHPRA) |
| 41/25/0756 | Nutriflex lipid plus 2500ml | Tpn | Valid |
| 41/25/0757 | Nutriflex lipid peri 2500ml | Tpn | Valid |

Showing 5 of 26 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-phenylalanine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Phenylalanine the data hold 26 registrations, of which 17 are current and 9 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | infusion | 10 |
| Dosage form | Tpn | 4 |
| Dosage form | Inf | 1 |
| Pharmacological classification | Not Indicated | 7 |
| Pharmacological classification | 25. Special foods | 3 |
| Formulation | Combination product | 17 |
| Registration holder | B Braun Medical (Pty) Ltd | 5 |
| Registration holder | Baxter Healthcare South Africa (Pty) Ltd | 3 |
| Registration holder | Fresenius Kabi South Africa (Pty) Ltd | 2 |
| Registration holder | B. Braun Integrated Pharmaceutical Plant | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 17 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-phenylalanine-1 -->

## Safety Considerations

Warnings, contraindications and drug interaction data are not available from the label sources compiled for this report. The knowledge graph (PrimeKG, not label text) lists the following diseases as potential contraindications:

- **Metabolic:** phenylketonuria and other disorders of phenylalanine metabolism, phosphorus metabolism disease
- **Renal:** kidney disease, chronic kidney disease, chronic renal failure, end-stage renal failure, nephrolithiasis, nephrocalcinosis, acute urate nephropathy, pyoureter
- **Calcium-related:** hypercalcaemia, humoral hypercalcaemia of malignancy, sarcoidosis
- **Cardiovascular:** heart disease, cardiovascular disease, digitalis poisoning, ventricular fibrillation

These are predictions from the TxGNN model (deep learning). They may reflect similarities the model learned between related diseases, not biological evidence, and need confirmation against the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. There are no clinical trials, and the available literature describes biomarker or symptom associations rather than a therapeutic effect. Whether the product labels contain safety information has not been established, and phenylalanine may carry risk in liver disease.

**To proceed, the following is needed:**
- Download and review the SAHPRA package inserts (warnings, contraindications, approved indications), a blocking gap for safety screening
- Mechanism of action data, for example from DrugBank
- Targeted literature search for a biological rationale linking phenylalanine to sclerosing cholangitis
- Preclinical evidence of benefit and safety in cholestatic liver disease
- Verification of the Adco-Ipratropium registration link

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 11 registrations are currently valid single-entity registrations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Other registrations include Numeta G16E, Smofkabiven, Smofkabiven Peripheral, Nutriflex Omega Specialized, Nutriflex Lipid Special 625ml and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "(all 11 SAHPRA registrations are amino acid-containing infusion products)" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 17 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

