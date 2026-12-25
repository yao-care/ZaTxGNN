---
layout: default
title: Vilanterol
parent: Model Prediction Only (L5)
nav_order: 471
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "VILANTEROL"
predicted_indications: ["hyperlucent lung", "tracheal stenosis", "bronchial neoplasm (disease)", "respiratory malformation", "tracheal calcification", "laryngotracheitis"]
description: "Vilanterol: predicted new indication Hyperlucent lung (evidence level L5). In South Africa: 6 SAHPRA registrations (6 valid)"
---

# Vilanterol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Vilanterol: Hyperlucent lung
{: .text-alpha }

## One-Sentence Summary

Vilanterol is a long-acting beta2-agonist (LABA) bronchodilator, originally used to treat chronic obstructive pulmonary disease (COPD) and asthma.
with **26 clinical trials** and **20 publications** currently supporting this direction.
Obstructive lung disease overlaps almost completely with vilanterol's existing indications, so this is better read as confirmation of current use than as true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hyperlucent lung |
| TxGNN Prediction Score | 0.9972 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 6 of 6) |
| Number of SAHPRA Registrations | 6 (valid: 6) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluticasone furoate and vilanterol (a combination product containing vilanterol): "The pharmacologic effects of beta 2 -adrenergic agonist drugs, including vilanterol, are at least in part attributable to stimulation of intracellular adenyl cyclase, the enzyme that catalyzes the conversion of adenosine triphosphate (ATP) to cyclic-3′,5′-adenosine monophosphate (cyclic AMP)." ([DailyMed: fluticasone furoate and vilanterol prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a761487-c300-451a-8537-3196c00c11b5), label version 2024-11-21; accessed 2026-11-19.) From established pharmacology, vilanterol is a long-acting beta2-adrenoceptor agonist. It relaxes airway smooth muscle and produces bronchodilation with once-daily dosing. It is used in fixed-dose inhalers combined with an inhaled corticosteroid (fluticasone furoate) and/or a long-acting muscarinic antagonist (umeclidinium).

Obstructive lung disease is essentially the same disease space as vilanterol's existing indications (COPD, asthma). The high TxGNN score therefore mainly confirms current use. Large Phase 3 randomised trials (IMPACT, FULFIL, HZA106829) show improvements in lung function and reductions in exacerbations. A post hoc analysis of IMPACT also reported a reduction in all-cause mortality with triple therapy (fluticasone furoate/umeclidinium/vilanterol) compared with dual therapy.

The other predictions in the ranking are weakly supported:
- **Structural or anatomical conditions** (compensatory, interstitial and congenital lobar emphysema, tracheal stenosis, tracheal calcification, hyperlucent lung): bronchodilation is not expected to modify these, and no trials or literature were found. They most likely reflect shared terms or network proximity to emphysema and COPD.
- **Bronchial neoplasm**: no antitumour mechanism is established. The only signal is a perioperative bronchodilator trial in lung cancer patients with COPD, which addresses the comorbid COPD rather than the tumour.
- **Respiratory malformation and laryngotracheitis**: no relevant evidence was found.

## Clinical Trial Evidence

