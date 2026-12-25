---
layout: default
title: Abacavir
parent: Model Prediction Only (L5)
nav_order: 11
evidence_level: L5
indication_count: 3
monitor_inn: "ABACAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Abacavir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease and AIDS"
---

# Abacavir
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

## Abacavir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Abacavir is a nucleoside reverse transcriptase inhibitor, originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**,
but there are **0 clinical trials** and only **1 preclinical publication** (a combination-regimen study in a cell-culture system) supporting this direction. This is a veterinary indication with limited relevance for human use.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease and AIDS (relations recorded in the knowledge graph; the local licence records compiled for this report contain no indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 50 of 66) |
| Number of SAHPRA Registrations | 66 (valid: 50) |
| Recommended Decision | Hold |

**Note on evidence level:** The one cited study examined feline immunodeficiency virus (FIV) replication in vitro. FIV is the virus that causes feline AIDS, but the study tested a three-drug combination (zidovudine, lamivudine and abacavir) and does not isolate abacavir's own effect. It does not directly address the predicted disease as a treated condition, so the evidence level is capped at L5 (model prediction, no directly supporting study).

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of abacavir as: Human immunodeficiency virus type 1 reverse transcriptase inhibitor ([ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288), CC BY-SA 3.0; accessed 2026-12-01.) Based on general knowledge, abacavir is a carbocyclic guanosine nucleoside analogue. It is phosphorylated inside cells to carbovir triphosphate, which blocks viral reverse transcriptase and terminates proviral DNA chain elongation.

Feline immunodeficiency virus (FIV) is a lentivirus whose reverse transcriptase is related to that of HIV-1. This is why the cat is used as an animal model for HIV, and several HIV reverse transcriptase inhibitors also act against FIV. A mechanistic rationale therefore exists.

However, the very high TxGNN score most likely reflects the close similarity to the original HIV/AIDS indication and does not independently validate efficacy. The only supporting paper looks at a combination regimen, so abacavir's own contribution cannot be separated. Feline AIDS is a veterinary condition, so it is not a human repurposing target.

