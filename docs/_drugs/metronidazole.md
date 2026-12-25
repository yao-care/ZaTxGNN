---
layout: default
title: Metronidazole
parent: Model Prediction Only (L5)
nav_order: 323
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Metronidazole: predicted new indication Pneumocystosis (evidence level L5). Approved use: Anaerobic bacterial infections, giardiasis, bacterial vaginosis…"
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "Cryptococcal meningitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
---

# Metronidazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Metronidazole: From Anaerobic and Protozoal Infections to Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Metronidazole is an antibiotic and antiprotozoal drug originally used for anaerobic bacterial infections, giardiasis, bacterial vaginosis, peritonitis and rosacea.
The TxGNN model's top-ranked prediction is **pneumocystosis**, but there are **no registered clinical trials** and only **10 publications** (reviews and case reports, none with direct evidence for metronidazole in this condition).
The prediction is not mechanistically plausible, and the evidence supports a **Hold** decision for this indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Anaerobic bacterial infections, giardiasis, bacterial vaginosis, peritonitis, rosacea (the SAHPRA registration data compiled for this report contain no approved indication text) |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 51 of 76; 4 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 76 (valid: 51, of which 4 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metronidazole: "Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical." ([DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255), label version 2026-11-02; accessed 2026-11-19.) Based on known information, metronidazole is a nitroimidazole antimicrobial with established efficacy against anaerobic bacteria and protozoa.

For pneumocystosis, the mechanistic link is weak. Pneumocystis is a fungus that lacks the nitroreductase activation pathway that metronidazole depends on. The high TxGNN score most likely reflects network proximity to antiparasitic drugs rather than a true biological rationale. Standard therapy is trimethoprim-sulfamethoxazole.

### Other Predicted Indications Reviewed

Nine further predictions were assessed. Two show somewhat more support, though still limited:

| Rank | Predicted Indication | Evidence Level | Assessment |
|------|------|------|------|
| 9 | Cap polyposis | L3 | Case reports and case series report remission with metronidazole; one paper proposes an anti-inflammatory mechanism. No controlled trials. Candidate for a low-risk exploratory study. |
| 10 | Vulvar ulceration | L3 | Standard treatment for amoebic genital or cutaneous ulcers; used in vulvar Crohn's disease (retrospective study of 22 patients). Benefit depends on cause. |
| 8 | Myiasis | L4 | Used as an adjunct for anaerobic wound infection and odour control; ivermectin and mechanical removal are primary treatments. |
| 3 | Ulcerative proctosigmoiditis | L5 | Only general IBD reviews; metronidazole is proven in Crohn's disease, not ulcerative colitis. |
| 4 | Nocardiosis | L5 | Case reports of brain abscess only; standard therapy is TMP-SMX. |
| 2, 5, 6, 7 | Punctate epithelial keratoconjunctivitis, postmenopausal atrophic vaginitis, cryptococcal meningitis, papillary conjunctivitis | L5 | No plausible mechanism or supporting evidence. |

## Clinical Trial Evidence

Currently no related clinical trials registered. No SANCTR or PACTR entries were identified in the data compiled for this report.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Review | Mayo Clin Proc | Overview of antiparasitic agents; no specific evidence for metronidazole in pneumocystosis |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Review | Am Fam Physician | Metronidazole is the drug of choice for amoebic colitis and trichomoniasis; trimethoprim-sulfamethoxazole is used for Pneumocystis pneumonia |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Review | Clin Pharmacokinet | Pharmacokinetic rationale for antiprotozoal therapy |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Review | Clin Pharm | Infectious complications of AIDS, including Pneumocystis pneumonia |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Review | Top Antivir Med | HIV-related opportunistic infections remain relevant |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Review | Rev Infect Dis | Critique of antimicrobial prophylaxis trials |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | Case report | Am Rev Respir Dis | Pneumocystis and CMV pneumonia in a patient previously treated with metronidazole for diarrhoea (not a treatment report) |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | Case report | Kansenshogaku Zasshi | Two AIDS patients; metronidazole used for amoebic dysentery, not for Pneumocystis |
| [16496064](https://pubmed.ncbi.nlm.nih.gov/16496064/) | 2005 | Case report | J Formos Med Assoc | AIDS patient with CMV and amoebic colitis causing colon perforation |
| [42178576](https://pubmed.ncbi.nlm.nih.gov/42178576/) | 2026 | Case report | J Med Case Rep | Streptococcus intermedius cerebellar abscess in sarcoidosis |

None of these papers shows that metronidazole treats pneumocystosis.

<!-- review:begin za-lt-20261225-metronidazole-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Metronidazole is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT04792710](https://clinicaltrials.gov/study/NCT04792710) | Kefazolin Versus Kefazolin Plus Metronidazole to Reduce Postpartum Infection | Phase 4 | Unknown | 1000 | Kalafong Provincial Tertiary Hospital | 2021-03-08 – 2022-06-30 |
| [NCT00230971](https://clinicaltrials.gov/study/NCT00230971) | Study Comparing Tigecycline Versus Ceftriaxone Sodium Plus Metronidazole in Complicated Intra-abdominal Infection (cIAI) | Phase 4 | Completed | 473 | Bellville · Kuilsriver · Parow and 2 more | 2005-10 – 2008-09 |
| [NCT01499290](https://clinicaltrials.gov/study/NCT01499290) | Compare Ceftazidime-Avibactam + Metronidazole Versus Meropenem for Hospitalized Adults With Complicated Intra-Abdominal Infections | Phase 3 | Completed | 493 | Research Site | 2012-03 – 2014-04 |
| [NCT01644643](https://clinicaltrials.gov/study/NCT01644643) | Ceftazidime-Avibactam for the Treatment of Infections Due to Ceftazidime Resistant Pathogens | Phase 3 | Completed | 345 | Research Site | 2013-01 – 2014-09 |
| [NCT03217136](https://clinicaltrials.gov/study/NCT03217136) | MK-7625A Plus Metronidazole Versus Meropenem in Pediatric Participants With Complicated Intra-Abdominal Infection (cIAI) (MK-7625A-035) | Phase 2 | Completed | 94 | Molotlegi Street ( Site 1901) · Red Cross War Memorial Children's Hospital ( Site 1902) | 2018-04-03 – 2020-03-16 |
| [NCT07566754](https://clinicaltrials.gov/study/NCT07566754) | MOTIF@FRESH: Modifying Organisms Transvaginally in Females @ FRESH | Phase 2 | Recruiting | 75 | FRESH Clinic | 2026-09-22 – 2028-12 |
| [NCT07875673](https://clinicaltrials.gov/study/NCT07875673) | A Study to Test New Investigational Drugs (LCFA-01and LC103) for Bacterial Vaginosis (BV) Treatment | Phase 1 | Not Yet Recruiting | 280 | CAPRISA Centre for the AIDS Programme of Research · FRESH (Females Rising through Education, Support and Health) | 2027-02-03 – 2028-05-20 |
| [NCT06135974](https://clinicaltrials.gov/study/NCT06135974) | Vaginal lIve Biotherapeutic RANdomized Trial | Early Phase 1 | Completed | 24 | CAPRISA - Vulindlela | 2024-02-01 – 2025-02-18 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 8 trials found, 8 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-metronidazole-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/20.2.6/0347 | Dynametron | tablet | Valid |
| 28/20.2.6/0036 | Merck-Metronidazole 200 | tablet | Valid |
| 29/20.2.6/0745 | Bemetrazole | tablet | Valid |
| 32/20.2/0218 | Metagyl | tablet | Valid |
| 32/20.2/0219 | Metagyl forte | tablet | Valid |

Showing 5 of 76 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status was not included in the data compiled for this report.

<!-- review:begin za-lic-20261105-metronidazole-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are valid single-ingredient products. Essential Medicines List status was not included in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-metronidazole-1 -->

<!-- review:begin za-lf-20261225-metronidazole-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Metronidazole the data hold 76 registrations, of which 51 are current and 25 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 38 |
| Dosage form | infusion | 5 |
| Dosage form | suppository | 2 |
| Dosage form | solution | 2 |
| Dosage form | gel | 1 |
| Dosage form | vaginal gel | 1 |
| Dosage form | suspension | 1 |
| Pharmacological classification | 20.2.6 Medicines against protozoa | 31 |
| Pharmacological classification | 20.2 Other than antibiotics | 8 |
| Pharmacological classification | 13.4.2 Emollients and protectives | 1 |
| Pharmacological classification | 17.1 Peripherally acting muscle relaxants | 1 |
| Pharmacological classification | A 200206, MEDICINES AGAINST PROTOZOA | 1 |
| Formulation | Single-ingredient product | 39 |
| Formulation | Combination product | 12 |
| Registration holder | Ascendis Pharma (Pty) Ltd | 6 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 6 |
| Registration holder | Dezzo Trading 392 (Pty) Ltd | 4 |
| Registration holder | Bliss Pharmaceuticals (Pty) Ltd | 4 |
| Registration holder | Innovata Pharmaceuticals | 3 |
| Registration holder | Other items: 17 | 24 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 51 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-metronidazole-1 -->

## Safety Considerations

**Contraindication-related diseases (knowledge graph, not label text):** the knowledge graph links metronidazole to caution in liver failure and liver disease, epilepsy and brain disease, kidney disease, blood disorders (neutropenia, leukopenia, agranulocytosis, blood coagulation disease), peripheral neuropathy and other peripheral nervous system disease, optic nerve and visual pathway disease, non-infectious meningitis, congestive heart failure, diabetes and diabetic ketoacidosis, gout, gallbladder disease, dermatitis, pyoureter and substance abuse or dependence. These must be verified against the approved Professional Information.

**Drug interactions:** 100 interactions were identified (DDInter). Notable examples:
- **Major:** Ethanol
- **Moderate:** Paclitaxel, adalimumab, trastuzumab emtansine, ethinylestradiol, estradiol, butalbital, amobarbital, amiodarone, celecoxib, loperamide
- **Minor:** Abiraterone, tramadol, famotidine, salbutamol, alfuzosin, amisulpride, amitriptyline, anagrelide, propofol

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- Pneumocystosis is predicted on model score alone (L5). There are no trials, no supporting literature, and no plausible mechanism, and effective standard therapy exists.
- If the portfolio is to be pursued, cap polyposis and etiology-specific vulvar ulceration (L3) are better candidates for exploratory research than the top-ranked prediction.

**To proceed, the following is needed:**
- Mechanism of action data for metronidazole
- SAHPRA package insert warnings and contraindications (a blocking gap for safety screening)
- SAHPRA-approved indication text for each registration
- For cap polyposis or vulvar ulceration: a systematic literature review and a controlled or prospective study design
- Confirmation of route compatibility with the registered oral, intravenous and vaginal formulations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-25 | Registration facts for South Africa (counted over 51 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 8 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

