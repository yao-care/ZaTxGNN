---
layout: default
title: Mupirocin
parent: Model Prediction Only (L5)
nav_order: 334
drugbank_id: DB00410
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-21
monitor_inn: "Mupirocin"
predicted_indications: ["pleural empyema (disease)", "punctate epithelial keratoconjunctivitis"]
description: "Mupirocin: predicted new indication Pleural empyema (disease) (evidence level L5). In South Africa: 15 SAHPRA registrations (14 valid)"
---

# Mupirocin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Mupirocin: Pleural empyema (disease)
{: .text-alpha }

## One-Sentence Summary

Mupirocin is a topical antibiotic originally used to treat impetigo and bullous impetigo.
The TxGNN model's top-ranked prediction is **pleural empyema**, but **no clinical trials and no publications** support it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pleural empyema (disease) |
| TxGNN Prediction Score | 0.9949 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 14 of 15) |
| Number of SAHPRA Registrations | 15 (valid: 14) |
| Recommended Decision | Hold |

**Other predictions in the data compiled for this report:**

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|---|---|---|---|---|
| 2 | Punctate epithelial keratoconjunctivitis | 0.9910 | L5 | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for mupirocin: "Mupirocin is an RNA synthetase inhibitor antibacterial. […] Mupirocin inhibits bacterial protein synthesis by reversibly and specifically binding to bacterial isoleucyl-transfer RNA (tRNA) synthetase. Mupirocin is bactericidal at concentrations achieved by topical administration." ([DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870), label version 2020-03-20; accessed 2026-11-19.) Mupirocin is a topical antibacterial that is generally known to inhibit bacterial isoleucyl-tRNA synthetase, with activity against Gram-positive organisms such as *Staphylococcus aureus*. Its efficacy in impetigo is established.

**Pleural empyema (rank 1):** *S. aureus* is a common cause of empyema, so an antibacterial link exists on paper. However, mupirocin is a topical agent with no meaningful systemic or pleural exposure. The link is therefore only a model prediction, and no trials or literature support it.

This is the same pathogenic mechanism as bullous impetigo, which is already an original indication of mupirocin. The data show mupirocin used as adjunctive topical care alongside systemic antibiotics, not as standalone therapy.

**Other predictions:** Most have weak or no plausible mechanistic links. Punctate epithelial keratoconjunctivitis is often viral or inflammatory.

## Clinical Trial Evidence

Currently no related clinical trials registered for pleural empyema. No clinical trials were found for any of the other nine predicted indications either.

## Literature Evidence

