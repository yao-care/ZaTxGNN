---
layout: default
title: Warfarin
parent: Model Prediction Only (L5)
nav_order: 475
drugbank_id: DB00682
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Warfarin: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). Approved use: Pulmonary embolism, thrombotic disease, intracranial embolism"
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
---

# Warfarin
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

## Warfarin: From Thrombotic Disease to Heparin Cofactor 2 Deficiency
{: .text-alpha }

## One-Sentence Summary

Warfarin is an oral vitamin K antagonist anticoagulant, originally used to treat and prevent pulmonary embolism, thrombotic disease and intracranial embolism.
The TxGNN model predicts it may be effective for **Heparin Cofactor II Deficiency** (a rare inherited thrombophilia), but the supporting evidence is limited to **3 case reports** and **no registered clinical trials**.
Of the top 10 predictions, the one with the strongest evidence is **Thrombophilia** (1 Phase 3 trial and 19 publications), although this largely overlaps with warfarin's existing use.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary embolism, thrombotic disease, intracranial embolism (the SAHPRA record has no indication text) |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 17 of 23; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 23 (valid: 17, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for warfarin: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), label version 2026-10-28; accessed 2026-11-19.) Warfarin is a vitamin K antagonist and is well known to reduce the synthesis of clotting factors II, VII, IX and X. Its efficacy in venous thromboembolism has been established.

Heparin cofactor II deficiency is an inherited thrombophilia, meaning a tendency to form clots. Long-term anticoagulation is a plausible approach for patients with recurrent thrombosis. This is effectively an extension of warfarin's existing thrombotic indication rather than true repurposing. The TxGNN score most likely reflects the shared thrombosis phenotype.

The other predictions fall into three groups:

- **Thrombotic and thrombophilic conditions** (factor V excess with spontaneous thrombosis, antithrombin deficiency type 2, thrombophilia): mechanistically coherent, but they overlap with existing use.
- **Rheumatoid arthritis** (0.9921) and **benign breast conditions** (breast fibrocystic disease 0.9920, benign mammary dysplasia 0.9910): no plausible therapeutic mechanism. These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
- **Migraine**: several case reports describe remission on warfarin, and a hypothesis involving microembolism or hypercoagulability exists. It remains speculative, and warfarin's bleeding risk and narrow therapeutic index are major barriers.

---

## Clinical Trial Evidence

