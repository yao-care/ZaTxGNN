---
layout: default
title: Acyclovir
parent: Model Prediction Only (L5)
nav_order: 17
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Acyclovir: predicted new indication Common wart (evidence level L5). Approved use: Herpes simplex, herpes zoster, chickenpox, herpes labialis…"
monitor_inn: "Acyclovir"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "common wart", "post-infectious neuralgia", "hepatitis C induced liver cirrhosis", "eosinophilic pustular folliculitis", "sequela of COVID-19", "vulvovaginal candidiasis", "papular urticaria", "disease of orbital region", "epidemic keratoconjunctivitis"]
---

# Acyclovir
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

## Acyclovir: From Herpes Simplex Infection to Common Wart
{: .text-alpha }

## One-Sentence Summary

Acyclovir is an antiviral medicine originally used to treat herpes simplex, herpes zoster (shingles), chickenpox, herpes labialis, herpes simplex encephalitis and genital herpes.
The TxGNN model's top-ranked prediction is **punctate epithelial keratoconjunctivitis** (score 0.9967), but the available evidence does not support it. The best-supported prediction is **common wart**, with **4 clinical trials** and **about 19 publications**, one of which is a randomised controlled trial. Because the evidence is clearly stronger for common wart, this report evaluates that indication in detail.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Herpes simplex, herpes zoster, chickenpox, herpes labialis, herpes simplex encephalitis, genital herpes (the registration records compiled for this report contain no approved indication text) |
| Predicted New Indication | Common wart (best-supported prediction; TxGNN rank 1 is punctate epithelial keratoconjunctivitis) |
| TxGNN Prediction Score | 0.9946 for common wart (0.9967 for punctate epithelial keratoconjunctivitis) |
| Evidence Level | L5 (common wart) |
| South Africa Market Status | Marketed (valid licences: 14 of 14) |
| Number of SAHPRA Registrations | 14 (valid: 14) |
| Recommended Decision | Proceed with Guardrails (research question only; not for routine clinical use) |

### Other Predicted Indications (Summary)

| Predicted Indication | TxGNN Score | Evidence Level | Assessment |
|------|------|------|------|
| Punctate epithelial keratoconjunctivitis | 0.9967 | L5 | Hold. The literature retrieved concerns microsporidial keratoconjunctivitis and corneal lipidosis, which do not respond to acyclovir. |
| Common wart | 0.9946 | L5 | Research question. Small randomised trials of intralesional use. |
| Post-infectious neuralgia | 0.9925 | L5 | Hold. No trials or literature. |
| Hepatitis C induced liver cirrhosis | 0.9923 | L5 | Hold. HCV is an RNA virus, so there is no plausible mechanism. |
| Eosinophilic pustular folliculitis | 0.9922 | L5 | Hold. No rationale or evidence. |
| Sequela of COVID-19 | 0.9916 | L5 | Hold. Evidence concerns treating herpesvirus reactivation, not COVID-19 sequelae. |
| Vulvovaginal candidiasis | 0.9911 | L5 | Hold. Acyclovir has no antifungal activity. |
| Papular urticaria | 0.9909 | L5 | Hold. No rationale or evidence. |
| Disease of orbital region | 0.9908 | L5 | Research question. Mostly an extension of existing herpetic eye uses. |
| Epidemic keratoconjunctivitis | 0.9907 | L5 | Hold. The usual cause is adenovirus, which acyclovir does not inhibit effectively. |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for acyclovir: "Acyclovir is a synthetic purine nucleoside analogue with in vitro and in vivo inhibitory activity against herpes simplex virus types 1 (HSV-1), 2 (HSV-2), and varicella-zoster virus (VZV). The inhibitory activity of acyclovir is highly selective due to its affinity for the enzyme thymidine kinase (TK) encoded by HSV and VZV." ([DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4), label version 2026-06-26; accessed 2026-11-19.) In general, acyclovir is a nucleoside analogue. Herpesvirus thymidine kinase activates it selectively, and it then inhibits viral DNA polymerase. Its efficacy in herpes simplex and herpes zoster is well established.