Two other predictions were also generated:
- **Simian immunodeficiency virus infection** (score 0.9979): supported only by an in vitro susceptibility study. SIV is mainly a research model for HIV and not a human clinical indication. Evidence level L5.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9978): no trials, no literature and no clear mechanistic link. Evidence level L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11684314](https://pubmed.ncbi.nlm.nih.gov/11684314/) | 2002 | Preclinical / in vitro study (classified from title only) | Antiviral Research | Tested zidovudine + lamivudine + abacavir combined against FIV replication in vitro. Frames the cat as an animal model for HIV. The effect of abacavir alone cannot be isolated. |

For the related SIV prediction, one in vitro study ([15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/), Antiviral Therapy, 2004) compared the susceptibility of HIV-2, SIV and SHIV to approved anti-HIV-1 drugs. It is indirect, non-clinical evidence only.

<!-- review:begin za-lt-20261225-abacavir-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Abacavir is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01352715](https://clinicaltrials.gov/study/NCT01352715) | Study of Options for Second-Line Effective Combination Therapy (SELECT) | Phase 3 | Completed | 515 | Wits HIV CRS (11101) · Durban Adult HIV CRS (11201) · Soweto ACTG CRS (12301) and 1 more | 2012-03-13 – 2014-10-29 |
| [NCT01910402](https://clinicaltrials.gov/study/NCT01910402) | A Study to Determine Safety and Efficacy of Dolutegravir/Abacavir/Lamivudine (DTG/ABC/3TC) in Human Immunodeficiency Virus (HIV)-1 Infected Antiretrov… | Phase 3 | Completed | 499 | GSK Investigational Site | 2013-08-22 – 2022-08-18 |
| [NCT01146873](https://clinicaltrials.gov/study/NCT01146873) | Treatment Options for Protease Inhibitor-exposed Children | Phase 3 | Completed | 300 | Rahima Moosa Mother and Child Hospital | 2010-07 – 2014-12 |
| [NCT03760458](https://clinicaltrials.gov/study/NCT03760458) | The Pharmacokinetics, Safety, and Tolerability of Abacavir/Dolutegravir/Lamivudine Dispersible and Immediate Release Tablets in HIV-1-Infected Childre… | Phase 1/2 | Completed | 57 | Soweto IMPAACT CRS · Wits RHI Shandukani Research Centre CRS · Umlazi CRS and 1 more | 2020-09-09 – 2022-05-31 |
| [NCT00799864](https://clinicaltrials.gov/study/NCT00799864) | A Study to Evaluate the Pharmacokinetics, Safety, Tolerability, and Antiviral Activity of Rilpivirine (TMC278) in Human Immunodeficiency Virus Infecte… | Phase 2 | Completed | 54 | Bloemfontein · Dundee · Middelburg and 3 more | 2011-01 – 2022-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-abacavir-1 -->

## South Africa Market Information

No approved-indication text is available in the licence records compiled for this report. Essential Medicines List (EML) status was not available in the data compiled.

<!-- review:begin za-lic-20261105-abacavir-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All 11 registrations are valid single-ingredient records. No approved-indication text is available in the licence records compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-abacavir-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 43/20.2.8/0386 | Adco-abacavir | tablet | Valid |
| 43/20.2.8/0724 | Aspen abacavir | tablet | Valid |
| 46/20.2.8/0006 | Kavimun paed | tablet | Valid |
| 46/20.2.8/0979 | Kavimun | Fct | Valid |
| 51/20.2.8/0304 | Hetacav 300 | Fct | Valid |

Showing 5 of 66 registrations (valid registrations first).

<!-- licenses:end -->

Several product names (for example Auro Abacavir Lamivudine, Kivexa, Heteruam) suggest fixed-dose combinations. Verify against the SAHPRA register before relying on them.

<!-- review:begin za-lic-20261105-abacavir-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Showing 5 of 11 registrations. Several product names (for example Auro Abacavir Lamivudine, Kivexa, Heteruam) suggest fixed-dose combinations, even though the records label them as single-ingredient. Verify against the SAHPRA register before relying on them." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-abacavir-2 -->

<!-- review:begin za-lf-20261225-abacavir-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Abacavir the data hold 66 registrations, of which 50 are current and 16 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 29 |
| Dosage form | Fct | 9 |
| Dosage form | solution | 5 |
| Dosage form | effervescent tablet | 2 |
| Dosage form | liquid | 1 |
| Dosage form | capsule | 1 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 31 |
| Formulation | Combination product | 40 |
| Formulation | Single-ingredient product | 10 |
| Registration holder | Viatris Healthcare (Pty) Ltd | 10 |
| Registration holder | Hetero Drugs South Africa (Pty) Ltd | 10 |
| Registration holder | Adcock Ingram Limited | 4 |
| Registration holder | Cipla Medpro Manufacturing (Pty) Ltd | 4 |
| Registration holder | Pharmacare Limited û Woodmead | 3 |
| Registration holder | Other items: 13 | 19 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 50 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-abacavir-1 -->

## Safety Considerations

**Contraindication relations recorded in the knowledge graph (not label text):** liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, kidney disease, pancreatitis, gallbladder disease, lactic acidosis, neutropenia, agranulocytosis, anaemia (including macrocytic anaemia), hypertriglyceridaemia, obesity disorders, myopathy and other muscle diseases (including myositis and dermatomyositis), familial periodic paralysis, and pyoureter.

**Drug interactions:** 93 interactions are recorded in total. Those with a stated severity level are rated **Moderate**:
- Naltrexone
- Orlistat

Other listed interactions have no severity rating, including vitamin A, pantoprazole, omeprazole, lansoprazole, glimepiride, metformin, rosiglitazone, morphine, vancomycin, prednisone, hydrocortisone, amphotericin B and sulfasalazine.

Abacavir is also known to carry a risk of HLA-B*57:01-associated hypersensitivity, which would need careful consideration in any new population.

Label warnings and contraindications were not available in the data compiled. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting evidence is one in vitro combination study in a feline virus model, there are no clinical trials, and feline AIDS is a veterinary condition rather than a human indication. The high TxGNN score reflects similarity to the existing HIV indication and is not evidence of new efficacy.

**To proceed, the following is needed:**
- Confirmation of whether a veterinary indication falls within the scope of this human-use repurposing programme
- Abacavir-alone data (not combination regimens) in FIV or SIV models
- Mechanism of action data from DrugBank
- SAHPRA Professional Information (PI) warnings and contraindications, which are currently a blocking gap for safety screening
- Approved-indication text and EML status for the local registrations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All 11 registrations are valid single-ingredient records" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Showing 5 of 11 registrations. even though the records label them as single-ingredient" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-12-01; earlier version kept in the record) | [ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288) |
| 2026-12-25 | Registration facts for South Africa (counted over 50 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

