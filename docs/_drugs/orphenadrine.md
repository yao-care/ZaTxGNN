---
layout: default
title: Orphenadrine
parent: Model Prediction Only (L5)
nav_order: 358
drugbank_id: DB01173
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "ORPHENADRINE"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "schizophrenia", "myopia X-linked", "myopia 26, X-linked, female-limited"]
description: "Orphenadrine: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). In South Africa: 9 SAHPRA registrations (7 valid)"
---

# Orphenadrine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Orphenadrine: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## One-Sentence Summary

Orphenadrine was originally used to treat parkinsonian disorders (Parkinson disease). The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**, with a high score of 0.9929. However, there are currently **0 clinical trials** and **0 publications** supporting this direction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9929 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 7 of 9) |
| Number of SAHPRA Registrations | 9 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for orphenadrine: "The mode of action has not been clearly identified but may be related to analgesic properties. Orphenadrine citrate possesses anticholinergic actions." ([DailyMed: orphenadrine citrate prescribing information, Actavis Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aec8ad3a-f717-4e74-b7b9-19debdaad79a), label version 2016-07-20; accessed 2026-11-19.) Based on general pharmacology, orphenadrine is an anticholinergic agent that also has NMDA-receptor-blocking and antihistamine properties. Its efficacy in parkinsonian disorders and in drug-induced extrapyramidal symptoms is established.

No plausible mechanistic link to inherited retinal degeneration was identified. The predicted condition is a genetic retinal disorder, and nothing in the data compiled for this report connects cholinergic or NMDA blockade to its disease process. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Note on other predictions:** Among the seven predicted indications, only **schizophrenia** (rank 5, score 0.9913) has supporting literature, mostly older studies of orphenadrine used with antipsychotics (e.g., haloperidol) to treat extrapyramidal side effects. This shows a role as an adjunct for antipsychotic side effects, not as a treatment for core schizophrenia. NMDA antagonism may even worsen psychotic-like symptoms, so the direction of effect is unclear. It is the only prediction that merits a research question, but it is outside the primary prediction evaluated here.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| C0764 | Disipal | tablet | Valid |
| H1612 | Norflex | tablet | Valid |
| 30/2.8/0099 | Besemax | tablet | Valid |
| 32/2.8/0605 | Besenol Nc | tablet | Valid |
| 49/2.9/0441 | Lenaspasm | tablet | Valid |

Showing 5 of 9 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report does not show Essential Medicines List (EML) status.

<!-- review:begin za-lic-20261105-orphenadrine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The registration is a valid single-ingredient product. The data compiled for this report does not show Essential Medicines List (EML) status." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-orphenadrine-1 -->

<!-- review:begin za-lf-20261225-orphenadrine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Orphenadrine the data hold 9 registrations, of which 7 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 7 |
| Pharmacological classification | 2.8 Analgesic combinations | 2 |
| Pharmacological classification | A 050401, ANTI-PARKINSONISM PREPARATIONS | 1 |
| Pharmacological classification | A 0210, CENTRALLY ACTIVE MUSCLE RELAXANTS | 1 |
| Pharmacological classification | A 0208, ANALGESIC COMBINATIONS | 1 |
| Pharmacological classification | 5.4.1 Anti-Parkinsonism preparations | 1 |
| Formulation | Combination product | 4 |
| Formulation | Single-ingredient product | 3 |
| Registration holder | iNova Pharmaceuticals (Pty) Ltd | 2 |
| Registration holder | Adcock Ingram Limited | 2 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Gulf Drug Company (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 7 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-orphenadrine-1 -->

## Safety Considerations

The label warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available for this report, so please consult the PI directly. Report adverse drug reactions to SAHPRA.

- **Contraindications suggested by the knowledge graph (not label text):** the TxGNN knowledge graph links orphenadrine to contraindications in these conditions, which should be verified against the PI:
  - Glaucoma
  - Benign prostatic hyperplasia and bladder neck obstruction
  - Myasthenia gravis and other neuromuscular junction disease
  - Achalasia/megaesophagus and pyloric stenosis
  - Peptic ulcer disease
  - Heart conduction disease and sudden cardiac arrest
  - Liver, kidney and gallbladder disease
  - Epilepsy, hypertension, thrombocytopenia, anaemia, gout, hemophilia, insomnia, substance abuse/dependence and paracetamol poisoning
- **Drug interactions:** 100 interactions were recorded, and 20 are reviewed here.
  - **Major:** morphine (including liposomal morphine), potassium chloride and potassium citrate.
  - **Moderate:** mostly other anticholinergic or antimuscarinic agents (atropine, hyoscyamine, glycopyrronium, dicyclomine, propantheline, methscopolamine, clidinium, mepenzolate), opioid or gastrointestinal-motility agents (loperamide, opium, eluxadoline, metoclopramide), cannabinoids (dronabinol, nabilone) and bupropion.
  - Additive anticholinergic effects are the main concern.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score, with no clinical trials, no literature and no identifiable mechanistic link to inherited retinal dystrophy. The evidence level is L5, and the drug's known profile carries many anticholinergic-related contraindications and interactions.

**To proceed, the following is needed:**
- Detailed mechanism of action data, and any biological rationale linking orphenadrine to the retinal dystrophy pathway
- Preclinical or literature evidence showing an effect in retinal disease models
- Review of the SAHPRA Professional Information for warnings, contraindications and indication text
- Consideration of whether resources are better directed to the schizophrenia-adjunct question, which is the only prediction with published evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "The registration is a valid single-ingredient product" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: orphenadrine citrate prescribing information, Actavis Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aec8ad3a-f717-4e74-b7b9-19debdaad79a) |
| 2026-12-25 | Registration facts for South Africa (counted over 7 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