No literature is available for pleural empyema (rank 1). Publications exist for several lower-ranked predictions; the most relevant are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15482208](https://pubmed.ncbi.nlm.nih.gov/15482208/) | 2004 | Review | Expert Rev Anti Infect Ther | Treatment of bullous impetigo and SSSS in infants; both arise from staphylococcal exfoliative toxin |
| [35901469](https://pubmed.ncbi.nlm.nih.gov/35901469/) | 2022 | Case series | Adv Neonatal Care | SSSS identification and wound care in neonates with MSSA infection |
| [27047925](https://pubmed.ncbi.nlm.nih.gov/27047925/) | 2014 | Case report | Dermatopathology (Basel) | SSSS in an adult receiving chemotherapy for leukaemia |
| [30418106](https://pubmed.ncbi.nlm.nih.gov/30418106/) | 2019 | Epidemiological study | J Med Microbiol | Emergence of SSSS from a methicillin-susceptible *S. aureus* clone that is **mupirocin- and fusidic acid-resistant** |
| [28592549](https://pubmed.ncbi.nlm.nih.gov/28592549/) | 2017 | Microbiology study | J Clin Microbiol | *S. aureus* clone resistant to mupirocin and fusidic acid causing mainly skin infections |
| [31725120](https://pubmed.ncbi.nlm.nih.gov/31725120/) | 2020 | Epidemiological study | Pediatr Infect Dis J | Rising SSSS cases caused by ST121 in Houston, Texas |

**Other predictions**

| PMID | Year | Type | Journal | Indication | Key Findings |
|------|-----|------|------|------|---------|
| [1678836](https://pubmed.ncbi.nlm.nih.gov/1678836/) | 1991 | Clinical study (design unclear) | Lancet | Cutaneous candidiasis | Reports efficacy of mupirocin; no abstract available |
| [24021363](https://pubmed.ncbi.nlm.nih.gov/24021363/) | 2013 | Case report | Dermatol Online J | Cutaneous candidiasis | Perianal and periumbilical dermatitis from group G streptococcus in one patient |
| [8222720](https://pubmed.ncbi.nlm.nih.gov/8222720/) | 1993 | In vitro study | Curr Eye Res | Exposure keratitis | Antimicrobial activity of mupirocin and other agents against Gram-positive corneal pathogens, with corneal epithelial toxicity flagged |
| [1815427](https://pubmed.ncbi.nlm.nih.gov/1815427/) | 1991 | Case report | DICP | Bacterial vaginosis | Intravaginal mupirocin eradicated MRSA vaginitis in one patient (a different condition from bacterial vaginosis) |

<!-- review:begin za-lt-20261225-mupirocin-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Mupirocin is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00626795](https://clinicaltrials.gov/study/NCT00626795) | Efficacy, Safety, and Tolerability of TD1414 2% Cream in Impetigo and Secondarily Infected Traumatic Lesions (SITL) | Phase 2 | Completed | 773 | Division of Dermatology, Groote Schuur Hospital, G23 | 2008-02 – 2009-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-mupirocin-1 -->

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 49/20.1.6/0587 | Supiroban Cream | cream | Valid |
| 52/20.1.6/0255.254 | Piban | ointment | Valid |
| 34/20.1.6/0274 | Bactroban | cream | Valid |
| 43/20.1.6/0680 | Supiroban | ointment | Valid |
| 43/20.1.6/1139 | Banogon | ointment | Valid |

Showing 5 of 15 registrations (valid registrations first).

<!-- licenses:end -->

Mupirocin is registered as a single-ingredient topical product only. No oral, injectable, intrapleural or ophthalmic formulations are registered, so the route does not match pleural empyema or the ocular predictions. The data compiled for this report do not state Essential Medicines List (EML) status.

<!-- review:begin za-lf-20261225-mupirocin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Mupirocin the data hold 15 registrations, of which 14 are current and 1 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | ointment | 5 |
| Dosage form | cream | 2 |
| Dosage form | Nag | 1 |
| Dosage form | gram of cream | 1 |
| Dosage form | of ointment | 1 |
| Pharmacological classification | 20.1.6 Topical antibiotics | 8 |
| Pharmacological classification | Not Indicated | 5 |
| Formulation | Combination product | 11 |
| Formulation | Single-ingredient product | 3 |
| Registration holder | Glenmark Pharmaceuticals South Africa (Pty) Ltd | 4 |
| Registration holder | GlaxoSmithKline South Africa (Pty) Limited | 3 |
| Registration holder | Viatris South Africa (Pty) Ltd | 2 |
| Registration holder | Macleods Pharmaceuticals SA (Pty) Ltd | 1 |
| Registration holder | Pharmacare Limited û Woodmead | 1 |
| Registration holder | Other items: 3 | 3 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 14 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-mupirocin-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text):** dermatitis is listed as a contraindicated disease.
- **Resistance:** several publications above (PMIDs 30418106 and 28592549) describe mupirocin-resistant *S. aureus* clones, which is relevant to any expanded use.
- **Ocular use:** an in vitro study (PMID 8222720) flagged possible corneal epithelial toxicity, which is a concern for the eye-related predictions.
- **Drug interactions:** the interaction screen returned 100 entries; the 20 shown, such as calcitriol, clotrimazole, vancomycin and triamcinolone, have no severity level assigned, so their clinical significance is unknown.

Please refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications, which were not available for this report. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold** (for the top-ranked prediction, pleural empyema)

**Rationale:**
- Pleural empyema has no clinical trials or literature, and a topical agent is unlikely to reach the pleural space, so the prediction rests on the model score alone (L5).
- That support is observational, and mupirocin acts only as an adjunct to systemic antibiotics.

**To proceed, the following is needed:**
- The SAHPRA package insert, to confirm approved indications, warnings and contraindications (a blocking data gap).
- Detailed mechanism of action data from DrugBank.
- For SSSS: controlled comparative data on adjunctive topical mupirocin, and local mupirocin resistance surveillance in South Africa.
- For pleural empyema: evidence of a feasible route of delivery, or a decision to drop this prediction.
- Clinical review of whether the ocular and vaginal predictions merit any further work, given the safety signal and lack of mechanistic fit.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870) |
| 2026-12-25 | Registration facts for South Africa (counted over 14 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