No clinical trials are registered for the top predicted indication, heparin cofactor 2 deficiency. The trials below relate to other predictions and are included for context.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Phase 3 | Unknown | 300 | D-dimer-guided duration of oral anticoagulant therapy after unprovoked DVT (thrombophilia). Relevant to thrombosis management, but no results are available and it is not specific to thrombophilia. |
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Completed | 3520 | Paediatric pharmacokinetic study of understudied drugs (migraine). It does not test warfarin efficacy. |
| [NCT01311622](https://clinicaltrials.gov/study/NCT01311622) | Phase 1 | Completed | 15 | Warfarin used as a probe drug in an interaction study with fostamatinib (rheumatoid arthritis). No efficacy testing. |
| [NCT04246762](https://clinicaltrials.gov/study/NCT04246762) | Phase 1 | Completed | 17 | Effect of olokizumab on CYP substrates, including S-warfarin, in rheumatoid arthritis. No therapeutic intent. |
| [NCT01636557](https://clinicaltrials.gov/study/NCT01636557) | Phase 1 | Completed | 12 | Sirukumab CYP interaction study with warfarin as a probe (rheumatoid arthritis). No therapeutic intent. |
| [NCT05392127](https://clinicaltrials.gov/study/NCT05392127) | Phase 1 | Completed | 24 | SHR0302 interaction study in healthy volunteers using S-warfarin as a probe. Not a treatment study. |

No SANCTR or PACTR identifiers were found in the data compiled for this report.

---

## Literature Evidence

**Heparin cofactor II deficiency (top prediction):** all three publications are case reports.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Case report | Kyobu Geka | Right ventricular thrombus in a 14-year-old with familial heparin cofactor II deficiency. |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Case report | Nihon Kyobu Shikkan Gakkai Zasshi | Congenital antithrombin deficiency with pulmonary infarction. The patient was on warfarin for 7 years and was then switched to low-dose heparin. |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Case report (family) | Journal of UOEH | Family with multiple thromboses from infancy. A child started on warfarin had recurrent DVT. |

**Selected publications for other predictions:**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39233011](https://pubmed.ncbi.nlm.nih.gov/39233011/) | 2024 | Review/Cohort | J Thromb Haemost | ISTH communication on DOACs for secondary VTE prevention in severe thrombophilia. Evidence comes only from cohort or single-centre studies. |
| [39244017](https://pubmed.ncbi.nlm.nih.gov/39244017/) | 2024 | Review | Presse Med | Impact of thrombophilia on VTE management. |
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | Diagnosis and treatment of lower extremity VTE. |
| [29582922](https://pubmed.ncbi.nlm.nih.gov/29582922/) | 2017 | Case report | Hamostaseologie | Unprovoked VTE in a young patient with antithrombin type IIB deficiency (antithrombin deficiency type 2). |
| [22222938](https://pubmed.ncbi.nlm.nih.gov/22222938/) | 2012 | Review | Neurol Sci | Migraine remission on warfarin in a patient treated for pulmonary embolism, with discussion of anticoagulants for migraine prophylaxis. |
| [28960288](https://pubmed.ncbi.nlm.nih.gov/28960288/) | 2017 | Case report | Headache | Migraine with aura resolved on warfarin but recurred on apixaban. |
| [8140017](https://pubmed.ncbi.nlm.nih.gov/8140017/) | 1994 | Case report | Postgrad Med J | Migraine abolished by warfarin, with a double-blind placebo rechallenge in one patient. |
| [16716139](https://pubmed.ncbi.nlm.nih.gov/16716139/) | 2006 | Case report/Review | Pharmacotherapy | Leflunomide-warfarin interaction (rheumatoid arthritis). The warfarin dose needed a 22% reduction. |
| [1591422](https://pubmed.ncbi.nlm.nih.gov/1591422/) | 1992 | Case report | Ann Pharmacother | Danazol potentiates warfarin's anticoagulant effect. This is an interaction report, not evidence of benefit in fibrocystic breast disease. |

---

<!-- review:begin za-lt-20261225-warfarin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Warfarin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Alberton · Benoni · Bloemfontein and 10 more | 2008-11 – 2013-05 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1562 Boehringer Ingelheim Investigational Site · 1160.26.1569 Boehringer Ingelheim Investigational Site · 1160.26.1561 Boehringer Ingelheim Investigational Site and 6 more | 2005-12 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Bloemfontein Free State · Bloemfontein Orange Free State · Cape Town and 10 more | 2006-12 – 2010-09 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Investigational Site 4912 · Investigational Site 4907 · Investigational Site 4901 and 8 more | 2009-10 – 2013-04 |
| [NCT00643201](https://clinicaltrials.gov/study/NCT00643201) | Efficacy and Safety Study of Apixaban for the Treatment of Deep Vein Thrombosis or Pulmonary Embolism | Phase 3 | Completed | 5614 | Local Institution | 2008-07 – 2013-03 |
| [NCT00580216](https://clinicaltrials.gov/study/NCT00580216) | Evaluation of Weekly Idrabiotaparinux Sodium Versus Oral Adjusted-dose Warfarin to Prevent Stroke and Systemic Thromboembolic Events in Patients With… | Phase 3 | Terminated | 3773 | Sanofi-Aventis Investigational Site Number 710011 · Sanofi-Aventis Investigational Site Number 710007 · Sanofi-Aventis Investigational Site Number 710017 and 11 more | 2007-12 – 2010-10 |
| [NCT00345618](https://clinicaltrials.gov/study/NCT00345618) | Clinical Study Assessing Idrabiotaparinux Sodium Injections Once-weekly in Pulmonary Embolism Therapeutic Approach | Phase 3 | Completed | 3202 | Sanofi-Aventis Administrative Office | 2006-06 – 2010-10 |
| [NCT00329238](https://clinicaltrials.gov/study/NCT00329238) | Secondary Prevention of Venous Thrombo Embolism (VTE). | Phase 3 | Completed | 2867 | 1160.47.27001 Boehringer Ingelheim Investigational Site · 1160.47.27002 Boehringer Ingelheim Investigational Site · 1160.47.27006 Boehringer Ingelheim Investigational Site and 3 more | 2006-05 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.27001 Boehringer Ingelheim Investigational Site · 1160.46.27013 Boehringer Ingelheim Investigational Site · 1160.46.27007 Boehringer Ingelheim Investigational Site and 5 more | 2008-04 |
| [NCT00291330](https://clinicaltrials.gov/study/NCT00291330) | Efficacy and Safety of Dabigatran Compared to Warfarin for 6 Month Treatment of Acute Symptomatic Venous Thromboembolism | Phase 3 | Completed | 2564 | 1160.53.27007 Boehringer Ingelheim Investigational Site · 1160.53.27001 Boehringer Ingelheim Investigational Site · 1160.53.27002 Boehringer Ingelheim Investigational Site and 6 more | 2006-02 |
| [NCT00938730](https://clinicaltrials.gov/study/NCT00938730) | A Study Evaluating Safety and Tolerability of YM150 Compared to Warfarin in Subjects With Atrial Fibrillation | Phase 2 | Completed | 1280 | Bellville · Benoni · Centurion and 6 more | 2009-06 – 2010-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 16 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-warfarin-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 49/8.2/1056 | Warfarin 5Mg Austell | tablet | Valid |
| 54/8.2/0676 | Segavin 5 Mg | tablet | Valid (status not confirmed by SAHPRA) |
| 54/8.2/0680.676 | Warfarin 5 Unicorn | tablet | Valid (status not confirmed by SAHPRA) |
| 56/8.2/0658 | Warfarin 5 Biotech | tablet | Valid |
| A38/8.2/0422 | Cipla-warfarin | tablet | Valid |

Showing 5 of 23 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status was not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-warfarin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Warfarin has 1 valid single-ingredient registration in South Africa. Essential Medicines List (EML) status was not available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-warfarin-1 -->

---

<!-- review:begin za-lf-20261225-warfarin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Warfarin the data hold 23 registrations, of which 17 are current and 6 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 16 |
| Pharmacological classification | 8.2 Anticoagulants | 2 |
| Pharmacological classification | A 0802, ANTICOAGULANTS | 1 |
| Formulation | Single-ingredient product | 16 |
| Formulation | Combination product | 1 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 9 |
| Registration holder | Biotech Laboratories (Pty) Ltd | 2 |
| Registration holder | Cipla Medpro (Pty) Ltd | 1 |
| Registration holder | Pharmacare Limited û Woodmead | 1 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 1 |
| Registration holder | Other items: 1 | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 17 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-warfarin-1 -->

## Safety Considerations

**Contraindication-related conditions (from a knowledge graph, not label text).** The TxGNN knowledge graph links warfarin to contraindication edges for the following conditions, and these should be checked against the SAHPRA Professional Information (PI):

- **Cardiovascular and metabolic:** hypertension, congestive heart failure, hyperlipidaemia, hypothyroidism
- **Hepatic and biliary:** liver failure and liver disease, gallbladder disease, cholestasis
- **Renal:** impaired renal function, nephrotic syndrome
- **Haematological:** blood coagulation disease, anaemia
- **Psychiatric:** psychotic disorders, mental disorders, substance abuse/dependence
- **Other:** connective tissue disease, bone and cartilage disease, chronic diarrhoeal disease

**Drug interactions.** The interaction query returned 100 records. The main ones from the first 20 reviewed are:

- **Major:** acetylsalicylic acid (aspirin), metronidazole
- **Moderate:** ranitidine, rabeprazole, doxycycline, amoxicillin, metformin, bupropion, aprepitant, mesalazine, balsalazide, chenodeoxycholic acid, and corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone)
- **Minor:** acarbose, albiglutide, ascorbic acid

**Other considerations from the literature:** bleeding complications with interacting drugs (for example danazol), a rare risk of warfarin-induced skin necrosis, and the need for INR monitoring.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, heparin cofactor II deficiency, is supported only by case reports (L4), and it largely overlaps with warfarin's existing thrombotic indication. Several lower-ranked predictions (rheumatoid arthritis, benign breast conditions) look like TxGNN model (deep learning) artefacts from co-prescription. Migraine has interesting case reports, but its evidence is anecdotal and the bleeding risk is a major barrier. Thrombophilia (L3) may merit a research question, but it adds little beyond established VTE practice, and DOACs are increasingly used instead.

**To proceed, the following is needed:**
- SAHPRA Professional Information (warnings, contraindications and approved indications), which is currently missing and blocks safety screening
- Mechanism of action data
- For thrombophilia: a systematic review or comparative data on warfarin versus DOACs in inherited thrombophilia
- For migraine: a controlled study with a defined bleeding-risk assessment before any consideration
- Confirmation of EML status and of the approved indication text for Reg. No. 54/8.2/0676

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Warfarin has 1 valid single-ingredient registration in South Africa" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-25 | Registration facts for South Africa (counted over 17 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

