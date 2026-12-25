---
layout: default
title: Tacrolimus
parent: High Evidence (L1-L2)
nav_order: 432
drugbank_id: DB00864
evidence_level: L1
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "TACROLIMUS"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
description: "Tacrolimus: predicted new indication Seborrheic dermatitis (evidence level L1). In South Africa: 53 SAHPRA registrations (50 valid)"
---

# Tacrolimus
{: .fs-9 }

Evidence Level: **L1** | Predicted Indications: **2** 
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

## Tacrolimus: Seborrheic dermatitis
{: .text-alpha }

## One-Sentence Summary

Tacrolimus is a calcineurin inhibitor, originally used for atopic eczema (atopic dermatitis).
The TxGNN model predicts it may be effective for **Seborrheic Dermatitis**,
with **2 directly relevant clinical trials** (both completed) and **several publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Seborrheic dermatitis |
| TxGNN Prediction Score | 0.9926 |
| Evidence Level | L1 (see note below) |
| South Africa Market Status | Marketed (valid licences: 50 of 53; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 53 (valid: 50, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Proceed with Guardrails |

*Note on evidence level:* The strict rule (at least two completed Phase 3 RCTs) is not fully met for seborrheic dermatitis, where there is one completed Phase 3 trial and one completed Phase 4 trial. The L1 grade follows the compiled assessment; a conservative reading would be L2.

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tacrolimus: "Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited." ([DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7), label version 2025-02-26; accessed 2026-11-19.) Based on the literature, tacrolimus is a calcineurin inhibitor. It blocks T-cell activation and the release of inflammatory cytokines (such as IL-2, IL-4 and interferon-gamma). Its efficacy in atopic dermatitis is well established.

Seborrheic dermatitis is a chronic, relapsing inflammatory skin disease affecting mainly the face and scalp. It involves an inflammatory response to *Malassezia* yeast and a disrupted skin barrier. The same anti-inflammatory pathway that works in atopic dermatitis is therefore plausible here. Topical tacrolimus also avoids the skin thinning (atrophy) associated with repeated topical corticosteroid use on the face, which makes it attractive for maintenance therapy.

The published literature supports facial use and maintenance therapy (for example PMID 26512166, 19213227 and 27804089).

**Other predictions (brief):**
- **Parapsoriasis** (score 0.9924): Evidence is limited to two case reports of topical tacrolimus in pityriasis lichenoides, with no registered trials (evidence level L4, research question only). Large plaque parapsoriasis carries a lymphoma-progression risk, which these reports do not address.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | Completed | 120 | Protopic (tacrolimus) ointment as maintenance treatment of severe seborrheic dermatitis on the adult face, aiming to reduce relapses and steroid use |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | Completed | 104 | Proactive once- or twice-weekly 0.1% tacrolimus ointment to keep adult facial seborrheic dermatitis in remission and reduce flares |

Results of these trials are not described in the data compiled for this report. No SANCTR or PACTR identifiers were found.

For reference, the broader dermatitis category includes many completed Phase 3/4 atopic dermatitis trials, for example [NCT00560378](https://clinicaltrials.gov/study/NCT00560378) (n=789, long-term safety of 0.1% ointment) and [NCT02601703](https://clinicaltrials.gov/study/NCT02601703) (n=1110, generic vs Protopic equivalence).

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | Clinical study | Annals of Dermatology | Maintenance therapy of facial seborrheic dermatitis with 0.1% tacrolimus ointment, adapting the low-dose intermittent regimen used in atopic dermatitis |
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Systematic review | Am J Clin Dermatol | Topical treatment of facial seborrheic dermatitis; reviews antifungals, keratolytics and corticosteroids |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Review | Am J Clin Dermatol | Topical calcineurin inhibitors as a safe alternative to corticosteroids in seborrheic dermatitis |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Review | J Drugs Dermatol | Current status and therapeutic horizons of facial seborrheic dermatitis |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | Clinical trial | Annals of Parasitology | Sertaconazole 2% cream vs tacrolimus 0.03% cream in 60 patients with seborrheic dermatitis |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Review | J Cutan Med Surg | Evidence for off-label use of topical calcineurin inhibitors in dermatologic disorders |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Review | Expert Opin Pharmacother | Tacrolimus ointment in atopic dermatitis and other inflammatory skin disease |
| [36370744](https://pubmed.ncbi.nlm.nih.gov/36370744/) | 2023 | Systematic review / meta-analysis | Lancet Child Adolesc Health | Cancer risk with topical calcineurin inhibitors in atopic dermatitis (safety) |

<!-- review:begin za-lt-20261225-tacrolimus-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tacrolimus is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00717470](https://clinicaltrials.gov/study/NCT00717470) | A Study in Kidney Transplant Subjects to Investigate the Optimal Suppression of Immunity to Help Prevent Kidney Rejection | Phase 4 | Completed | 1252 | Cape Town · Johannesburg | 2008-05-14 – 2010-03-02 |
| [NCT00189839](https://clinicaltrials.gov/study/NCT00189839) | A Study to Evaluate the Safety and Efficacy of FK506E (MR4) in Patients Undergoing Primary Kidney Transplantation | Phase 3 | Completed | 699 | Cape Town · Durban · Pretoria | 2004-08 – 2006-12 |
| [NCT00296348](https://clinicaltrials.gov/study/NCT00296348) | Comparing Efficacy and Safety of Steroid Withdrawal With Tacrolimus and MMF With Induction in Children After Kidney Transplantation | Phase 3 | Completed | 198 | Cape Town · Johannesburg | 2005-11 – 2008-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-tacrolimus-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 32/34/0559 | Prograf prc04ksa | capsule | Valid |
| 32/34/0560 | Prograf prc07ksa | capsule | Valid |
| 42/34/0786 | Advagraf | Src | Valid |
| 42/34/0787 | Advagraf | Src | Valid |
| 42/34/0788 | Advagraf | Src | Valid |

Showing 5 of 53 registrations (valid registrations first).

<!-- licenses:end -->

Only the ointment (Protopic) is relevant to a topical dermatological use; the capsule and infusion products are systemic formulations. Essential Medicines List status could not be confirmed from the compiled data.

<!-- review:begin za-lic-20261105-tacrolimus-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All five registrations are valid single-ingredient products. Only the ointment (Protopic) is relevant to a topical dermatological use; the capsule and infusion products are systemic formulations." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-tacrolimus-1 -->

<!-- review:begin za-lf-20261225-tacrolimus-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Tacrolimus the data hold 53 registrations, of which 50 are current and 3 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 42 |
| Dosage form | ointment | 4 |
| Dosage form | Src | 3 |
| Dosage form | infusion | 1 |
| Pharmacological classification | 34 Other | 10 |
| Pharmacological classification | 32.2 Other | 6 |
| Pharmacological classification | 32.16 Others | 3 |
| Pharmacological classification | 13.12 Others | 2 |
| Formulation | Single-ingredient product | 47 |
| Formulation | Combination product | 3 |
| Registration holder | Astellas Pharma (Pty) Ltd | 7 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 6 |
| Registration holder | Teva Pharmaceuticals (Pty) Ltd | 6 |
| Registration holder | Adcock Ingram Critical Care (Pty) Ltd | 6 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 6 |
| Registration holder | Other items: 6 | 16 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 50 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-tacrolimus-1 -->

## Safety Considerations

SAHPRA package insert warnings and contraindications were not available in the compiled data. Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

Additional information that was compiled:

- **Knowledge-graph contraindication signals** (not label text): the knowledge graph links tacrolimus with conditions including hypertension, long QT syndrome/torsades de pointes, liver failure, kidney disease, epilepsy, hyperglycaemia/diabetes, active or chronic infections (including herpes simplex, herpes zoster and Epstein-Barr virus), cancer and lymphoma, progressive multifocal leukoencephalopathy and posterior leukoencephalopathy syndrome. Many of these relate mainly to systemic use and should be checked against the PI for the topical product.
- **Drug interactions** (100 recorded in total; examples): *Major* interactions include amphotericin B, loperamide, mesalazine, omeprazole and balsalazide. *Moderate* interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), metformin, pioglitazone, famotidine, rabeprazole and metronidazole. These are most relevant to systemic tacrolimus; systemic absorption from topical use is minimal.
- **Malignancy concern**: a 2023 systematic review (PMID 36370744) examined cancer risk with topical calcineurin inhibitors, and the topic remains part of the long-term safety discussion for tacrolimus ointment.
- Topical corticosteroid or calcineurin inhibitor use can mask or alter fungal skin infections such as tinea incognito (PMID 20347654, 38892976), so diagnosis should be confirmed before treatment.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Tacrolimus ointment is already registered in South Africa (Protopic) and has a plausible anti-inflammatory mechanism in seborrheic dermatitis. One completed Phase 3 trial, one completed Phase 4 trial and supportive clinical literature point in the same direction. Published efficacy results are not yet summarised here, and the safety label data are missing, so use should remain controlled.

**To proceed, the following is needed:**
- Retrieve the SAHPRA Professional Information for Protopic (indications, warnings, contraindications, malignancy statements)
- Review the published results of NCT02004860 and NCT01591070 to confirm efficacy and relapse-prevention outcomes
- Detailed mechanism of action data (for example from DrugBank)
- Confirm whether the existing SAHPRA indication covers seborrheic dermatitis, since this would be off-label use
- A long-term safety monitoring plan, including skin infection and malignancy surveillance, for facial maintenance use
- Check local availability and Essential Medicines List status of the ointment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All five registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-12-25 | Registration facts for South Africa (counted over 50 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

