---
layout: default
title: Mebendazole
parent: Model Prediction Only (L5)
nav_order: 310
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
description: "Mebendazole: predicted new indication Acne (disease) (evidence level L5). In South Africa: 25 SAHPRA registrations (20 valid)"
---

# Mebendazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Mebendazole: Acne (disease)
{: .text-alpha }

## One-Sentence Summary

Mebendazole is an anthelmintic, originally used to treat intestinal worm infections (enterobiasis, ascaridiasis and trichuriasis).
The TxGNN model's top-ranked prediction is **acne**, but there are **no clinical trials** and only **1 publication** (an unrelated case report) behind it, so this prediction is model-only.
Benzimidazoles are already used for this infection, so this is largely confirmation of existing use rather than a new repurposing signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acne (disease) |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 20 of 25; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 25 (valid: 20, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

For comparison, the other predictions:

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|------|------|------|------|------|

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for mebendazole: "Mebendazole, a benzimidazole, is an anthelmintic. […] Mebendazole interferes with cellular tubulin formation in the helminth and causes ultrastructural degenerative changes in its intestine. As a result, its glucose uptake and the digestive and reproductive functions are disrupted, leading to immobilization, inhibition of egg production and death of the helminth." ([DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f), label version 2021-10-05; accessed 2026-11-19.) Based on general pharmacology, mebendazole is a benzimidazole anthelmintic that binds parasite beta-tubulin, disrupting microtubule formation and glucose uptake in worms. Its efficacy in intestinal nematode infections is established.

**Acne (rank 1):** No credible mechanistic link was identified. The only publication retrieved is a 1982 case report of proliferative sparganosis (a parasitic infection) in Venezuela, in which the patient had acne-like skin lesions. It is unrelated to acne treatment. The high model score is not backed by clinical or mechanistic evidence, and this should be read as a likely artefact of the TxGNN model (deep learning) prediction.

**Echinococcosis (ranks 3 and 5):** These predictions are biologically plausible. Larval tapeworm stages (*Echinococcus granulosus* and *E. multilocularis*) are susceptible to benzimidazoles that target beta-tubulin. The WHO 1996 guidelines list mebendazole and albendazole as chemotherapy options, alone or around surgery. One case report describes possible parasitocidal effects after 13 years of continuous mebendazole. In practice, albendazole is generally preferred.

**Other predictions:** For diffuse cutaneous leishmaniasis and demodicidosis, an antiparasitic rationale is conceivable but unsupported by any data provided.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked prediction (acne), nor for any of the other nine predictions, in the data compiled for this report. No SANCTR or PACTR identifiers were available.

---

## Literature Evidence

**Acne (rank 1)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7072899](https://pubmed.ncbi.nlm.nih.gov/7072899/) | 1982 | Case report | Am J Trop Med Hyg | First reported case of human proliferative sparganosis in the southern hemisphere, with acne-like skin lesions. Not related to acne treatment or to mebendazole. |

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8789923](https://pubmed.ncbi.nlm.nih.gov/8789923/) | 1996 | Guideline | Bull World Health Organ | WHO guidance on cystic and alveolar echinococcosis; benzimidazoles (albendazole or mebendazole) are used as chemotherapy alongside surgery and PAIR |
| [10980173](https://pubmed.ncbi.nlm.nih.gov/10980173/) | 2000 | Comparative study | J Antimicrob Chemother | Open-label observational study of 35 patients with alveolar echinococcosis on long-term mebendazole or albendazole, comparing regimens |
| [9875648](https://pubmed.ncbi.nlm.nih.gov/9875648/) | 1998 | Cohort/clinical observation | J Hepatol | Single non-resectable patient treated with mebendazole for 13 years; findings suggest possible parasitocidal effect |
| [15532108](https://pubmed.ncbi.nlm.nih.gov/15532108/) | 2004 | Long-term analysis | J Hepatol | Immunosurveillance within the Swiss chemotherapy trial (1976-2001) of benzimidazoles in alveolar echinococcosis |
| [39311470](https://pubmed.ncbi.nlm.nih.gov/39311470/) | 2024 | Review | Parasite | Benzimidazoles are the only recommended compounds but are parasitostatic and can cause liver dysfunction |
| [39606163](https://pubmed.ncbi.nlm.nih.gov/39606163/) | 2024 | Review | World J Hepatol | Current status of drug therapy for alveolar echinococcosis |
| [25526545](https://pubmed.ncbi.nlm.nih.gov/25526545/) | 2014 | Review | Parasite | Albendazole and mebendazole, and the search for further options |
| [34808118](https://pubmed.ncbi.nlm.nih.gov/34808118/) | 2022 | Review | Acta Trop | No non-surgical option yet replaces albendazole or mebendazole |
| [40093668](https://pubmed.ncbi.nlm.nih.gov/40093668/) | 2025 | Review | World J Gastroenterol | Management of liver echinococcosis; surgery is the cornerstone of treatment |
| [7197224](https://pubmed.ncbi.nlm.nih.gov/7197224/) | 1981 | Pharmacology study | Eur J Clin Pharmacol | Plasma mebendazole concentrations in infected animals and humans; high oral doses only partly effective |

**Cystic echinococcosis (rank 3), key item**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2585032](https://pubmed.ncbi.nlm.nih.gov/2585032/) | 1989 | Clinical study (design unverified) | J Chemother | 70 patients with 150 hydatid cysts treated with mebendazole under WHO protocols; morphological and/or volumetric changes seen in 64.3% of cysts. Follow-up of 6 months to 5 years |

Note: the other retrieved items for ranks 3 and 5 are preclinical studies or concern other agents, and are not listed here. No Phase 2/3 RCT was identified for any prediction.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/12/0082 | Adco-wormex | tablet | Valid (status not confirmed by SAHPRA) |
| 28/12/0281 | Wormgo | tablet | Valid |
| 31/12/0219 | D-worm sd | tablet | Valid |
| 31/12/0526 | Wormstop | tablet | Valid |
| 31/12/0527 | Wormstop | tablet | Valid |

Showing 5 of 25 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status could not be confirmed from the data compiled for this report. Neither registration is for acne or echinococcosis based on available information, so any such use would be off-label.

<!-- review:begin za-lic-20261105-mebendazole-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient products. Essential Medicines List (EML) status could not be confirmed from the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-mebendazole-1 -->

---

<!-- review:begin za-lf-20261225-mebendazole-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Mebendazole the data hold 25 registrations, of which 20 are current and 5 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 12 |
| Dosage form | suspension | 5 |
| Dosage form | liquid | 2 |
| Dosage form | Chu | 1 |
| Pharmacological classification | 12. Anthelmintics, bilharzia medicines, filaricides, etc. | 16 |
| Formulation | Single-ingredient product | 12 |
| Formulation | Combination product | 8 |
| Registration holder | Adcock Ingram Limited | 6 |
| Registration holder | Pharmacare Limited û Woodmead | 4 |
| Registration holder | Ranbaxy (SA) (Pty) Ltd | 3 |
| Registration holder | Resmed Healthcare | 2 |
| Registration holder | Johnson & Johnson (Pty) Ltd û East London | 1 |
| Registration holder | Other items: 2 | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 20 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-mebendazole-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text):** liver disease and gallbladder disease are flagged. This is consistent with the literature note that benzimidazoles can cause liver dysfunction during prolonged use.
- **Drug Interactions (10 identified, DDInter):**
  - *Moderate:* metronidazole, iodide I-131, iodide I-123, ritonavir, and the anticonvulsants phenobarbital, carbamazepine, fosphenytoin, phenytoin and primidone.
  - *Minor:* cimetidine.

  Enzyme-inducing anticonvulsants are of particular practical relevance in patients needing prolonged or high-dose therapy.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold** (for the top-ranked prediction, acne)

**Rationale:**
- The acne prediction rests on model score alone. The only retrieved publication is unrelated, there are no trials, and no mechanistic link is evident (Evidence Level L5).
- Of the ten predictions, only alveolar and cystic echinococcosis have meaningful support (L3 and L4), but these reflect existing use of benzimidazoles rather than a new repurposing opportunity. They are best framed as research questions, for example on parasitocidal activity or improved formulations.

**To proceed, the following is needed:**
- Mechanism of action data and SAHPRA Professional Information (warnings, contraindications and approved indications), which are currently missing
- For acne or other L5 predictions: preclinical or case-level evidence of a plausible mechanism before any further consideration
- For echinococcosis: confirmation of the design and size of the key studies, comparison against current guidance (albendazole generally preferred), and a hepatic monitoring plan
- Confirmation of EML status and the registered indications for Cipex and Adco-wormex

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-25 | Registration facts for South Africa (counted over 20 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

