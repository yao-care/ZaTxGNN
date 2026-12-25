---
layout: default
title: Clavulanic Acid
parent: Model Prediction Only (L5)
nav_order: 130
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Clavulanic Acid: predicted new indication Ureaplasma urethritis (evidence level L5). Approved use: Urinary tract infection, bacterial pneumonia…"
monitor_inn: "Clavulanic acid"
predicted_indications: ["Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "urogenital tuberculosis", "celiac trunk compression syndrome", "abdominal cystic lymphangioma", "abdominal ectopic pregnancy", "lymph node palisaded myofibroblastoma", "disease of uterine broad ligament"]
---

# Clavulanic Acid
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

## Clavulanic Acid: From Bacterial Infections to Ureaplasma urethritis
{: .text-alpha }

## One-Sentence Summary

Clavulanic acid is a beta-lactamase inhibitor, used with amoxicillin to treat bacterial infections such as urinary tract infection, pneumonia, and staphylococcal and *Escherichia coli* infections.
The TxGNN model's top-ranked prediction is **Ureaplasma urethritis**, but this prediction is not biologically credible. The best-supported direction is **gonococcal urethritis**, which has **9 publications** (mostly 1980s clinical studies) and **no registered clinical trials**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Urinary tract infection, bacterial pneumonia, staphylococcal infection, *E. coli* infection, Klebsiella pneumonia (no approved indication text is available from the SAHPRA records) |
| Predicted New Indication | Ureaplasma urethritis (rank 1, model score only); gonococcal urethritis (rank 2) is the best-supported alternative |
| TxGNN Prediction Score | 0.9993 (Ureaplasma urethritis); 0.9993 (gonococcal urethritis) |
| Evidence Level | L5 or L4 for Ureaplasma urethritis (no direct evidence); L3 for gonococcal urethritis |
| South Africa Market Status | Marketed (valid licences: 115 of 140; 5 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 140 (valid: 115, of which 5 not confirmed by SAHPRA) |
| Recommended Decision | Hold (Ureaplasma urethritis); gonococcal urethritis is a research question only |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of clavulanic acid as: Bacterial beta-lactamase TEM inhibitor ([ChEMBL CHEMBL1003 (clavulanate potassium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1003), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, clavulanic acid is a beta-lactamase inhibitor given in combination with amoxicillin. Its efficacy against beta-lactamase-producing bacteria is established, and mechanistically it may be applicable to some urogenital infections.

**Ureaplasma urethritis (top prediction):** The prediction is unlikely to hold. *Ureaplasma* has no cell wall, so it is intrinsically resistant to beta-lactams, and clavulanic acid has no activity against it. The high score probably reflects the model's network proximity to other urethritis indications rather than a real mechanistic link. The retrieved literature covers general urethritis diagnosis and empirical treatment and contains no direct evidence for amoxicillin-clavulanate against *Ureaplasma*.

**Gonococcal urethritis (best-supported alternative):** Here the rationale is sound. Clavulanate inhibits the penicillinase of *Neisseria gonorrhoeae*, restoring amoxicillin activity. Several 1980s studies report good cure rates. However, these studies are old, small, and mostly non-randomized, and they predate current resistance patterns. Current guidelines favour ceftriaxone-based regimens, so the practical value is limited to historical or resistance-specific contexts.

The remaining predictions (ranks 3 to 10) are weak. Uterine inflammatory disease has only indirect evidence. Urogenital tuberculosis has a loose in vitro rationale (clavulanate inhibits the mycobacterial beta-lactamase BlaC) but no supporting clinical evidence. The others (for example, celiac trunk compression syndrome, abdominal ectopic pregnancy, and abdominal cystic lymphangioma) appear to be network artifacts with no plausible mechanism.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Gonococcal urethritis (rank 2), the best-supported indication:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [6365235](https://pubmed.ncbi.nlm.nih.gov/6365235/) | 1984 | Comparative clinical study | Br J Vener Dis | 121 men: single-dose amoxicillin 3 g + clavulanate 250 mg vs IM procaine penicillin; 9.4% still culture-positive at 7 days vs 26.3% |
| [6428699](https://pubmed.ncbi.nlm.nih.gov/6428699/) | 1984 | Clinical study (two-dose) | Br J Vener Dis | 192 men: Augmentin two-dose cure rate 95.9% vs 87.4% for kanamycin; also effective against PPNG |
| [3533755](https://pubmed.ncbi.nlm.nih.gov/3533755/) | 1986 | Randomised comparative study | Genitourin Med | 500 patients: amoxicillin-clavulanate vs cefuroxime axetil, both with probenecid, for uncomplicated gonorrhoea |
| [4007860](https://pubmed.ncbi.nlm.nih.gov/4007860/) | 1985 | Clinical study (dose comparison) | Genitourin Med | Amoxicillin 3 g + clavulanate 125 mg + probenecid cured 97 of 100 patients; 11 of 13 PPNG infections cured |
| [3004176](https://pubmed.ncbi.nlm.nih.gov/3004176/) | 1985 | Clinical study | Afr J Med Med Sci | Single-dose Augmentin in Ibadan, Nigeria, where about 80% of strains are PPNG |
| [6757686](https://pubmed.ncbi.nlm.nih.gov/6757686/) | 1982 | Clinical study | Med J Malaysia | Single-dose oral amoxicillin-clavulanate in males with gonococcal urethritis |
| [3147528](https://pubmed.ncbi.nlm.nih.gov/3147528/) | 1988 | Clinical study / Review | Sex Transm Dis | Therapy options for antibiotic-resistant gonorrhoea, including clavulanate-potentiated penicillin or amoxicillin |

Ureaplasma urethritis (rank 1): the literature is general and indirect.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21947096](https://pubmed.ncbi.nlm.nih.gov/21947096/) | 2011 | Review | Rev Esp Quimioter | Best empirical treatment of urethritis in Madrid |
| [19544099](https://pubmed.ncbi.nlm.nih.gov/19544099/) | 2009 | Review | Rev Esp Quimioter | Prevalence of microorganisms causing urethritis in men |
| [34366085](https://pubmed.ncbi.nlm.nih.gov/34366085/) | 2021 | Case report | Infect Dis Now | *Pasteurella bettyae* urethritis and balanitis |

---

<!-- review:begin za-lt-20261225-clavulanic_acid-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Clavulanic Acid is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00656747](https://clinicaltrials.gov/study/NCT00656747) | Moxifloxacin Versus Amoxicillin Clavulanic Acid in Treatment of Acute Exacerbation of Chronic Bronchitis | Phase 4 | Completed | 1372 | Port Elizabeth · Bloemfontein · Benoni and 9 more | 2008-03 – 2010-12 |
| [NCT00402727](https://clinicaltrials.gov/study/NCT00402727) | Comparison of Sequential IV/PO Moxifloxacin With IV Piperacillin/Tazobactam Followed by PO Amoxicillin/Clavulanic Acid in Patients With a Complicated… | Phase 3 | Completed | 813 | Johannesburg · Pretoria · Cape Town and 1 more | 2006-09 – 2008-06 |
| [NCT02349841](https://clinicaltrials.gov/study/NCT02349841) | Phase 2 Trial to Evaluate the Early Bactericidal Activity, Safety and Tolerability of Meropenem Plus Amoxycillin/CA and Faropenem Plus Amoxycillin/CA… | Phase 2 | Completed | 46 | TASK Foundation NPC | 2014-09 – 2014-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-clavulanic_acid-1 -->

## South Africa Market Information

Clavulanic acid is registered in South Africa. No approved indication text and no Essential Medicines List (EML) status are available in the data compiled for this report. The five main registrations are:

<!-- review:begin za-lic-20261105-clavulanic_acid-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Clavulanic acid is registered in South Africa in 14 valid single-ingredient licences. No approved indication text and no Essential Medicines List (EML) status are available in the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-clavulanic_acid-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 35/20.1.2/0232 | Amoclan | tablet | Valid |
| 29/20.1.2/0540 | Clamentin s | suspension | Valid |
| 29/20.1.2/0541 | Clamentin sf | suspension | Valid |
| 29/20.1.2/0542 | Clamentin 375 | tablet | Valid |
| 30/20.1.2/0317 | Clavumox S | suspension | Valid (status not confirmed by SAHPRA) |

Showing 5 of 140 registrations (valid registrations first).

<!-- licenses:end -->

Available dosage forms include suspension, injection and tablet.

<!-- review:begin za-lic-20261105-clavulanic_acid-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Note: several other licences in the source records (for example Ventolin inhaler, Trandate, Kivexa, Trizivar, Stiemycin lotion, and Simayla Lisinopril) do not appear to be amoxicillin-clavulanate products. These entries should be verified against SAHPRA records." Removed: it conflicted with the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-clavulanic_acid-2 -->

---

<!-- review:begin za-lf-20261225-clavulanic_acid-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Clavulanic Acid the data hold 140 registrations, of which 115 are current and 25 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 47 |
| Dosage form | suspension | 43 |
| Dosage form | Fct | 9 |
| Dosage form | injection | 9 |
| Dosage form | vial | 4 |
| Dosage form | effervescent tablet | 2 |
| Pharmacological classification | 20.1.2 Penicillins | 79 |
| Pharmacological classification | 21.1 Insulin preparations | 2 |
| Pharmacological classification | 17.1 Peripherally acting muscle relaxants | 2 |
| Pharmacological classification | 16.1 Nasal decongestants | 1 |
| Formulation | Combination product | 111 |
| Formulation | Single-ingredient product | 4 |
| Registration holder | Sandoz South Africa (Pty) Ltd | 20 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 15 |
| Registration holder | Gulf Drug Company (Pty) Ltd | 9 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 7 |
| Registration holder | Aurogen South Africa (Pty) Ltd | 7 |
| Registration holder | Other items: 19 | 52 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 115 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-clavulanic_acid-1 -->

## Safety Considerations

**Contraindications from the knowledge graph (not label text):** The knowledge graph links clavulanic acid to the following conditions: kidney disease, pyoureter, liver disease, gallbladder disease, cholestasis (including benign recurrent and familial intrahepatic cholestasis), *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, infectious mononucleosis, and chronic Epstein-Barr virus infection syndrome.

**Drug interactions:** 16 interactions were found.
- **Major:** leflunomide and teriflunomide.
- **Moderate:** methotrexate, naltrexone, balsalazide, asparaginase *E. coli*, pegaspargase, brentuximab vedotin, clofarabine, epirubicin, idelalisib, interferon beta-1a, interferon beta-1b, peginterferon beta-1a, tioguanine, and trabectedin.

Label-based warnings and contraindications could not be retrieved. Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The top prediction, Ureaplasma urethritis, is mechanistically implausible because *Ureaplasma* lacks a cell wall and is intrinsically beta-lactam resistant. The remaining predictions have no clinical evidence or only indirect evidence.
- Gonococcal urethritis has plausible and directly clinical, but old, evidence. Current guidelines favour ceftriaxone-based regimens, so it is best treated as a research question (for example, resistance-specific contexts) rather than a repurposing candidate.

**To proceed, the following is needed:**
- The SAHPRA package insert warnings and contraindications (a blocking data gap for safety screening).
- Mechanism of action data from DrugBank.
- Current local gonococcal susceptibility data for South Africa, to determine whether amoxicillin-clavulanate has any role.
- Verification of the SAHPRA licence list.
- For any further pursuit, a critical appraisal of the 1980s gonococcal studies against current resistance patterns.

<!-- review:begin za-lic-20261124b-clavulanic_acid-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Verification of the SAHPRA licence list, since several entries appear to be unrelated products." Corrected: the product named here is no longer among the registrations matched to this medicine in the SAHPRA registration data as of 2026-11-23, so that reason was removed; the suggested step is unchanged. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-clavulanic_acid-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "in 14 valid single-ingredient licences" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-05 | Removed: "Note: several other licences in the source records (for example Ventolin inhaler, Trandate, Kivexa, Trizivar, Stiemycin lotion, and Simayla " | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "Verification of the SAHPRA licence list, since several entries appear to be unrelated products." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1003 (clavulanate potassium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1003) |
| 2026-12-25 | Registration facts for South Africa (counted over 115 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

