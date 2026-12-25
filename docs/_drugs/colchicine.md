---
layout: default
title: Colchicine
parent: Model Prediction Only (L5)
nav_order: 146
evidence_level: L5
indication_count: 2
monitor_inn: "Colchicine"
predicted_indications: ["Plasmodium falciparum malaria", "dermatofibrosarcoma protuberans"]
last_modified_at: 2026-11-24
description: "Colchicine: predicted new indication Plasmodium falciparum malaria (evidence level L5). In South Africa: 21 SAHPRA registrations (19 valid)"
---

# Colchicine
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

## Colchicine: Microtubule polymerization inhibitor → Plasmodium falciparum malaria
{: .text-alpha }

## One-Sentence Summary

Colchicine is a microtubule polymerization inhibitor that is marketed in South Africa as oral tablets. The TxGNN model predicts it may be relevant for **Plasmodium falciparum malaria**, but **no clinical trials** and only **2 indirect publications** (laboratory studies that do not test colchicine in malaria) are available, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Plasmodium falciparum malaria |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 19 of 21) |
| Number of SAHPRA Registrations | 21 (valid: 19) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for colchicine: "Colchicine’s effectiveness as a treatment for gout has been postulated to be due to its ability to block neutrophil-mediated inflammatory responses induced by monosodium urate crystals in synovial fluid. Colchicine disrupts the polymerization of β-tubulin into microtubules, thereby preventing the activation, degranulation, and migration of neutrophils to sites of inflammation." ([DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2), label version 2026-10-16; accessed 2026-11-19.) Colchicine is generally known as an inhibitor of microtubule polymerization, and this is the only mechanistic basis for the prediction.

Microtubules are also essential structures in the malaria parasite. One of the retrieved laboratory studies showed that a different compound (curcumin) disrupts microtubules in *P. falciparum*. This suggests that microtubules can be disturbed in the parasite, but the study did not test colchicine.

The second retrieved study concerns the parasite transporter gene *pfmdr1*, expressed in mammalian cells, and altered susceptibility to chloroquine. Colchicine is a P-glycoprotein (P-gp) substrate, so a link through multidrug-resistance transporters is plausible, but it is indirect. No study shows that colchicine has antimalarial activity in humans. Its narrow therapeutic index is also a concern for any new use.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23505424](https://pubmed.ncbi.nlm.nih.gov/23505424/) | 2013 | In vitro study | PLoS One | Curcumin (not colchicine) disrupts microtubules in *P. falciparum*; shows that parasite microtubules are a possible target |
| [7511206](https://pubmed.ncbi.nlm.nih.gov/7511206/) | 1994 | In vitro / cell-based study | Mol Cell Biol | *pfmdr1* expression in mammalian cells increased susceptibility to chloroquine; colchicine not shown to be tested for malaria |

Neither publication studies colchicine in malaria directly.

<!-- review:begin za-lt-20261225-colchicine-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Colchicine is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Wits Health Consortium | 2020-03-19 – 2038-09-30 |
| [NCT04324463](https://clinicaltrials.gov/study/NCT04324463) | Anti-Coronavirus Therapies to Prevent Progression of Coronavirus Disease 2019 (COVID-19) Trial | Phase 3 | Completed | 6667 | Tiervlei Trial Centre · University of Cape Town- Groote Schuur Hospital · TASK Eden | 2020-04-21 – 2022-12-30 |
| [NCT04322682](https://clinicaltrials.gov/study/NCT04322682) | Colchicine Coronavirus SARS-CoV2 Trial (COLCORONA) | Phase 3 | Terminated | 4506 | Tread Research, Tygerberg Hospital | 2020-03-23 – 2021-01-21 |
| [NCT00819585](https://clinicaltrials.gov/study/NCT00819585) | A Study of the Efficacy of Canakinumab in Prevention of Acute Flares in Chronic Gout Patients Initiating Allopurinol Therapy (Core Study) and a Long-t… | Phase 2 | Completed | 432 | Novartis Investigative site | 2008-12 – 2010-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-colchicine-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 41/3.3/0260 | Aspen colchicine ds | tablet | Valid |
| 50/3.3/0484 | Kolcrys | tablet | Valid |
| 50/3.3/0836 | Colchicine 0,5 Mg Activo | tablet | Valid |
| 50/3.3/1036 | Podagra Otc | tablet | Valid |
| 51/3.3/0358 | Gouteze Otc | tablet | Valid |

Showing 5 of 21 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-colchicine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are single-ingredient products and are currently valid. Essential Medicines List (EML) status is not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-colchicine-1 -->

<!-- review:begin za-lf-20261225-colchicine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Colchicine the data hold 21 registrations, of which 19 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 19 |
| Pharmacological classification | 3.3 Anti-gout preparations | 6 |
| Pharmacological classification | Not Indicated | 2 |
| Pharmacological classification | A 0303, ANTIGOUT PREPARATIONS | 2 |
| Formulation | Single-ingredient product | 19 |
| Registration holder | Abex Pharmaceutica (Pty) Ltd | 3 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 2 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 2 |
| Registration holder | Trinity Pharma (Pty) Ltd | 2 |
| Registration holder | Other items: 7 | 8 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 19 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-colchicine-1 -->

## Cytotoxicity

Colchicine is an antimitotic agent, but it is not a conventional anticancer drug, and no cytotoxicity-specific data are available in the data compiled for this report. Please refer to the Professional Information (PI) warnings and precautions.

## Safety Considerations

**Drug Interactions** (100 interactions were found in the interaction database; the main ones are listed):
- **Major:** aprepitant, clarithromycin, cobicistat, deferiprone, eliglustat, rolapitant, rosuvastatin, simvastatin
- **Moderate:** cimetidine, metronidazole, tinidazole, miconazole, chloroquine, deferasirox, eluxadoline, fostamatinib, ticagrelor, benznidazole, disulfiram, strontium chloride Sr-89

The interaction with **chloroquine** (moderate) is relevant to any malaria use, because chloroquine is a standard antimalarial.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9960), but no clinical trial or publication tests colchicine in *P. falciparum* malaria. The evidence level is therefore L5. The narrow therapeutic index and the many major drug interactions add further caution.

**To proceed, the following is needed:**
- Laboratory data showing colchicine activity against *P. falciparum*, including activity at concentrations that are safe for humans
- Detailed mechanism of action data
- The SAHPRA Professional Information, to review warnings and contraindications
- A safety assessment of colchicine alongside standard antimalarials, in particular chloroquine

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are single-ingredient products and are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2) |
| 2026-12-25 | Registration facts for South Africa (counted over 19 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

