---
layout: default
title: Phenytoin
parent: Model Prediction Only (L5)
nav_order: 375
drugbank_id: DB00252
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "PHENYTOIN"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
description: "Phenytoin: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In South Africa: 14 SAHPRA registrations (12 valid)"
---

# Phenytoin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Phenytoin: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenytoin is a long-established antiseizure medicine used for epilepsy, including generalised tonic-clonic seizures, partial seizures and status epilepticus.
The TxGNN model predicts it may be effective for **trigeminal nerve neoplasm**, but there are **0 registered clinical trials** and only **2 publications** for this prediction. Neither publication tests phenytoin as a treatment for a tumour, so the prediction rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 12 of 14; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 14 (valid: 12, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for phenytoin: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353), label version 2026-06-25; accessed 2026-11-19.) Phenytoin is generally understood to work by blocking voltage-gated sodium channels, which stabilises overactive neurons. That explains its efficacy in epilepsy.

The link to a trigeminal nerve tumour is weak. Phenytoin has **no recognised anti-tumour mechanism**. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, such as *trigeminal neuralgia* and related neurological terms, not biological evidence that the drug shrinks or controls a tumour. At most, sodium channel blockade could ease nerve pain or seizures associated with a trigeminal lesion. That would be symptom control, not treatment of the neoplasm.

The two retrieved publications support this reading. One is a review of trigeminal neuralgia treatments, and the other is a case series on Sturge-Weber syndrome. Neither addresses neoplasm treatment.

Trigeminal neuralgia (a pain condition, not a tumour) appeared further down the same prediction list. It has more substantial literature, including guidelines, reviews and retrospective data on intravenous phenytoin in acute exacerbations. It is a more credible adjacent question than the neoplasm prediction. Even there, phenytoin is generally a second-line or historical option behind carbamazepine and oxcarbazepine.

---

## Clinical Trial Evidence

Currently no related clinical trials registered. No ClinicalTrials.gov, SANCTR or PACTR entries were identified for this prediction.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | Overview of medical and surgical treatments for trigeminal neuralgia. It concerns a pain syndrome, not a tumour. |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | An Esp Pediatr | Experience with 14 cases of Sturge-Weber syndrome (clinical features, course and treatment response). It does not evaluate phenytoin for neoplasm. |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| B0554 | Epanutin | capsule | Valid |
| B0884 | Phenytoin sod | tablet | Valid |
| G/2.5/101 | Epanutin Infatabs | tablet | Valid (status not confirmed by SAHPRA) |
| 45/2.5/0493 | Phlexy vial 5ml | injection | Valid |
| 56/2.5/0269 | Phenpatin 50Mg/Ml | injection | Valid |

Showing 5 of 14 registrations (valid registrations first).

<!-- licenses:end -->

Oral (tablet) and injectable forms are both available.

<!-- review:begin za-lic-20261105-phenytoin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient products, and none are cancelled. Oral (tablet) and injectable forms are both available." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-phenytoin-1 -->

---

<!-- review:begin za-lf-20261225-phenytoin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Phenytoin the data hold 14 registrations, of which 12 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | injection | 3 |
| Dosage form | solution | 3 |
| Dosage form | capsule | 2 |
| Dosage form | tablet | 2 |
| Dosage form | suspension | 1 |
| Dosage form | capsules | 1 |
| Pharmacological classification | A 0205, ANTICONVULSANTS, INCLUDING ANTI-EPILEPTICS | 5 |
| Pharmacological classification | 2.5 Anticonvulsants, including anti-epileptics | 4 |
| Formulation | Combination product | 7 |
| Formulation | Single-ingredient product | 5 |
| Registration holder | Pharmacare Limited û Woodmead | 4 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 3 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 1 |
| Registration holder | Arya Pharma (Pty) Ltd | 1 |
| Registration holder | Ascendis Pharma (Pty) Ltd | 1 |
| Registration holder | Other items: 1 | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 12 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-phenytoin-1 -->

## Safety Considerations

SAHPRA package insert warnings and contraindications were not available for this report. Please refer to the SAHPRA-approved Professional Information (PI) for the authoritative safety information. Report adverse drug reactions to SAHPRA.

**Knowledge-graph contraindication signals** (these come from drug-disease links in the knowledge graph, not from label text, and should be verified against the PI):
- Cardiac: long QT syndrome (including familial), torsades de pointes, hypotensive disorder
- Hepatic: liver failure, liver disease, gallbladder disease, hepatic coma and encephalopathy
- Renal: kidney disease
- Metabolic: diabetes mellitus, diabetic ketoacidosis, hyperglycaemia, inherited porphyria and related porphyrin metabolism disorders
- Haematological: thrombocytopenia, neutropenia, agranulocytosis
- Immunological: systemic lupus erythematosus (including paediatric)
- Respiratory/sleep: obstructive sleep apnoea, congenital central hypoventilation syndrome
- Psychiatric: anxiety disorder, neurotic disorder, dysthymic disorder, substance abuse/dependence

**Drug interactions:** The interaction screen returned 100 interacting drugs in total. Of the first 20 listed, 19 were rated Moderate and 1 Minor (acetylsalicylic acid). The Moderate-level examples included:
- Antidiabetics: acarbose, metformin, pioglitazone, alogliptin, albiglutide
- Acid suppressants: omeprazole, famotidine, ranitidine
- Corticosteroids: hydrocortisone, dexamethasone, betamethasone, triamcinolone
- Antimicrobials: doxycycline, metronidazole
- Others: bupropion, aprepitant, morphine, cholecalciferol, calcifediol

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction has no registered trials, no literature on phenytoin treating a tumour, and no recognised anti-tumour mechanism. The high score most likely reflects the model's proximity to trigeminal neuralgia. Phenytoin remains well established and marketed in South Africa for its approved seizure indications.

**To proceed, the following is needed:**
- Mechanism of action data to test whether any plausible anti-tumour or tumour-related symptom-control rationale exists
- Preclinical evidence of anti-tumour activity in trigeminal nerve tumour models
- Review of the SAHPRA-approved PI, since label warnings and contraindications were not available for this report
- A clearer clinical question. Redirecting the work towards trigeminal neuralgia or symptom control in patients with trigeminal lesions would be better supported than a neoplasm indication, and would need its own evidence review.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient products, and none are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353) |
| 2026-12-25 | Registration facts for South Africa (counted over 12 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

