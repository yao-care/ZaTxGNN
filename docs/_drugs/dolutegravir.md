---
layout: default
title: Dolutegravir
parent: Model Prediction Only (L5)
nav_order: 194
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Dolutegravir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease"
monitor_inn: "DOLUTEGRAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Dolutegravir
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

## Dolutegravir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Dolutegravir is an HIV integrase strand-transfer inhibitor, originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome (FIV)**,
but there are **no registered clinical trials**, and only **1 preclinical/veterinary publication** supports this top-ranked prediction. This is a veterinary indication, not a human repurposing target.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease; AIDS (the SAHPRA registration data compiled for this report contain no approved indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 99 of 103; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 103 (valid: 99, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for dolutegravir: "Dolutegravir is an HIV-1 antiretroviral agent. […] Dolutegravir inhibits HIV integrase by binding to the integrase active site and blocking the strand transfer step of retroviral DNA integration which is essential for the HIV replication cycle. Strand transfer biochemical assays using purified HIV-1 integrase and pre-processed substrate DNA resulted in IC 50 values of 2.7 nM and 12.6 nM." ([DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922), label version 2026-08-25; accessed 2026-11-19.) Based on known drug class, dolutegravir inhibits retroviral integrase, the enzyme that inserts viral DNA into the host genome. Its efficacy in HIV infection is established.

Feline immunodeficiency virus (FIV) is a lentivirus related to HIV and causes progressive immune dysfunction in cats. A shared integrase target is therefore plausible. However, FIV integrase differs from HIV-1 integrase, and the only supporting publication is a preclinical study of a combination regimen (dolutegravir, tenofovir, emtricitabine) in FIV-infected cats. It does not isolate dolutegravir's contribution.

The high TxGNN score is a computational prediction, not clinical evidence. Because FIV affects cats, this is not a human therapeutic repurposing opportunity.

**Other predictions in the data:**
- **Simian immunodeficiency virus infection** (score 0.9985, L4): supported by nonhuman primate and in vitro studies, including dolutegravir monotherapy in SIV-infected macaques with resistance selection. Its main value is as a research model for HIV, which overlaps with the existing indication.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9980, L5): no mechanistic link, trials or literature. This likely reflects a network artifact and should be treated as hypothesis-generating only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | Preclinical/veterinary study | Viruses | Combination ART (dolutegravir, tenofovir, emtricitabine) evaluated for pharmacokinetics and clinical outcomes in FIV-infected domestic cats; no definitive therapy currently exists for FIV |

Additional literature relates to the SIV prediction (for example [PMID 30381490](https://pubmed.ncbi.nlm.nih.gov/30381490/), dolutegravir monotherapy in SIV-infected macaques) and is indirect evidence for human therapy.

---

<!-- review:begin za-lt-20261225-dolutegravir-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dolutegravir is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT03017872](https://clinicaltrials.gov/study/NCT03017872) | Dolutegravir and Darunavir Evaluation in Adults Failing Therapy | Phase 4 | Unknown | 831 | Desmond Tutu HIV Foundation · Clinical HIV Research Unit (CHRU), Wits Health Consotium (Pty) Ltd · Perinatal HIV Research Unit (PHRU), Chris Hani Baragwanath Hospital | 2017-11-23 – 2023-10-31 |
| [NCT02519777](https://clinicaltrials.gov/study/NCT02519777) | Integrase and Maraviroc Intensification in Neurocognitive Dysfunction (InMIND) | Phase 4 | Completed | 191 | Wits Helen Joseph Hospital CRS (Wits HJH CRS) · Durban International Clinical Research Site CRS · Famcru Crs | 2016-04-21 – 2021-01-05 |
| [NCT03675815](https://clinicaltrials.gov/study/NCT03675815) | Body Composition Sub-study of the D2EFT Trial | Phase 4 | Completed | 155 | Perinatal HIV Research Unit, Chris Hani Baragwanath Hospital · Clinical HIV Research Unit, Helen Joseph Hospital · Desmond Tutu HIV Foundation | 2019-12-05 – 2024-01-15 |
| [NCT06485154](https://clinicaltrials.gov/study/NCT06485154) | Post-Injectable Cabotegravir Antiretroviral Salvage Strategy Options Trial | Phase 4 | Recruiting | 100 | Ezintsha, a division of Wits Health Consortium · Africa Health Research Institute (AHRI) · Desmond Tutu Health Foundation | 2024-06-01 – 2026-08-31 |
| [NCT05630638](https://clinicaltrials.gov/study/NCT05630638) | Doravirine Dose Optimisation in Pregnancy | Phase 4 | Recruiting | 76 | Desmond Tutu Health Foundation | 2023-10-10 – 2028-07 |
| [NCT04746547](https://clinicaltrials.gov/study/NCT04746547) | Pharmacokinetics of Twice or Once Daily DTG (50mg) in Children With HIV and TB | Phase 4 | Recruiting | 60 | Victoria Mxenge Hospital | 2021-08-19 – 2027-12-31 |
| [NCT04166474](https://clinicaltrials.gov/study/NCT04166474) | Drug Interactions Between Dolutegravir and Escalating Doses of Rifampicin | Phase 4 | Completed | 36 | Desmond Tutu Health Foundation | 2021-11-18 – 2024-02-07 |
| [NCT06250504](https://clinicaltrials.gov/study/NCT06250504) | Long-Acting HIV Pre-Exposure Prophylaxis Integrated With Sexual and Reproductive Health - cRCT | Phase 3 | Recruiting | 2052 | Africa Health Research Institute | 2024-02-27 – 2026-10 |
| [NCT03122262](https://clinicaltrials.gov/study/NCT03122262) | ADVANCE Study of DTG + TAF + FTC vs DTG + TDF + FTC and EFV + TDF+FTC in First-line Antiretroviral Therapy | Phase 3 | Completed | 1110 | Shandukani Research Centre · Charlotte Maxeke Johannesburg Academic Hospital · Sunnyside Office Park and 1 more | 2017-01-16 – 2022-07-29 |
| [NCT02259127](https://clinicaltrials.gov/study/NCT02259127) | ODYSSEY (PENTA 20) | Phase 2/3 | Completed | 792 | King Edward VIII Hospital · Africa Health Research Institute (AHRI) · PHRU Klerksdorp and 2 more | 2016-09-20 – 2023-12-07 |
| [NCT02831673](https://clinicaltrials.gov/study/NCT02831673) | An Efficacy, Safety, and Tolerability Study Comparing Dolutegravir Plus Lamivudine With Dolutegravir Plus Tenofovir/Emtricitabine in Treatment naïve H… | Phase 3 | Completed | 719 | GSK Investigational Site | 2016-07-21 – 2022-08-15 |
| [NCT03048422](https://clinicaltrials.gov/study/NCT03048422) | Evaluating the Efficacy and Safety of Dolutegravir-Containing Versus Efavirenz-Containing Antiretroviral Therapy Regimens in HIV-1-Infected Pregnant W… | Phase 3 | Completed | 643 | Soweto IMPAACT CRS · Wits RHI Shandukani Research Centre CRS · Umlazi CRS and 1 more | 2018-01-19 – 2020-10-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 32 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-dolutegravir-1 -->

## South Africa Market Information

Approved indication text and Essential Medicines List status are not available in the data compiled for this report; please verify against the Professional Information (PI) and the current EML.

<!-- review:begin za-lic-20261105-dolutegravir-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Dolutegravir has 20 valid single-ingredient SAHPRA registrations and no cancelled registrations. Approved indication text and Essential Medicines List status are not available in the data compiled for this report; please verify against the Professional Information (PI) and the current EML." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-dolutegravir-1 -->

<!-- review:begin za-lic-20261105-dolutegravir-2 -->

> **Review correction (2026-11-05)**: Originally stated: "*Showing 5 of 20 registrations. Others include a paediatric effervescent tablet (Damicava Paed).*" Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-dolutegravir-2 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 48/20.2.8/0403 | Tivicay | tablet | Valid (status not confirmed by SAHPRA) |
| 51/20.2.8/0695 | Novalute | Fct | Valid |
| 51/20.2.8/0914.913 | Olegra | Fct | Valid |
| 51/20.2.8/1032.1031 | Dalimune | tablet | Valid |
| 52/20.2.8/0002.001 | Hetvir 50 | Fct | Valid |

Showing 5 of 103 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-dolutegravir-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Dolutegravir the data hold 103 registrations, of which 99 are current and 4 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 58 |
| Dosage form | Fct | 33 |
| Dosage form | Odt | 2 |
| Dosage form | dispersible tablet | 2 |
| Dosage form | effervescent tablet | 1 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 53 |
| Formulation | Combination product | 62 |
| Formulation | Single-ingredient product | 37 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 18 |
| Registration holder | Cipla Medpro Manufacturing (Pty) Ltd | 10 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 8 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 7 |
| Registration holder | Cipla Medpro (Pty) Ltd | 6 |
| Registration holder | Other items: 19 | 48 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 99 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-dolutegravir-1 -->

## Safety Considerations

**Drug Interactions:** 62 interactions were identified. Major interactions shown in the data are with polyvalent cation products, which can reduce dolutegravir absorption through chelation:
- Antacids and mineral products: aluminium hydroxide, magaldrate, magnesium carbonate/chloride/citrate
- Calcium products: calcium acetate, carbonate, citrate, glubionate, gluconate, lactate, phosphate
- Iron
- Adsorbents: kaolin, attapulgite

Minor interactions include aprepitant, cimetidine, clarithromycin, clotrimazole and dexamethasone.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings, contraindications and dosing separation guidance. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top predicted indication is a veterinary disease supported by a single preclinical study of a combination regimen, with no clinical trials. It is not a human therapeutic opportunity, and the SIV prediction mainly serves as a research model that overlaps with dolutegravir's existing approved use.

**To proceed, the following is needed:**
- Detailed mechanism of action data
- SAHPRA package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text for the registered products
- If a veterinary application is considered, dolutegravir-specific efficacy and safety data in target species, and a veterinary regulatory pathway (outside the scope of SAHPRA human medicine registration)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Dolutegravir has 20 valid single-ingredient SAHPRA registrations and no cancelled registrations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "*Showing 5 of 20 registrations. Others include a paediatric effervescent tablet (Damicava Paed).*" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922) |
| 2026-12-25 | Registration facts for South Africa (counted over 99 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