The table lists the most relevant trials (Phase 3 randomised trials first). All are vilanterol-containing regimens unless noted. No SANCTR or PACTR identifiers were available in the data compiled for this report.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03162055](https://clinicaltrials.gov/study/NCT03162055) | Phase 3 | Completed | 1119 | Glycopyrronium/formoterol vs umeclidinium/vilanterol over 24 weeks in moderate to very severe COPD (AERISTO) |
| [NCT05062304](https://clinicaltrials.gov/study/NCT05062304) | N/A (registry) | Completed | 17281 | Once-daily single-inhaler triple vs dual therapy in COPD (IMPACT); registry entry for a real-world replication of the trial |
| [NCT01134042](https://clinicaltrials.gov/study/NCT01134042) | Phase 3 | Completed | 587 | Fluticasone furoate/vilanterol vs fluticasone furoate alone vs fluticasone propionate in persistent asthma, 24 weeks |
| [NCT01686633](https://clinicaltrials.gov/study/NCT01686633) | Phase 3 | Completed | 1040 | Fluticasone furoate/vilanterol 200/25 and 100/25 mcg vs fluticasone furoate 100 mcg in moderate to severe persistent asthma, 12 weeks |
| [NCT02301975](https://clinicaltrials.gov/study/NCT02301975) | Phase 3 | Completed | 1526 | Once-daily fluticasone furoate/vilanterol vs twice-daily fluticasone propionate/salmeterol in adequately controlled persistent asthma (non-inferiority) |
| [NCT01706198](https://clinicaltrials.gov/study/NCT01706198) | Phase 3 | Completed | 4233 | Open-label 12-month effectiveness study of fluticasone furoate/vilanterol vs usual maintenance therapy in asthma |
| [NCT02094937](https://clinicaltrials.gov/study/NCT02094937) | Phase 3 | Completed | 430 | Fluticasone furoate step-down from fluticasone furoate/vilanterol in well-controlled asthma (Japanese subjects) |
| [NCT01342913](https://clinicaltrials.gov/study/NCT01342913) | Phase 3 | Completed | 528 | 24-hour lung function of fluticasone furoate/vilanterol once daily vs salmeterol/fluticasone propionate twice daily in COPD |
| [NCT01777334](https://clinicaltrials.gov/study/NCT01777334) | Phase 3 | Completed | 905 | Umeclidinium/vilanterol vs tiotropium over 24 weeks in COPD (trough FEV1) |
| [NCT02487446](https://clinicaltrials.gov/study/NCT02487446) | Phase 3 | Completed | 357 | Indacaterol/glycopyrronium vs umeclidinium/vilanterol in moderate to severe COPD (crossover) |

The data compiled for this report also include other completed Phase 3 vilanterol studies in COPD and asthma, early-phase pharmacokinetic and safety studies, and several withdrawn trials with no participants (for example NCT04671355, NCT01435902 and NCT02731846).

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29668352](https://pubmed.ncbi.nlm.nih.gov/29668352/) | 2018 | RCT | N Engl J Med | Once-daily single-inhaler triple vs dual therapy in COPD (IMPACT) |
| [28375647](https://pubmed.ncbi.nlm.nih.gov/28375647/) | 2017 | RCT | Am J Respir Crit Care Med | FULFIL trial: once-daily triple therapy vs ICS/LABA in COPD |
| [32162970](https://pubmed.ncbi.nlm.nih.gov/32162970/) | 2020 | RCT (post hoc) | Am J Respir Crit Care Med | Reduction in all-cause mortality with fluticasone furoate/umeclidinium/vilanterol vs umeclidinium/vilanterol, using complete vital status data |
| [32918892](https://pubmed.ncbi.nlm.nih.gov/32918892/) | 2021 | RCT | Lancet Respir Med | CAPTAIN: triple therapy vs fluticasone furoate/vilanterol in inadequately controlled asthma (Phase 3A) |
| [35849317](https://pubmed.ncbi.nlm.nih.gov/35849317/) | 2022 | Network meta-analysis | Adv Ther | Comparative efficacy of fluticasone furoate/umeclidinium/vilanterol vs other triple and dual therapies in COPD |
| [39696097](https://pubmed.ncbi.nlm.nih.gov/39696097/) | 2024 | Systematic review / meta-analysis | BMC Pulm Med | Umeclidinium/vilanterol vs other bronchodilators in COPD |
| [39797646](https://pubmed.ncbi.nlm.nih.gov/39797646/) | 2024 | Cohort study | BMJ | Comparative effectiveness and safety of two single-inhaler triple therapies in routine COPD care |
| [31389190](https://pubmed.ncbi.nlm.nih.gov/31389190/) | 2019 | Systematic review | Clin Respir J | Fixed-dose umeclidinium/vilanterol in COPD |
| [28956463](https://pubmed.ncbi.nlm.nih.gov/28956463/) | 2017 | Review | Expert Rev Respir Med | Fluticasone furoate/vilanterol for COPD |
| [23232038](https://pubmed.ncbi.nlm.nih.gov/23232038/) | 2013 | Clinical pharmacology | Pulm Pharmacol Ther | Vilanterol well tolerated in healthy subjects, with prolonged bronchodilation in asthma and COPD |

<!-- review:begin za-lt-20261225-vilanterol-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Vilanterol is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01313676](https://clinicaltrials.gov/study/NCT01313676) | Study to Evaluate the Effect of Fluticasone Furoate/Vilanterol on Survival in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 16568 | GSK Investigational Site | 2011-01-25 – 2015-07-15 |
| [NCT02164513](https://clinicaltrials.gov/study/NCT02164513) | A Study Comparing the Efficacy, Safety and Tolerability of Fixed Dose Combination (FDC) of FF/UMEC/VI With the FDC of FF/VI and UMEC/VI; Administered… | Phase 3 | Completed | 10355 | GSK Investigational Site | 2014-06-30 – 2017-07-17 |
| [NCT02105974](https://clinicaltrials.gov/study/NCT02105974) | Study Evaluating the Efficacy and Safety of Fluticasone Furoate/Vilanterol Inhalation Powder (FF/VI) Compared With Vilanterol Inhalation Powder (VI) i… | Phase 3 | Completed | 1621 | GSK Investigational Site | 2014-04-07 – 2015-07-08 |
| [NCT01323621](https://clinicaltrials.gov/study/NCT01323621) | Study Evaluating the 24-Hour Pulmonary Function Profile of Fluticasone Furoate (FF) /GW642444 (Vilanterol) (VI) Inhalation Powder 100/25mcg Once Daily… | Phase 3 | Completed | 512 | GSK Investigational Site | 2011-03-18 – 2012-01-24 |
| [NCT01899742](https://clinicaltrials.gov/study/NCT01899742) | The Purpose of the This Study is to Evaluate the Spirometric Effect (Trough FEV1) of Umeclidinium/Vilanterol 62.5/25 mcg Once Daily Compared With Tiot… | Phase 3 | Completed | 497 | GSK Investigational Site | 2014-09-15 – 2015-07-22 |
| [NCT01573767](https://clinicaltrials.gov/study/NCT01573767) | Dose-ranging Study of Vilanterol (VI) Inhalation Powder in Children | Phase 2 | Completed | 463 | GSK Investigational Site | 2012-04 – 2014-04 |
| [NCT02570165](https://clinicaltrials.gov/study/NCT02570165) | Dose-Finding Study of Batefenterol (GSK961081) Via Dry Powder Inhaler in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2 | Completed | 325 | GSK Investigational Site | 2015-11-06 – 2016-07-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 7 trials found, 7 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-vilanterol-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 48/21.5.1/0247 | Revinty Ellipta 92/22 Μg | inhaler | Valid |
| 48/21.5.1/0248 | Revinty Ellipta 184/22 Μg | inhaler | Valid |
| 48/21.5.1/0250 | Relvar ellipta 184/22ug 30 dose | inhaler | Valid |
| 48/21.5.1/249 | Relvar ellipta 92/22ug 30 dose | inhaler | Valid |
| 52/21.5.1/0177 | Trelegy Ellipta | inhaler | Valid |

Showing 5 of 6 registrations (valid registrations first).

<!-- licenses:end -->

The data compiled for this report did not include Essential Medicines List (EML) status.

<!-- review:begin za-lic-20261105-vilanterol-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are currently valid. The data compiled for this report did not include Essential Medicines List (EML) status." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-vilanterol-1 -->

<!-- review:begin za-lf-20261225-vilanterol-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Vilanterol the data hold 6 registrations, of which 6 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | inhaler | 5 |
| Dosage form | delivered dose | 1 |
| Pharmacological classification | 21.5.1 Corticosteroids and analogues | 4 |
| Formulation | Combination product | 6 |
| Registration holder | GlaxoSmithKline South Africa (Pty) Limited | 6 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 6 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-vilanterol-1 -->

## Safety Considerations

**Drug Interactions**

The interaction search returned 100 interacting drugs. The first 20 returned (not a ranked selection) were mostly Moderate or Minor severity:
- **Antidiabetic agents (Moderate):** acarbose, albiglutide, alogliptin, canagliflozin, chlorpropamide, dapagliflozin, dulaglutide and empagliflozin. Beta2-agonists can raise blood glucose, so glycaemic control may need closer monitoring.
- **Sympathomimetics (Moderate):** ephedrine, epinephrine and diethylpropion, which may add to beta-adrenergic effects.
- **QT-prolonging or related agents (Moderate):** cisapride, clarithromycin and dolasetron.
- **Corticosteroids (Minor):** beclomethasone, betamethasone, budesonide and dexamethasone.

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available in the data compiled for this report. Please refer to the PI for safety information, including cardiovascular effects and pneumonia risk with LABA/ICS combinations. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple completed Phase 3 randomised trials and large RCT publications support vilanterol-containing regimens in COPD and asthma. The other nine predicted indications have no or only indirect evidence and should stay on **Hold**, except bronchial neoplasm, which is a research question only.

**To proceed, the following is needed:**
- The SAHPRA Professional Information (indications, warnings, contraindications) for the registered products, which was not available in the data compiled for this report
- Confirmation that use stays within the approved COPD and asthma populations, particularly for the mono-component and triple-therapy products
- Monitoring of cardiovascular risk and pneumonia risk associated with LABA/ICS combinations
- Glycaemic monitoring in patients on antidiabetic medicines
- Mechanism of action data from DrugBank to complete the mechanistic analysis

<!-- review:begin za-lic-20261124b-vilanterol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "contraindications) for both registered products," Corrected: this next-step item stated a fixed number of registrations that does not match the SAHPRA registration data as of 2026-11-23; the number was removed and the suggested step is unchanged. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-vilanterol-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fluticasone furoate and vilanterol prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a761487-c300-451a-8537-3196c00c11b5) |
| 2026-11-24 | Corrected: "contraindications) for both registered products," | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 6 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 7 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

