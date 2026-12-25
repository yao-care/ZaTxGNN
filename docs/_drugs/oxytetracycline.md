---
layout: default
title: Oxytetracycline
parent: Model Prediction Only (L5)
nav_order: 362
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Oxytetracycline"
predicted_indications: ["chronic rhinosinusitis", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "punctate epithelial keratoconjunctivitis", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "otitis externa"]
description: "Oxytetracycline: predicted new indication Chronic rhinosinusitis (evidence level L5). In South Africa: 29 SAHPRA registrations (18 valid)"
---

# Oxytetracycline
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

## Oxytetracycline: Chronic rhinosinusitis
{: .text-alpha }

## One-Sentence Summary

Oxytetracycline is a tetracycline antibiotic, originally used for infections such as urinary tract infection, bronchitis, pneumonia, conjunctivitis and Rocky Mountain spotted fever.
The TxGNN model's top-ranked prediction is **chronic rhinosinusitis**, but there are **0 clinical trials** and **0 publications** supporting it. The only prediction with any published literature is **otitis externa** (rank 10), where **17 publications** were found, mostly older studies of combination ear products.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Chronic rhinosinusitis |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 (model prediction only) |
| South Africa Market Status | Marketed (valid licences: 18 of 29; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 29 (valid: 18, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

**Note on other predictions:** The top 10 predictions all score between 0.9927 and 0.9961. Nine of them have no trials or literature. Otitis externa (rank 10) is the only one with literature and is discussed below as the most evidence-supported candidate.

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of oxytetracycline as: Bacterial 70S ribosome inhibitor ([ChEMBL CHEMBL1517 (oxytetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1517), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, oxytetracycline is a broad-spectrum tetracycline antibiotic. Its efficacy in respiratory, urinary, ocular and other bacterial infections is established. Mechanistically, it may be applicable to chronic sinus inflammation through antibacterial activity and the reported anti-inflammatory and matrix metalloproteinase (MMP)-inhibiting properties of the tetracycline class.

This is a plausible but unsupported link. No trials or publications were compiled for chronic rhinosinusitis, and the closely related prediction, chronic ethmoidal sinusitis, is likely a subtype of the same condition.

Several other top predictions look weak:
- **Paranasal sinus neoplasm:** There is no clear rationale for an antibiotic in a neoplasm. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and this is probably a false-positive signal.
- **Chagas cardiomyopathy:** The causative organism is a protozoan, outside the usual antibacterial spectrum.
- **Infective urethral stricture:** An established stricture is a structural problem that an antibiotic alone would not resolve.
- **Post-bacterial disorder and post-infectious syndrome:** These are broad, non-specific categories.

Among the predictions, **punctate epithelial keratoconjunctivitis** has indirect plausibility, because conjunctivitis is already an original indication. **Otitis externa** has the most direct supporting literature, although that literature concerns combination products.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature was found for chronic rhinosinusitis. The table below covers **otitis externa** (rank 10, TxGNN score 0.9927), the only predicted indication with literature. Study types were inferred from titles and should be verified.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8222746](https://pubmed.ncbi.nlm.nih.gov/8222746/) | 1993 | Randomised parallel-group study (30 patients) | Curr Med Res Opin | Ciprofloxacin ear drops compared with oxytetracycline/polymyxin B/hydrocortisone drops for 7 days |
| [2415098](https://pubmed.ncbi.nlm.nih.gov/2415098/) | 1985 | RCT | Arch Otorhinolaryngol | 55 patients with acute external otitis; 78% cured overall; no significant difference between framycitin/gramicidin and oxytetracycline/hydrocortisone/polymyxin B |
| [2156538](https://pubmed.ncbi.nlm.nih.gov/2156538/) | 1990 | Single-blind randomised study | Eur Arch Otorhinolaryngol | 46 patients; oxytetracycline/hydrocortisone/polymyxin B compared with hydrocortisone butyrate; overall cure rate 80% |
| [15949095](https://pubmed.ncbi.nlm.nih.gov/15949095/) | 2005 | Open randomised study | J Laryngol Otol | 51 patients; steroid-only betamethasone drops compared with hydrocortisone/oxytetracycline/polymyxin B drops |
| [11583468](https://pubmed.ncbi.nlm.nih.gov/11583468/) | 2001 | Animal model | Eur Arch Otorhinolaryngol | In rats, a topical steroid without antibiotic was effective for external otitis, questioning the added value of the antibiotic |
| [12019482](https://pubmed.ncbi.nlm.nih.gov/12019482/) | 2002 | Clinical study | Am J Otolaryngol | Otic powder for acute external otitis; relevance to oxytetracycline unclear |
| [14412537](https://pubmed.ncbi.nlm.nih.gov/14412537/) | 1959 | Clinical report | Monatsschr Ohrenheilkd | Treatment of otitis externa with oxytetracycline and hydrocortisone (no abstract) |
| [13447965](https://pubmed.ncbi.nlm.nih.gov/13447965/) | 1957 | Clinical report | Eye Ear Nose Throat Mon | Terra-cortril suspension for otitis externa (no abstract) |
| [13313924](https://pubmed.ncbi.nlm.nih.gov/13313924/) | 1956 | Clinical report | Am Pract Dig Treat | Terramycin-polymyxin ear drops for infected ears (no abstract) |
| [6412426](https://pubmed.ncbi.nlm.nih.gov/6412426/) | 1983 | In vitro study | Vet Microbiol | EDTA-Tris with antimicrobial combinations against pathogenic bacteria; veterinary context |

**Interpretation:** The studies show that oxytetracycline-containing ear drops (combined with polymyxin B and hydrocortisone) work in acute external otitis, with cure rates of about 78–80%. The oxytetracycline contribution cannot be separated from the co-administered agents. Steroid-only treatment appeared effective in some studies. The evidence is mostly old and of limited quality.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| A/20.1.1/0167 | O-4 Cycline | capsule | Valid (status not confirmed by SAHPRA) |
| A/20.1.1/85 | Adco Roxy | capsule | Valid (status not confirmed by SAHPRA) |
| G/20.1.1/147 | Inoxtet | capsule | Valid |
| X/20.1.1/104 | Be-Oxytet | capsule | Valid |
| X/20.1.1/319 | Dynoxytet | capsule | Valid |

Showing 5 of 29 registrations (valid registrations first).

<!-- licenses:end -->

No ear-drop or nasal formulation is among the registrations compiled for this report. Essential Medicines List (EML) status was not available in the data compiled.

<!-- review:begin za-lic-20261105-oxytetracycline-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All three registrations are valid single-ingredient products. One is oral (capsule) and two are topical (ointments). No ear-drop or nasal formulation is among the registrations compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-oxytetracycline-1 -->

<!-- review:begin za-lf-20261225-oxytetracycline-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Oxytetracycline the data hold 29 registrations, of which 18 are current and 11 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 11 |
| Dosage form | ointment | 2 |
| Dosage form | solution | 2 |
| Dosage form | powder | 1 |
| Pharmacological classification | 20.1.1 Broad and medium spectrum antibiotics | 7 |
| Pharmacological classification | A 200101, BROAD AND MEDIUM SPECTRUM ANTIBIOTICS | 2 |
| Pharmacological classification | A 130401, CORTICOSTEROIDS WITH OR WITHOUT ANTI-INFECTIVE AGENTS | 1 |
| Pharmacological classification | A 200106, TOPICAL ANTIBIOTICS | 1 |
| Pharmacological classification | C 2105, NITROFURANS | 1 |
| Pharmacological classification | Other items: 4 | 4 |
| Formulation | Single-ingredient product | 10 |
| Formulation | Combination product | 8 |
| Registration holder | Pfizer Laboratories (Pty) Ltd | 3 |
| Registration holder | Alliance Pharma (Pty) Ltd | 2 |
| Registration holder | Unimed Healthcare (Pty) Ltd | 1 |
| Registration holder | Arya Pharma (Pty) Ltd | 1 |
| Registration holder | Innovata Pharmaceuticals | 1 |
| Registration holder | Other items: 8 | 8 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 18 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-oxytetracycline-1 -->

## Safety Considerations

**Contraindications (from knowledge-graph drug–disease edges, not label text):** Kidney disease, kidney failure, uraemia, glomerulonephritis, liver disease, gallbladder disease, *Clostridium difficile* colitis, G6PD deficiency, respiratory failure, potassium deficiency, atrial fibrillation, atrioventricular block, Adams-Stokes syndrome, Wolff-Parkinson-White syndrome, perinatal necrotising enterocolitis, pyoureter, glycogen storage disease, cystinuria and galactosaemia. These should be confirmed against the approved Professional Information (PI).

**Drug Interactions:** 100 interactions were identified. The first 20 reviewed include:
- **Major:** Vitamin A.
- **Moderate:** Polyvalent cations (calcium acetate, calcium phosphate, magnesium oxide, magnesium sulfate, magnesium chloride, zinc sulfate, zinc acetate), potassium citrate, amoxicillin, balsalazide, and multiple insulins (aspart, degludec, detemir, glargine, glulisine, human isophane, human regular, inhaled).
- **Minor:** Mannitol.

Practical point: polyvalent cations reduce oral tetracycline absorption, so dosing should be separated.

Please refer to the SAHPRA-approved Professional Information (PI) for warnings and full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, chronic rhinosinusitis, rests only on a model score (L5), with no trials or publications. The only prediction with literature, otitis externa, reaches L3 at best. Its evidence comes from older studies of combination products, and the contribution of oxytetracycline itself is unclear. Because the SAHPRA label safety information is also missing, the safety screen cannot be completed.

**To proceed, the following is needed:**
- SAHPRA Professional Information (warnings, contraindications and approved indications) for all registered products
- Mechanism of action data from DrugBank
- A targeted literature review for chronic rhinosinusitis and chronic sinusitis
- For otitis externa, a review separating oxytetracycline's contribution from polymyxin B and hydrocortisone, and a check of whether a topical ear formulation is registered in South Africa
- Review of South African antimicrobial resistance and current guidelines before any repurposing
- Verification of study types, since they were inferred from titles only

<!-- review:begin za-lic-20261124b-oxytetracycline-1 -->

> **Review correction (2026-11-24)**: Originally stated: "approved indications) for all three registered products" Corrected: this next-step item stated a fixed number of registrations that does not match the SAHPRA registration data as of 2026-11-23; the number was removed and the suggested step is unchanged. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-oxytetracycline-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All three registrations are valid single-ingredient products. One is oral (capsule) and two are topical (ointments)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1517 (oxytetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1517) |
| 2026-11-24 | Corrected: "approved indications) for all three registered products" | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 18 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

