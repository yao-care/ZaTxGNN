---
layout: default
title: Budesonide
parent: Model Prediction Only (L5)
nav_order: 81
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Budesonide: predicted new indication Atopic eczema (evidence level L5). Approved use: Asthma, allergic rhinitis…"
monitor_inn: "BUDESONIDE"
predicted_indications: ["atopic eczema", "bronchitis", "dermatitis, atopic", "polyp of vocal cord", "polyp of middle ear", "epulis", "fibroepithelial polyp", "uterine polyp", "polyp of frontal sinus", "polyp of external auditory canal"]
---

# Budesonide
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

## Budesonide: From Asthma and Crohn Disease to Atopic Eczema
{: .text-alpha }

## One-Sentence Summary

Budesonide is a glucocorticoid originally used for Crohn disease, inflammatory bowel disease, asthma and allergic rhinitis.
The TxGNN model predicts it may be effective for **atopic eczema**, with **0 clinical trials** and **20 publications**, of which only one is directly relevant (a preclinical formulation study).
The high score therefore rests mostly on the known effects of corticosteroids as a class, not on budesonide-specific evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Asthma, allergic rhinitis, Crohn disease and inflammatory bowel disease (SAHPRA registration entries did not include indication text) |
| Predicted New Indication | Atopic eczema |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 (model prediction only; no clinical studies of budesonide in this indication) |
| South Africa Market Status | Marketed (valid licences: 46 of 62; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 62 (valid: 46, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for budesonide: "Budesonide is an anti-inflammatory corticosteroid that exhibits potent glucocorticoid activity and weak mineralocorticoid activity. In standard in vitro and animal models, budesonide has approximately a 200-fold higher affinity for the glucocorticoid receptor and a 1000-fold higher topical anti-inflammatory potency than cortisol (rat croton oil ear edema assay)." ([DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da), label version 2026-06-10; accessed 2026-11-19.) Based on known information, budesonide is a glucocorticoid with broad anti-inflammatory and immunosuppressive activity. Its efficacy in asthma, allergic rhinitis and inflammatory bowel disease is established.

Atopic eczema is driven by Th2-type inflammation and eosinophil involvement. Glucocorticoids suppress Th2 cytokines and eosinophil recruitment, so the mechanism is biologically plausible. Topical corticosteroids are already a standard treatment class for atopic eczema.

The high prediction score is probably driven by this class effect, not by budesonide-specific data. The retrieved literature is largely tangential. It covers eosinophilic oesophagitis, contact allergy to corticosteroids and adrenal suppression. Only one preclinical paper (budesonide nanoparticle hydrogels for atopic dermatitis) is directly relevant.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Priority is given to the most relevant items. No randomised controlled trial in humans was found.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38275852](https://pubmed.ncbi.nlm.nih.gov/38275852/) | 2024 | Preclinical formulation study | Gels | Budesonide-loaded pH-sensitive nanoparticles in hydrogels for local therapy of paediatric atopic dermatitis. Aims to improve delivery and reduce adverse effects. |
| [21062310](https://pubmed.ncbi.nlm.nih.gov/21062310/) | 2010 | Randomised, placebo-controlled crossover trial (dogs) | J Vet Pharmacol Ther | A 0.025% budesonide leave-on conditioner in 29 dogs with atopic dermatitis. Veterinary evidence only. |
| [9496795](https://pubmed.ncbi.nlm.nih.gov/9496795/) | 1998 | Open longitudinal study | Pediatr Dermatol | Knemometry in 14 children aged 5 to 12 with atopic dermatitis, testing whether topical budesonide affects short-term growth (safety focus). |
| [8864369](https://pubmed.ncbi.nlm.nih.gov/8864369/) | 1996 | Clinical study | Dermatology | Growth and bone/collagen turnover in children with atopic dermatitis on topical glucocorticosteroids (safety focus). |
| [16428071](https://pubmed.ncbi.nlm.nih.gov/16428071/) | 2006 | In vitro study | Int Immunopharmacol | Budesonide, but not tacrolimus, affected immune functions (cytokine and TLR responses) of normal human keratinocytes. |
| [35056927](https://pubmed.ncbi.nlm.nih.gov/35056927/) | 2021 | Ex vivo formulation study | Pharmaceutics | Cyclodextrin complexation with poloxamer hydrogels to improve budesonide skin retention. |
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Review | Neuroimmunomodulation | Intranasal corticosteroids and adrenal suppression in allergic disease. Indirect, safety-related. |
| [14616123](https://pubmed.ncbi.nlm.nih.gov/14616123/) | 2003 | Review | Allergy | Delayed and immediate corticosteroid allergy in patients with asthma. Safety-related. |
| [33931866](https://pubmed.ncbi.nlm.nih.gov/33931866/) | 2021 | Patch-test series | Contact Dermatitis | Budesonide is the marker for corticosteroid hypersensitivity. Allergy rates have declined over two decades. |
| [37927648](https://pubmed.ncbi.nlm.nih.gov/37927648/) | 2023 | Case report | Cureus | Type I hypersensitivity (angioedema and urticaria) to a corticosteroid in a patient with atopic dermatitis. |

---

<!-- review:begin za-lt-20261225-budesonide-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Budesonide is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT01444430](https://clinicaltrials.gov/study/NCT01444430) | A 6 Month Safety Study Comparing Symbicort With Inhaled Corticosteroid Only in Asthmatic Adults and Adolescents | Phase 3 | Completed | 12460 | Research Site | 2011-12 – 2015-10 |
| [NCT02224157](https://clinicaltrials.gov/study/NCT02224157) | A Clinical Study to Evaluate Symbicort Turbuhaler Used 'as Needed' in Adults and Adolescents With Asthma | Phase 3 | Completed | 4215 | Research Site | 2014-11-28 – 2017-08-16 |
| [NCT02149199](https://clinicaltrials.gov/study/NCT02149199) | A Clinical Study to Evaluate Symbicort Turbuhaler Used 'as Needed' in Adults and Adolescents With Asthma. | Phase 3 | Completed | 3850 | Research Site | 2014-07-07 – 2017-08-02 |
| [NCT03769090](https://clinicaltrials.gov/study/NCT03769090) | A Study to Assess the Efficacy and Safety of Budesonide/Albuterol Metered-dose Inhaler (BDA MDI/PT027) in Adults and Children 4 Years of Age or Older… | Phase 3 | Completed | 3132 | Research Site | 2018-12-13 – 2022-02-07 |
| [NCT00242775](https://clinicaltrials.gov/study/NCT00242775) | Comparison of the Efficacy/Safety of Symbicort® Turbuhaler®,Seretide™ Diskus™ 50/500 µg & Terbutaline Turbuhaler® 0.4 mg | Phase 3 | Completed | 2100 | Research Site | 2005-05 – 2006-05 |
| [NCT00206154](https://clinicaltrials.gov/study/NCT00206154) | A Comparison of Symbicort® pMDI 2 x 160/4.5 μg Bid and Symbicort® pMDI 2 x 80/4.5 μg Bid With Formoterol Turbuhaler®, Budesonide pMDI, the Combination… | Phase 3 | Completed | 1500 | Research Site | 2005-04 – 2006-12 |
| [NCT00419744](https://clinicaltrials.gov/study/NCT00419744) | A Comparison of SYMBICORT® pMDI With Formoterol Turbuhaler® in Subjects With COPD | Phase 3 | Completed | 1200 | Research Site | 2007-01 – 2009-08 |
| [NCT06429475](https://clinicaltrials.gov/study/NCT06429475) | Anti-Inflammatory Reliever South Africa | Phase 3 | Recruiting | 1038 | Africa Research Health Institute Clinical Trial Unit | 2024-06-06 – 2028-12-31 |
| [NCT05562466](https://clinicaltrials.gov/study/NCT05562466) | A Study to Evaluate the Efficacy and Safety of QMF149 (Indacaterol Acetate/Mometasone Furoate) Versus Budesonide in Children From 6 to Less Than 12 Ye… | Phase 3 | Recruiting | 200 | Novartis Investigative Site | 2023-05-11 – 2028-05-30 |
| [NCT06676319](https://clinicaltrials.gov/study/NCT06676319) | Study of Lunsekimig (SAR443765) Compared With Placebo in Adults With High-risk Asthma | Phase 2 | Active Not Recruiting | 556 | Investigational Site Number : 7100004 · Investigational Site Number : 7100005 · Investigational Site Number : 7100002 and 3 more | 2024-11-07 – 2027-07-19 |
| [NCT01136382](https://clinicaltrials.gov/study/NCT01136382) | A 6-week Study in Asthmatic Children Aged 6 to <12 Yrs Comparing Budesonide pMDI 160ug Twice Daily With Placebo | Phase 2 | Completed | 304 | Research Site | 2010-07 – 2013-04 |
| [NCT01136655](https://clinicaltrials.gov/study/NCT01136655) | A Study in Asthmatic Children (6 to <12 Yrs) Comparing Single Doses of Formoterol and Foradil® Evaluating Efficacy | Phase 2 | Completed | 54 | Research Site | 2010-09 – 2011-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-budesonide-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 29/11.8/0638 | Entocord | Ene | Valid |
| 31/21.5.1/0215 | Entocord | capsule | Valid |
| 32/21.5.1/0115 | Budeflam 300Dose Hfa | inhaler | Valid |
| 32/21.5.1/0532 | Inflanaze 50 | Aqs | Valid |
| 32/21.5.1/0608 | Rhinocort aqua 10ml 120dose | Aqs | Valid (status not confirmed by SAHPRA) |

Showing 5 of 62 registrations (valid registrations first).

<!-- licenses:end -->

The drug is marketed in this country. No Essential Medicines List (EML) status was available in the data compiled. Symbicort and Vannair are named as budesonide/formoterol products. None of the registered forms is a dermal preparation, so a new formulation would be needed for atopic eczema.

<!-- review:begin za-lic-20261105-budesonide-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The drug is marketed in this country, with 5 of 5 licences valid. No Essential Medicines List (EML) status was available in the data compiled." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-budesonide-1 -->

<!-- review:begin za-lic-20261105-budesonide-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Symbicort and Vannair are named as budesonide/formoterol products, although they are recorded as single-ingredient registrations. None of the registered forms is a dermal preparation, so a new formulation would be needed for atopic eczema." Removed: it described the products as single-ingredient or combination products in a way that did not match the SAHPRA registration data as of 2026-11-05. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-budesonide-2 -->

---

<!-- review:begin za-lf-20261225-budesonide-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Budesonide the data hold 62 registrations, of which 46 are current and 16 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | suspension | 10 |
| Dosage form | inhaler | 6 |
| Dosage form | vial | 6 |
| Dosage form | Aqs | 5 |
| Dosage form | dose | 5 |
| Dosage form | delivered dose | 4 |
| Dosage form | single actuation | 4 |
| Dosage form | Tbh | 3 |
| Dosage form | Other items: 2 | 3 |
| Pharmacological classification | 21.5.1 Corticosteroids and analogues | 21 |
| Pharmacological classification | 11.8 Suppositories and anal ointments | 1 |
| Formulation | Combination product | 29 |
| Formulation | Single-ingredient product | 17 |
| Registration holder | Cipla Medpro (Pty) Ltd | 13 |
| Registration holder | AstraZeneca Pharmaceuticals (Pty) Ltd | 12 |
| Registration holder | Teva Pharmaceuticals (Pty) Ltd | 4 |
| Registration holder | Innovata Pharmaceuticals | 3 |
| Registration holder | Equity Pharmaceutical (Pty) Ltd | 2 |
| Registration holder | Other items: 6 | 10 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 46 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-budesonide-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph** (not label text): hypertension, epilepsy, liver disease, gallbladder disease, hyperglycaemia, congestive heart failure, herpes simplex keratitis, measles, and pituitary and growth hormone deficiency disorders (including hypopituitarism and Sheehan syndrome).
- **Drug interactions:** The interaction screen returned 100 entries, and only the first 20 were available for review. Notable examples:
  - **Major:** adalimumab, fosamprenavir.
  - **Moderate:** zidovudine, isotretinoin, acebutolol, ketorolac, nifedipine, ibuprofen, ethinylestradiol, aldesleukin, alemtuzumab, fluvoxamine.
  - **Minor:** formoterol, salbutamol.
- **Safety signals from the literature relevant to eczema:**
  - Contact allergy to corticosteroids is well documented, and budesonide is used as its marker allergen.
  - Systemic absorption of topical corticosteroids can suppress growth in children and the HPA axis.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and contraindications. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is computational only (L5). There are no clinical trials for atopic eczema, and the only directly relevant paper is a preclinical formulation study. Established topical corticosteroids and other eczema therapies already exist, and no dermal budesonide product is registered in South Africa.

**To proceed, the following is needed:**
- The SAHPRA Professional Information, to confirm warnings, contraindications and approved indications.
- Detailed mechanism of action data.
- Controlled clinical evidence of budesonide in atopic eczema, since none currently exists.
- A suitable dermal formulation and an assessment of its systemic absorption, particularly in children (growth and HPA axis).
- A hypersensitivity risk assessment, given the documented contact allergy to budesonide.

**Note on other predictions:** The second-ranked prediction, **bronchitis** (score 0.9981), has stronger support. It has Phase 2 trials of inhaled budesonide/formoterol in bronchiolitis obliterans (NCT00624754 and NCT01560689, each n=32) and supportive publications, giving an evidence level of L2. It is better suited to a focused follow-up review, since the registered inhaled products already match its route of administration.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 5 of 5 licences valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "although they are recorded as single-ingredient registrations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-12-25 | Registration facts for South Africa (counted over 46 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

