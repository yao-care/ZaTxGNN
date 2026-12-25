---
layout: default
title: Phenobarbital
parent: Model Prediction Only (L5)
nav_order: 368
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Phenobarbital"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
description: "Phenobarbital: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In South Africa: 5 SAHPRA registrations (3 valid)"
---

# Phenobarbital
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

## Phenobarbital: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenobarbital is a long-established barbiturate anticonvulsant, originally used for epilepsy (including partial and generalised tonic-clonic seizures) and a range of headache and migraine conditions.
The TxGNN model's top-ranked prediction is **trigeminal nerve neoplasm**, but there are **no registered clinical trials** and only **1 publication** (a case series on Sturge-Weber syndrome), which does not support an anti-tumour role.
The more plausible predicted indications are reflex-type seizure disorders, which are extensions of phenobarbital's existing epilepsy use, although direct evidence for them is also very limited.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 3 of 5) |
| Number of SAHPRA Registrations | 5 (valid: 3) |
| Recommended Decision | Hold |

For context, the other nine predictions are:

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|------|------|------|------|------|
| 6 | Micturition-induced seizures | 0.9996 | L5 (assigned) | Research question |
| 9 | Trigeminal neuralgia | 0.9988 | L4 | Hold |
| 10 | Beta-ketothiolase deficiency | 0.9981 | L5 | Hold |

Note: the L1 level shown for micturition-induced seizures is based on a neonatal seizure trial that does not address this condition. Read it as L4 at most.

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for phenobarbital: "The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor." ([DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a), label version 2026-10-23; accessed 2026-11-19.) Phenobarbital is generally understood to enhance GABA-A receptor-mediated inhibition, which underlies its established use in focal and generalised epilepsy.

**Trigeminal nerve neoplasm (rank 1):** There is no clear mechanistic link. The only retrieved paper is a case series on Sturge-Weber syndrome, a neurocutaneous disorder in which phenobarbital is used to control seizures, not to treat tumours. The high score probably reflects network proximity to epilepsy and neurological terms rather than anti-tumour activity. This prediction should not be pursued as a cancer treatment.

Because phenobarbital already treats epilepsy, GABAergic enhancement is a plausible fit. However, the retrieved literature is mostly general or neonatal seizure guidance, preclinical animal studies, and isolated case reports. None demonstrates phenobarbital efficacy for these specific conditions. No literature at all was retrieved for orgasm-induced seizures.

**Trigeminal neuralgia (rank 9):** Carbamazepine is the first-line anticonvulsant, with baclofen, phenytoin and valproate also effective. Phenobarbital is not an established treatment. An older cat study suggested phenobarbital tends to depress, rather than facilitate, trigeminal inhibitory mechanisms, and it is relevant mainly as an enzyme inducer that lowers carbamazepine levels.

**Beta-ketothiolase deficiency (rank 10):** This is an inborn error of ketone and isoleucine metabolism. No mechanistic basis for benefit is evident, and no literature was found.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for any of the ten predicted indications.

---

## Literature Evidence

