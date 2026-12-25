---
layout: default
title: Doravirine
parent: Model Prediction Only (L5)
nav_order: 198
evidence_level: L5
indication_count: 3
monitor_inn: "DORAVIRINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-01
description: "Doravirine: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease and AIDS"
---

# Doravirine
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

## Doravirine: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Doravirine is an antiretroviral drug (a non-nucleoside reverse transcriptase inhibitor) that has a relation recorded in the knowledge graph for HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, but there are **0 clinical trials** and **0 publications** directly studying this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease and AIDS (relations recorded in the knowledge graph; the local licence record contains no indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 2 of 2) |
| Number of SAHPRA Registrations | 2 (valid: 2) |
| Number of approvals | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for doravirine: "Doravirine is an antiretroviral drug. […] Doravirine is a pyridinone non-nucleoside reverse transcriptase inhibitor of HIV-1 and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). The inhibitory concentration at 50% (IC 50 ) of doravirine for RNA-dependent DNA polymerization of recombinant wild-type HIV-1 RT in a biochemical assay was 12.2±2.0 nM (n=3)." ([DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25), label version 2026-07-09; accessed 2026-11-19.) From general knowledge of the drug class, doravirine is a non-nucleoside reverse transcriptase inhibitor (NNRTI) that acts against HIV-1.

Feline immunodeficiency virus (FIV) is a lentivirus that also uses a reverse transcriptase, so a theoretical link exists. However, NNRTIs are generally poorly active against reverse transcriptases of non-HIV-1 lentiviruses, because the NNRTI binding pocket differs structurally. The very high score (0.9993) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Confidence in the prediction is therefore low.

Two other predictions were also generated, with similar scores:
- **Simian immunodeficiency virus infection** (score 0.9993): biologically plausible because SIV is a standard animal model for HIV. However, SIV strains resembling HIV-2 are intrinsically resistant to many NNRTIs. The only retrieved paper concerns islatravir, a different drug, in human HIV-1, so it gives no direct support.
- **A rare neurodevelopmental disorder with ataxic gait, absent speech and decreased cortical white matter** (score 0.9991): no plausible mechanistic link was found, and this is likely a false positive.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for feline acquired immunodeficiency syndrome.

<!-- review:begin za-lt-20261225-doravirine-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Doravirine is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT05630638](https://clinicaltrials.gov/study/NCT05630638) | Doravirine Dose Optimisation in Pregnancy | Phase 4 | Recruiting | 76 | Desmond Tutu Health Foundation | 2023-10-10 – 2028-07 |
| [NCT04433780](https://clinicaltrials.gov/study/NCT04433780) | DORA: A Doravirine-based First-line Antiretroviral Therapy for Women of Reproductive Potential Living With HIV | Phase 3 | Completed | 133 | Charlotte Maxeke Johannesburg Academic Hospital · Sunnyside Office Park | 2021-01-04 – 2023-03-31 |
| [NCT04429152](https://clinicaltrials.gov/study/NCT04429152) | ADORE: Efficacy of DORavirine in Adults Living With HIV Experiencing Virological Failure on First-line Efavirenz-based Antiretroviral Therapy With NNR… | Phase 3 | Unknown | 25 | Charlotte Maxeke Johannesburg Academic Hospital · Sunnyside Office Park · Wits RHI Yeoville Clinic | 2021-02-09 – 2023-09 |
| [NCT04375800](https://clinicaltrials.gov/study/NCT04375800) | Doravirine (DOR) in Human Immunodeficiency Virus (HIV)-Infected Children Aged 4 Weeks to <12 Years and <45 kg (MK-1439-066) | Phase 2 | Recruiting | 84 | FARMOVS PTY LTD ( Site 0601) · Perinatal HIV Research Unit ( Site 0602) · Wits Reproductive Health and HIV Institute (WRHI) ( Site 0603) and 5 more | 2021-02-03 – 2034-04-11 |
| [NCT03332095](https://clinicaltrials.gov/study/NCT03332095) | Evaluating the Pharmacokinetics, Safety, and Tolerability of Doravirine (MK-1439) and Doravirine/Lamivudine/Tenofovir Disoproxil Fumarate (MK-1439A) i… | Phase 1/2 | Completed | 55 | Soweto IMPAACT CRS | 2018-07-02 – 2022-05-25 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-doravirine-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 53/20.2.8/0232 | Pifeltro | Fct | Valid |
| 53/20.2.8/0233 | Delstrigo | Fct | Valid |

<!-- licenses:end -->

Delstrigo is a registered product, and the data compiled for this report do not describe how doravirine is licensed or marketed as a single ingredient. Essential Medicines List inclusion status was not available.

<!-- review:begin za-lf-20261225-doravirine-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Doravirine the data hold 2 registrations, of which 2 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | Fct | 2 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 2 |
| Formulation | Single-ingredient product | 1 |
| Formulation | Combination product | 1 |
| Registration holder | MSD (Pty) Ltd | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 2 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-doravirine-1 -->

## Safety Considerations

**Drug Interactions:** The interaction search returned 59 entries; the 20 listed here include the following.
- **Major:** dexamethasone, lumacaftor
- **Moderate:** glycerol phenylbutyrate, metreleptin, troglitazone, deferasirox, praziquantel, griseofulvin
- **Minor:** aprepitant, cimetidine, clarithromycin, clotrimazole, miconazole, cobicistat, ticagrelor, ivacaftor, zafirlukast, chloramphenicol, erythromycin, fluconazole

For warnings and contraindications, please refer to the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score. No clinical trials or publications directly study doravirine in this disease, so the evidence level is L5. The known weak activity of NNRTIs against non-HIV-1 lentiviral reverse transcriptases further lowers confidence. Feline AIDS is a veterinary condition, which also raises questions about relevance to South African human healthcare.

**To proceed, the following is needed:**
- In vitro activity data of doravirine against FIV (and SIV) reverse transcriptase
- Mechanism of action data for doravirine
- Package insert warnings and contraindications from SAHPRA (a blocking gap for safety screening)
- A decision on whether a veterinary or animal-model indication is within the scope of this evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |
| 2026-12-25 | Registration facts for South Africa (counted over 2 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

