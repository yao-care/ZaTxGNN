---
layout: default
title: Salicylamide
parent: Model Prediction Only (L5)
nav_order: 412
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Salicylamide: predicted new indication Pharyngitis (evidence level L5). Approved use: Headache disorder"
monitor_inn: "Salicylamide"
predicted_indications: ["pharyngitis", "nasal cavity disease", "acute laryngopharyngitis", "trigeminal autonomic cephalalgia", "allergic urticaria", "lung disease", "massive neonatal aspiration syndrome", "respiratory syncytial virus bronchiolitis", "hantavirus infectious disease"]
---

# Salicylamide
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

## Salicylamide: From Headache Disorder to Pharyngitis
{: .text-alpha }

## One-Sentence Summary

Salicylamide is an older analgesic and antipyretic that is used in over-the-counter cold and flu combination products, and the original indication recorded for it is headache disorder.
The TxGNN model predicts it may be effective for **pharyngitis**, but there are **no registered clinical trials** and only **1 publication**, a 1953 case report in which salicylamide was combined with another agent.
The evidence is therefore very weak, and the prediction is not yet supported by clinical data.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Headache disorder (the SAHPRA licence records contain no approved indication text) |
| Predicted New Indication | Pharyngitis |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 4 of 11; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 11 (valid: 4, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Detailed mechanism of action data are not available for this drug. Based on known information, salicylamide is an analgesic and antipyretic. Its efficacy in headache is the basis of its original indication, and mechanistically it may be applicable to the pain and fever of pharyngitis.

Sore throat is mainly a symptomatic problem, so a pain-relieving and fever-reducing drug is a plausible fit. This is symptom relief and not treatment of the underlying cause of pharyngitis.

The only supporting evidence is a 1953 clinical report on catarrhal tonsillitis in infancy. In that report salicylamide was given together with sodium p-aminobenzoate, so the effect of salicylamide alone cannot be separated. The report is not a controlled trial, and no modern evidence exists.

The model also ranks other upper respiratory predictions highly, such as nasal cavity disease, acute laryngopharyngitis and common cold. None of these has trials, and the rationale for them is likewise limited to general symptom relief.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for pharyngitis.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [13060598](https://pubmed.ncbi.nlm.nih.gov/13060598/) | 1953 | Case series / clinical report | Gazzetta medica italiana | Treatment of catarrhal tonsillitis in infancy with salicylamide combined with sodium p-aminobenzoate. No abstract is available, and the effect of salicylamide alone cannot be isolated. |

For other predicted indications, the retrieved literature is mostly about safety or tolerability and not about efficacy. Examples are a case of drug-induced haemolytic anaemia with agranulocytosis after a salicylamide-containing cold product ([PMID 8952318](https://pubmed.ncbi.nlm.nih.gov/8952318/)), and a report on salicylamide toxicity in overdose ([PMID 8864802](https://pubmed.ncbi.nlm.nih.gov/8864802/)).

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| C770 (ACT 101/1965) | Ilvico | tablet | Valid (status not confirmed by SAHPRA) |
| G1221 | Flutex | capsule | Valid |
| G1719 | Intralgin | Not recorded | Valid |
| J/2.9/0007 | Specific Pain Remedy Suspension | suspension | Valid |
| C0759 | Histamed co | capsule | Cancelled |

Showing 5 of 11 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report do not show whether salicylamide is on the Essential Medicines List.

<!-- review:begin za-lic-20261105-salicylamide-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 4 registrations are valid single-ingredient entries. The data compiled for this report do not show whether salicylamide is on the Essential Medicines List." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-salicylamide-1 -->

---

<!-- review:begin za-lf-20261225-salicylamide-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Salicylamide the data hold 11 registrations, of which 4 are current and 7 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 1 |
| Dosage form | capsule | 1 |
| Dosage form | suspension | 1 |
| Pharmacological classification | A 0508, PREPARATIONS FOR THE COMMON COLD INCLUDING NASAL DECONGESTANTS AND ANT | 1 |
| Pharmacological classification | A 1309, RADIATION PROTECTANTS | 1 |
| Pharmacological classification | 2.9 Other analgesics | 1 |
| Formulation | Combination product | 4 |
| Registration holder | Pharmacare Limited û Woodmead | 1 |
| Registration holder | iNova Pharmaceuticals (Pty) Ltd | 1 |
| Registration holder | ACINO PHARMA (PTY) LTD | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 4 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-salicylamide-1 -->

## Safety Considerations

The data compiled for this report contain no label warnings or contraindications, and no drug interaction records were found. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

The following points come from the knowledge graph and the retrieved literature, and are not label text:

- **Conditions linked to contraindication in the knowledge graph** include hypertension, hypotension, liver disease and liver failure, kidney disease, peptic ulcer disease, gastritis, inflammatory bowel disease, thrombocytopenia, anaemia, blood coagulation disorders and haemophilia, diabetes and diabetic ketoacidosis, gout, epilepsy, COPD, hypothyroidism, gallbladder disease, benign prostatic hyperplasia, substance abuse or dependence, and *Clostridium difficile* colitis. These should be checked against the PI.
- **Haematological toxicity**: a case report describes drug-induced haemolytic anaemia with agranulocytosis after a salicylamide-containing cold product (taken with an antibiotic).
- **Overdose toxicity** has been reported in the literature.
- **Paediatric use**: salicylate use in neonates and infants carries safety concerns, which is relevant to the 1953 infant tonsillitis report.
- **Asthma**: several older papers suggest salicylamide, which has little effect on prostaglandin synthesis, was tolerated by patients with aspirin-sensitive asthma. This is limited, dated evidence and not a safety assurance.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but the only evidence for pharyngitis is a 1953 uncontrolled report using a combination treatment, and there are no registered trials. The retrieved literature for related respiratory indications raises safety concerns and shows no efficacy. The evidence level is L4 (the 1953 report is a weak, non-controlled clinical report), and the safety review cannot proceed without the PI.

**To proceed, the following is needed:**
- The SAHPRA package insert (PI) warnings and contraindications, which is a blocking data gap
- Mechanism of action data from DrugBank
- Controlled clinical evidence of salicylamide alone, compared with existing standard analgesics (such as paracetamol or NSAIDs) for sore throat
- A review of the haematological safety signal and paediatric safety
- Confirmation of the approved indication text for the 4 SAHPRA registrations, and of any Essential Medicines List status

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 4 registrations are valid single-ingredient entries" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 4 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