Representative publications for the top-ranked and most relevant predictions:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | Anales espanoles de pediatria | 14 Sturge-Weber syndrome cases reviewed (only paper for trigeminal nerve neoplasm); not about tumour treatment |
| [37655702](https://pubmed.ncbi.nlm.nih.gov/37655702/) | 2023 | Guideline/consensus | Epilepsia | ILAE recommendations on treating neonatal seizures (general seizures, not thinking seizures) |
| [23515971](https://pubmed.ncbi.nlm.nih.gov/23515971/) | 2013 | Systematic review | CNS Drugs | Approved agents for focal epilepsy in children |
| [27057183](https://pubmed.ncbi.nlm.nih.gov/27057183/) | 2016 | RCT | Iranian J Child Neurol | Intermittent diazepam vs continuous phenobarbital to prevent febrile seizure recurrence |
| [32385134](https://pubmed.ncbi.nlm.nih.gov/32385134/) | 2020 | RCT | Pediatrics | Levetiracetam vs phenobarbital for neonatal seizures; not specific to micturition-induced seizures |
| [37873971](https://pubmed.ncbi.nlm.nih.gov/37873971/) | 2023 | Systematic review | Cochrane Database Syst Rev | Anti-seizure medications in neonates |
| [26690830](https://pubmed.ncbi.nlm.nih.gov/26690830/) | 2017 | Veterinary RCT | J Feline Med Surg | Levetiracetam vs phenobarbital in feline audiogenic reflex seizures (cats, not humans) |
| [19735986](https://pubmed.ncbi.nlm.nih.gov/19735986/) | 2010 | Case report | Brain & Development | Infant with epileptic spasms and audiogenic seizures; spasms resolved on high-dose phenobarbital |
| [15036433](https://pubmed.ncbi.nlm.nih.gov/15036433/) | 2004 | Case report | Brain & Development | Startle epilepsy complicating aspartylglucosaminuria |
| [7259585](https://pubmed.ncbi.nlm.nih.gov/7259585/) | 1981 | Case report | Arq Neuropsiquiatr | Eating-induced seizures; best response to valproate, clonazepam and phenobarbital combined |
| [23338129](https://pubmed.ncbi.nlm.nih.gov/23338129/) | 1997 | Review | CNS Drugs | Drug choice in trigeminal neuralgia; carbamazepine is the drug of choice |
| [6264347](https://pubmed.ncbi.nlm.nih.gov/6264347/) | 1981 | Preclinical | Neurology | Phenobarbital depressed segmental inhibition in the trigeminal nucleus, unlike carbamazepine, baclofen and phenytoin |

No literature was retrieved for orgasm-induced seizures or beta-ketothiolase deficiency.

---

<!-- review:begin za-lt-20261225-phenobarbital-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Phenobarbital is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT03650270](https://clinicaltrials.gov/study/NCT03650270) | Childhood Convulsive Status Epilepticus Management In A Resource Limited Setting | Phase 3 | Completed | 198 | Red Cross War Memorial Children's Hospital | 2015-03-01 – 2018-03-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-phenobarbital-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| E/2.3/107 | Sedabarb | tablet | Valid |
| B1233 | Propain forte | tablet | Valid |
| B1492 | Adco-phenobarb vital | syrup | Valid |
| B1163 | Lethyl | tablet | Cancelled |
| E0975 (ACT 1010 | Donnatal Elixir | syrup | Not on SAHPRA register; discontinued in MPR |

<!-- licenses:end -->

Essential Medicines List status could not be confirmed from the data compiled for this report.

<!-- review:begin za-lic-20261105-phenobarbital-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The registration status is valid (single-ingredient product). Essential Medicines List status could not be confirmed from the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-phenobarbital-1 -->

---

<!-- review:begin za-lf-20261225-phenobarbital-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Phenobarbital the data hold 5 registrations, of which 3 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 2 |
| Dosage form | syrup | 1 |
| Pharmacological classification | 2.3 Barbiturates | 1 |
| Pharmacological classification | A 0208, ANALGESIC COMBINATIONS | 1 |
| Pharmacological classification | A 0203, BARBITURATES | 1 |
| Formulation | Combination product | 2 |
| Formulation | Single-ingredient product | 1 |
| Registration holder | Ranbaxy (SA) (Pty) Ltd | 1 |
| Registration holder | THE PREMIER PHARMACEUTICAL CO LTD | 1 |
| Registration holder | Adcock Ingram Limited | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 3 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-phenobarbital-1 -->

## Safety Considerations

**Contraindications flagged in the knowledge graph** (these come from drug-disease relationship data, not from approved label text):

- Hepatic: liver failure, liver disease, gallbladder disease
- Renal: kidney disease, pyoureter
- Respiratory: chronic obstructive pulmonary disease (including severe early-onset COPD)
- Metabolic/endocrine: inherited porphyria, porphyria, porphyrin metabolism disease, hyperglycaemia, hypothyroidism, myxedema, congenital hypothyroidism
- Cardiovascular and haematological: hypertension (hypertensive disorder), thrombocytopenia
- Gastrointestinal: gastric ulcer, peptic ulcer disease, gastritis
- Psychiatric: insomnia, anxiety disorder, neurotic disorder, dysthymic disorder, psychotic disorder, schizophreniform disorder, schizoaffective disorder, mental disorder
- Autoimmune: systemic lupus erythematosus (including paediatric)

**Drug interactions** (100 interactions recorded; examples from the first 20 listed):

- **Major:** morphine (including liposomal morphine), eliglustat, naldemedine, naloxegol, rolapitant
- **Moderate:** doxycycline, metronidazole, bupropion, pioglitazone, aprepitant, dronabinol, cholecalciferol, pyridoxine, and the corticosteroids (hydrocortisone, prednisolone, prednisone, dexamethasone, betamethasone, triamcinolone)

Phenobarbital is a strong enzyme inducer, which explains many of these interactions. The full list should be checked before any use.

**Other points from the literature:** neonatal exposure raised concern about neuronal apoptosis and long-term cognitive effects in animal studies, and early treatment of febrile seizures was associated with lowered IQ in children. These are relevant to any expansion of use in young patients.

Please refer to the SAHPRA-approved Professional Information (PI) for official warnings and contraindications, as these were not available for this report. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The top prediction (trigeminal nerve neoplasm) has no trial or literature support and no plausible anti-tumour mechanism. The score appears to reflect network proximity to epilepsy rather than real activity.
- The reflex seizure predictions are logical extensions of phenobarbital's existing epilepsy use, but evidence is indirect (general seizure or neonatal guidance, animal models, isolated case reports). Thinking seizures and micturition-induced seizures are worth flagging as research questions, not as ready for adoption.

**To proceed, the following is needed:**
- Download and review the SAHPRA package insert, as the warnings and contraindications are a blocking data gap for safety screening
- Obtain mechanism of action data from DrugBank
- Confirm the approved indications for the registered product (Propain forte) and its EML status, noting it may be a combination-type brand despite being listed as single-ingredient
- For the reflex epilepsies, targeted literature review and case series or registry data on phenobarbital use in these conditions
- Deprioritise trigeminal nerve neoplasm and beta-ketothiolase deficiency unless new mechanistic evidence emerges

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "The registration status is valid (single-ingredient product)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-12-25 | Registration facts for South Africa (counted over 3 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