Common warts are caused by human papillomavirus (HPV), a DNA virus that has no thymidine kinase of its own. Acyclovir's usual selective activation therefore does not apply, and the pharmacological plausibility is limited. Proposed mechanisms include weak inhibition of HPV DNA replication at the high local concentrations reached with intralesional injection, and an immunomodulatory effect. Several small randomised trials, mostly from Egypt, compare intralesional acyclovir with cryotherapy, vitamin D3, Candida antigen, 5-fluorouracil and HPV vaccine. The findings are described as promising, but they come from small, single-region, often open-label studies with different comparators. No Phase 3 confirmation exists.

For the other predictions, the mechanistic link is weak or absent. These include hepatitis C (an RNA virus), vulvovaginal candidiasis (a fungal infection) and epidemic keratoconjunctivitis (usually adenoviral). The orbital-region prediction is mainly herpetic eye disease, where acyclovir already has an established role.

## Clinical Trial Evidence

### Common Wart

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06261684](https://clinicaltrials.gov/study/NCT06261684) | Phase 2/3 | Unknown | 92 | Intralesional acyclovir versus cryotherapy in plantar warts; randomised trial of safety and efficacy |
| [NCT05429151](https://clinicaltrials.gov/study/NCT05429151) | Phase 4 | Unknown | 40 | Intralesional acyclovir (70 mg/ml, every 2 weeks) versus Candida antigen in plantar warts |
| [NCT07448844](https://clinicaltrials.gov/study/NCT07448844) | Phase 4 | Recruiting | 40 | Intralesional vitamin D3 versus acyclovir in common, plantar, flat and periungual warts; primary outcome is complete clearance at week 8 |
| [NCT05324904](https://clinicaltrials.gov/study/NCT05324904) | Not designated | Unknown | 44 | Intralesional vitamin D3 versus acyclovir in plantar warts |

### Disease of Orbital Region (Herpetic Eye Disease, Mostly an Extension of Existing Uses)

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06757907](https://clinicaltrials.gov/study/NCT06757907) | Not designated | Completed | 20 | Topical ganciclovir versus systemic acyclovir in herpetic keratitis (acyclovir is the comparator) |
| [NCT05313828](https://clinicaltrials.gov/study/NCT05313828) | Not designated | Unknown | 40 | Treatment modalities for dendritic viral ulcer (HSV keratitis) |
| [NCT03389191](https://clinicaltrials.gov/study/NCT03389191) | Not designated | Unknown | 30 | Oral acyclovir in refractory viral uveitis |

Other trials retrieved for this prediction were judged unrelated or of doubtful relevance: a CMV retinitis study, a neonatal HSV suppression study and a geographic atrophy study of a different drug (ASP7317). They are not listed. No clinical trials were found for the other predicted indications. No SANCTR or PACTR identifiers are available.

## Literature Evidence

### Common Wart

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40889709](https://pubmed.ncbi.nlm.nih.gov/40889709/) | 2026 | RCT | J Am Acad Dermatol | Intralesional acyclovir versus cryotherapy in plantar warts |
| [38822848](https://pubmed.ncbi.nlm.nih.gov/38822848/) | 2024 | RCT | Arch Dermatol Res | Intralesional acyclovir versus hepatitis B vaccine in resistant plantar warts (48 patients completed) |
| [40488756](https://pubmed.ncbi.nlm.nih.gov/40488756/) | 2025 | Comparative study | Arch Dermatol Res | Intralesional acyclovir versus 5-fluorouracil in recalcitrant warts |
| [40056255](https://pubmed.ncbi.nlm.nih.gov/40056255/) | 2025 | Comparative study | Arch Dermatol Res | Intralesional acyclovir versus quadrivalent HPV vaccine in recalcitrant cutaneous warts (60 patients) |
| [37303436](https://pubmed.ncbi.nlm.nih.gov/37303436/) | 2023 | Comparative study | Cureus | Intralesional acyclovir versus PPD immunotherapy in viral warts |
| [34412535](https://pubmed.ncbi.nlm.nih.gov/34412535/) | 2022 | Clinical study | J Cutan Med Surg | Intralesional acyclovir proposed as a potential option for cutaneous warts |
| [41686619](https://pubmed.ncbi.nlm.nih.gov/41686619/) | 2026 | Systematic review and network meta-analysis | Medicine | Compares treatments for cutaneous warts; intralesional acyclovir is described as a novel option |
| [38793636](https://pubmed.ncbi.nlm.nih.gov/38793636/) | 2024 | Case series and review | Viruses | Acyclovir or valaciclovir associated with remission in cases of HPV-related disease (penile condyloma) |
| [26885794](https://pubmed.ncbi.nlm.nih.gov/26885794/) | 2016 | Case report | J Drugs Dermatol | Persistent plantar warts resolved after a 10-day course of oral acyclovir given for herpes zoster |
| [6467981](https://pubmed.ncbi.nlm.nih.gov/6467981/) | 1984 | Report | Cutis | Acyclovir ointment in common warts (verrucae vulgares) |

Several of these are small studies from single regions. The abstracts retrieved for this report do not give full efficacy results, so effect sizes cannot be stated here.

For the other predictions, the literature retrieved is limited to general reviews, case reports and hypotheses. For COVID-19, it mainly describes herpesvirus reactivation. For punctate epithelial keratoconjunctivitis, it concerns microsporidial disease and drug-induced corneal lipidosis. None of it supports a benefit of acyclovir for those indications.

<!-- review:begin za-lt-20261225-acyclovir-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Acyclovir is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00194519](https://clinicaltrials.gov/study/NCT00194519) | Herpes Simplex Virus Type 2 (HSV-2) Suppression to Prevent HIV Transmission | Phase 3 | Completed | 3408 | University of Cape Town · Perinatal HIV Research Unit, University of Witswatersrand · Reproductive Health and HIV Research Unit | 2004-11 – 2010-03 |
| [NCT00164424](https://clinicaltrials.gov/study/NCT00164424) | Episodic Acyclovir Therapy for Genital Ulcers | Phase 2/3 | Completed | 613 | Eloff Street Clinic · Green Door, Alexandra Health Centre | 2005-03 – 2011-07 |
| [NCT00808405](https://clinicaltrials.gov/study/NCT00808405) | GUD Clinical and Virologic Response to Acyclovir in HIV Negative African Women | N/A | Completed | 88 | Reproductive Health and HIV Research Unit (RHRU) | 2009-01 – 2010-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-acyclovir-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/20.2.8/0369 | Adco-acyclovir | cream | Valid |
| 28/20.2.8/0552 | Adco-acyclovir | tablet | Valid |
| 31/20.2.8/0298 | Cyclivex | tablet | Valid |
| 31/20.2.8/0430 | Acyclovir Biotech 200 Mg | tablet | Valid |
| 31/20.2.8/0549 | Beta-vira | cream | Valid |

Showing 5 of 14 registrations (valid registrations first).

<!-- licenses:end -->

The data does not state whether acyclovir is on the Essential Medicines List (EML). The intralesional regimens studied for warts used the intravenous vial; an injectable acyclovir solution (Acyclovir 25 mg/ml vials, Accord) is registered in the data compiled for this report. A topical cream and an oral dispersible tablet are available locally.

<!-- review:begin za-lic-20261105-acyclovir-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient products. The data does not state whether acyclovir is on the Essential Medicines List (EML)." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-acyclovir-1 -->

<!-- review:begin za-lic-20261124b-acyclovir-2 -->

> **Review correction (2026-11-24)**: Originally stated: "No injectable formulation is registered in the data compiled for this report. The intralesional regimens studied for warts used the intravenous vial, so this is a practical gap." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-acyclovir-2 -->

<!-- review:begin za-lf-20261225-acyclovir-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Acyclovir the data hold 14 registrations, of which 14 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | tablet | 6 |
| Dosage form | cream | 3 |
| Dosage form | solution | 3 |
| Dosage form | effervescent tablet | 2 |
| Pharmacological classification | 20.2.8 Antiviral agents and | 10 |
| Pharmacological classification | 20.2.8 Antiviral agents | 3 |
| Formulation | Single-ingredient product | 10 |
| Formulation | Combination product | 4 |
| Registration holder | Adcock Ingram Limited | 4 |
| Registration holder | Accord Healthcare (Pty) Ltd | 3 |
| Registration holder | Pharmacare Limited û Woodmead | 2 |
| Registration holder | Cipla Medpro (Pty) Ltd | 2 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 2 |
| Registration holder | Other items: 1 | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 14 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-acyclovir-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these come from model-derived drug-disease links, not from label text, and should be verified against the Professional Information): kidney disease and impaired renal function, hypertension, diabetes mellitus and diabetic ketoacidosis, hyperglycaemia, adrenocortical insufficiency (Addison disease), obesity, stroke and cerebrovascular disease, myocardial infarction, haemolytic-uraemic syndrome, thrombocytopenic purpura, peripheral vascular disease, skin atrophy and telangiectasia. Several of these are atypical for acyclovir and look like links that may belong to other drugs, so interpret them with caution.
- **Drug Interactions**: The interaction screen returned 100 interactions. The ones rated Moderate are:
  - Balsalazide
  - Mesalazine
  - Olsalazine
  - Sulfasalazine
  - Trospium

  Other listed interactions have an unrated (Unknown) severity. Examples are amphotericin B, mannitol, calcitriol, metformin, glimepiride, rosiglitazone, morphine, doxycycline, epinephrine, omeprazole, pantoprazole, lansoprazole, sucralfate, palonosetron and clotrimazole. The remaining interactions were not reviewed here.

Warnings and contraindications from the SAHPRA-approved Professional Information (PI) were not available for this report. Please refer to the PI for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails (common wart, as a research question only). Hold for all other predicted indications.**

**Rationale:**
- Common wart has the strongest support, with one Phase 2/3 randomised trial and several small randomised comparisons (L2). The trials are small, mostly open-label and from one region, the pharmacological rationale is limited, and there is no Phase 3 confirmation. This supports further study, not routine use.
- The top-ranked TxGNN prediction (punctate epithelial keratoconjunctivitis) and the other high-scoring predictions have no supporting clinical data and mostly lack a plausible mechanism, so they should be held. The orbital-region prediction mainly overlaps with existing herpetic eye uses and is not new repurposing.

**To proceed, the following is needed:**
- Full results of the published trials (efficacy, recurrence, adverse events) and independent replication outside Egypt, ideally in a larger blinded Phase 3 trial against standard care.
- The SAHPRA Professional Information (warnings, contraindications, renal precautions) and confirmation of the approved indications for the local registrations.
- Detailed mechanism of action data, and a review of the knowledge-graph contraindication list against the label.
- A decision on the formulation: the trials used intravenous acyclovir vials injected intralesionally, which are not covered by the two local registrations (cream and oral tablet). Any local study would need regulatory and ethics review, including registration on SANCTR or PACTR.
- Review of the moderate-severity interactions (mesalazine-class drugs and trospium) and of renal function monitoring where systemic use is considered.

<!-- review:begin za-lic-20261124b-acyclovir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "confirmation of the approved indications for both local registrations." Corrected: this next-step item stated a fixed number of registrations that does not match the SAHPRA registration data as of 2026-11-23; the number was removed and the suggested step is unchanged. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-acyclovir-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Detailed mechanism of action data is not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4) |
| 2026-11-24 | Corrected: "confirmation of the approved indications for both local registrations." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-24 | Corrected: "No injectable formulation is registered in the data compiled for this report. The intralesional regimens studied for warts used the intravenous vial, so this is a practical gap." | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 14 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

