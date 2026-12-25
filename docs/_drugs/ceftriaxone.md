---
layout: default
title: Ceftriaxone
parent: Model Prediction Only (L5)
nav_order: 106
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Ceftriaxone"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
description: "Ceftriaxone: predicted new indication Hyperamylasemia (evidence level L5). In South Africa: 98 SAHPRA registrations (67 valid)"
---

# Ceftriaxone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ceftriaxone: Hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Ceftriaxone is a injectable cephalosporin-type (beta-lactam) antibacterial that is currently marketed in South Africa.
The TxGNN model predicts it may be relevant to **hyperamylasemia** (score 0.9939), but **no clinical trials** and no publications that test ceftriaxone for this condition were found.
Because of this, the prediction is not supported by biological rationale, and the recommendation is **Hold**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hyperamylasemia |
| TxGNN Prediction Score | 0.9939 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 67 of 98) |
| Number of SAHPRA Registrations | 98 (valid: 67) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for ceftriaxone: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), label version 2022-01-13; accessed 2026-11-19.) Ceftriaxone is an antibacterial beta-lactam, and it is not known to lower serum amylase.

The direction of association appears more likely to be an adverse effect than a therapeutic benefit. Ceftriaxone is known to cause biliary sludge and pseudolithiasis, which can occasionally be associated with pancreatitis and raised amylase. A high model score alone is therefore not backed by a plausible biological explanation, and the prediction should be treated as a model signal rather than a treatment hypothesis.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of the retrieved publications tests ceftriaxone as a treatment for hyperamylasemia. They are indirect at best.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10458061](https://pubmed.ncbi.nlm.nih.gov/10458061/) | 1999 | Clinical study | Bratisl Lek Listy | Ceftriaxone 1 g given as prophylaxis to 30 patients after endoscopic papillosphincterotomy, compared with 30 untreated patients. The focus was prevention of post-procedural infection, not treatment of raised amylase. |
| [7522351](https://pubmed.ncbi.nlm.nih.gov/7522351/) | 1994 | Cohort | South Med J | In 38 patients with intracranial bleeding, elevated pancreatic enzymes (lipase, amylase) occurred without pancreatitis. Describes the condition only; ceftriaxone was not studied. |
| [36263834](https://pubmed.ncbi.nlm.nih.gov/36263834/) | 2023 | Case report | Rev Esp Enferm Dig | Case of Weil syndrome with upper gastrointestinal bleeding. No evidence of a therapeutic effect on hyperamylasemia. |

---

<!-- review:begin za-lt-20261225-ceftriaxone-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ceftriaxone is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00230971](https://clinicaltrials.gov/study/NCT00230971) | Study Comparing Tigecycline Versus Ceftriaxone Sodium Plus Metronidazole in Complicated Intra-abdominal Infection (cIAI) | Phase 4 | Completed | 473 | Bellville · Kuilsriver · Parow and 2 more | 2005-10 – 2008-09 |
| [NCT03959527](https://clinicaltrials.gov/study/NCT03959527) | Zoliflodacin in Uncomplicated Gonorrhoea | Phase 3 | Completed | 1011 | SAMRC Botha's Hill Clinical Research Site · Masiphumelele Research Site · Ndlovu Research Centre and 3 more | 2019-11-06 – 2023-09-18 |
| [NCT00431678](https://clinicaltrials.gov/study/NCT00431678) | Efficacy and Safety of Sequential IV/PO Moxifloxacin in Comparison to IV Levofloxacin Plus IV Ceftriaxone Followed by PO Levofloxacin, in the Treatmen… | Phase 3 | Completed | 738 | Bloemfontein · Brits · Johannesburg and 3 more | 2004-01 – 2005-07 |
| [NCT00621504](https://clinicaltrials.gov/study/NCT00621504) | Comparative Study of Ceftaroline vs. Ceftriaxone in Adult Subjects With Community-Acquired Pneumonia | Phase 3 | Completed | 606 | Investigational Site | 2008-01 – 2009-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-ceftriaxone-1 -->

## South Africa Market Information

Ceftriaxone is marketed in South Africa as single-ingredient injectable products. The approved indication text is not recorded in the local data. Essential Medicines List status is not available from the data compiled for this report.

<!-- review:begin za-lic-20261105-ceftriaxone-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Five registrations are currently valid and one is cancelled. The approved indication text is not recorded in the local data." Removed: it said the registrations were cancelled, not registered, or not valid, which did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-ceftriaxone-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 34/20.1.1/0318 | Oframax  250 | injection | Valid |
| 34/20.1.1/0319 | Ceftriaxone 1 G Unimed | Inj | Valid |
| 34/20.1.1/0321 | Fraxone 1G | injection | Valid |
| 34/20.1.1/0322 | Triaphin vial 5ml | injection | Valid |
| 34/20.1.1/0323 | Triaphin vial 15ml | injection | Valid |

Showing 5 of 98 registrations (valid registrations first).

<!-- licenses:end -->

---

<!-- review:begin za-lf-20261225-ceftriaxone-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Ceftriaxone the data hold 98 registrations, of which 67 are current and 31 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | injection | 33 |
| Dosage form | vial | 32 |
| Dosage form | Inj | 1 |
| Dosage form | infusion | 1 |
| Pharmacological classification | 20.1.1 Broad and medium spectrum antibiotics | 57 |
| Formulation | Single-ingredient product | 61 |
| Formulation | Combination product | 6 |
| Registration holder | Adcock Ingram Critical Care (Pty) Ltd | 11 |
| Registration holder | Dezzo Trading 392 (Pty) Ltd | 5 |
| Registration holder | Resmed Healthcare | 5 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 4 |
| Registration holder | Oethmaan Biosims (Pty) Ltd | 4 |
| Registration holder | Other items: 15 | 38 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 67 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-ceftriaxone-1 -->

## Safety Considerations

- **Drug Interactions** (a total of 100 interactions were recorded; the main ones are listed here):
  - **Major:** calcium chloride, calcium glucoheptonate, calcium gluconate (calcium-containing products)
  - **Moderate:** kanamycin, neomycin, streptomycin, picosulfuric acid
- **Biliary and pancreatic effects:** Ceftriaxone is associated with biliary pseudolithiasis and sludge, which may occasionally be linked to pancreatitis and raised amylase. This is relevant because the predicted condition may represent an adverse-effect signal.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction has no supporting clinical trials and no publications testing ceftriaxone for hyperamylasemia (Evidence Level L5). There is also no plausible mechanism, and the known biliary effects suggest the association may reflect an adverse effect rather than a benefit.

**To proceed, the following is needed:**
- Mechanism of action data for ceftriaxone and a pharmacological rationale for any effect on amylase.
- Review of the SAHPRA Professional Information for warnings and contraindications.
- Evidence from studies that directly examine ceftriaxone in hyperamylasemia, including whether the signal reflects drug-induced biliary or pancreatic effects.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Five registrations are currently valid and one is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-25 | Registration facts for South Africa (counted over 67 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

