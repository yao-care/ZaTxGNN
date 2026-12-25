---
layout: default
title: Travoprost
parent: Model Prediction Only (L5)
nav_order: 456
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Travoprost: predicted new indication Visceral calciphylaxis (evidence level L5). Approved use: Open-angle glaucoma"
monitor_inn: "Travoprost"
predicted_indications: ["visceral calciphylaxis", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "vascular disease", "angiodysplasia of stomach", "blue toe syndrome", "idiopathic spontaneous coronary artery dissection", "lymphangiectasis", "hemangioendothelioma"]
---

# Travoprost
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

## Travoprost: From Open-Angle Glaucoma to Visceral Calciphylaxis
{: .text-alpha }

## One-Sentence Summary

Travoprost is a prostaglandin (FP-receptor) analogue eye drop, originally used to lower eye pressure in open-angle glaucoma and ocular hypertension.
The TxGNN model predicts it may be effective for **visceral calciphylaxis**, but **no clinical trials and no publications** support this prediction. It is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Open-angle glaucoma; ocular hypertension |
| Predicted New Indication | Visceral calciphylaxis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 11 of 11) |
| Number of SAHPRA Registrations | 11 (valid: 11) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for travoprost: "Travoprost free acid, a prostaglandin analog is a selective FP prostanoid receptor agonist, which is believed to reduce IOP by increasing uveoscleral outflow. The exact mechanism of action is unknown at this time." ([DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5), label version 2026-09-28; accessed 2026-11-19.) Based on known information, travoprost is a topical prostaglandin FP-receptor agonist. Its efficacy in lowering intraocular pressure is established, and it has vasodilatory properties.

No plausible link to calcific uremic arteriolopathy (calciphylaxis) is documented. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The original indication (an eye pressure disorder) and the predicted indication (a calcifying small-vessel disease, usually in kidney failure) share no known pathway.

Other top-ranked predictions are also computational only, with no trials or literature: venous, arterial and neurogenic thoracic outlet syndrome, angiodysplasia of stomach, blue toe syndrome, spontaneous coronary artery dissection and lymphangiectasis. The broader "vascular disease" prediction (score 1.0000) and hemangioendothelioma are discussed below as the only ones with any retrieved material, and neither shows a therapeutic benefit.

## Clinical Trial Evidence

No trials were found for visceral calciphylaxis. Currently no related clinical trials registered.

For context, the broader "vascular disease" prediction retrieved ten travoprost trials. These concern glaucoma, not vascular disease treatment, and are not evidence for the predicted indication:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00308945](https://clinicaltrials.gov/study/NCT00308945) | Phase 4 | Completed | 20 | Travoprost vs latanoprost effect on retinal vessel diameter and choroidal blood flow in glaucoma; physiological readout only |
| [NCT02136589](https://clinicaltrials.gov/study/NCT02136589) | Phase 4 | Completed | 40 | NSAID pretreatment and travoprost-induced conjunctival hyperaemia |
| [NCT00293800](https://clinicaltrials.gov/study/NCT00293800) | Phase 3 | Completed | 173 | Glaucoma therapy in open-angle glaucoma/ocular hypertension (original indication) |
| [NCT00293761](https://clinicaltrials.gov/study/NCT00293761) | Phase 3 | Completed | 109 | Glaucoma therapy in open-angle glaucoma/ocular hypertension (original indication) |
| [NCT00293787](https://clinicaltrials.gov/study/NCT00293787) | Phase 3 | Completed | 156 | Glaucoma therapy in open-angle glaucoma/ocular hypertension (original indication) |
| [NCT00672997](https://clinicaltrials.gov/study/NCT00672997) | Phase 3 | Completed | 301 | Travoprost/timolol BAK-free vs BAK-preserved combination |
| [NCT00760539](https://clinicaltrials.gov/study/NCT00760539) | Phase 3 | Completed | 87 | Travoprost/timolol BAK-free vs BAK-preserved combination (Japan) |
| [NCT01510145](https://clinicaltrials.gov/study/NCT01510145) | Phase 4 | Completed | 191 | BAK-free travoprost after latanoprost monotherapy |
| [NCT02140060](https://clinicaltrials.gov/study/NCT02140060) | Phase 2 | Completed | 327 | Travoprost/brinzolamide fixed combination for IOP lowering |
| [NCT00047554](https://clinicaltrials.gov/study/NCT00047554) | N/A | Terminated | 336 | Five-year safety study of iris pigmentation changes |

## Literature Evidence

No publications were found for visceral calciphylaxis. Currently no related literature available.

Selected publications retrieved under the broader "vascular disease" and hemangioendothelioma predictions (none shows therapeutic benefit):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31335731](https://pubmed.ncbi.nlm.nih.gov/31335731/) | 2019 | Review | Medicine | Efficacy of travoprost in glaucoma |
| [22167538](https://pubmed.ncbi.nlm.nih.gov/22167538/) | 2012 | Meta-analysis | Eur J Ophthalmol | IOP lowering and tolerability of prostaglandin-timolol fixed combinations |
| [23231442](https://pubmed.ncbi.nlm.nih.gov/23231442/) | 2013 | Meta-analysis | J Ocul Pharmacol Ther | Prostaglandin analogues with timolol, fixed vs unfixed |
| [25867658](https://pubmed.ncbi.nlm.nih.gov/25867658/) | 2015 | Systematic review | Curr Med Res Opin | Updated review of prostaglandin-timolol fixed combinations |
| [19019922](https://pubmed.ncbi.nlm.nih.gov/19019922/) | 2009 | Meta-analysis | Br J Ophthalmol | Conjunctival hyperaemia with latanoprost vs travoprost and bimatoprost |
| [12664369](https://pubmed.ncbi.nlm.nih.gov/12664369/) | 2003 | Preclinical | Klin Monbl Augenheilkd | No vasoactive effect of travoprost in isolated porcine ciliary arteries |
| [19107053](https://pubmed.ncbi.nlm.nih.gov/19107053/) | 2008 | Case report | J Fr Ophtalmol | Uveal effusion with retinal detachment induced by topical travoprost in Sturge-Weber syndrome |

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 36/15.4/0333 | Travatan 2.5ml | drops | Valid |
| 51/15.4/0099 | Ocutra Co | drops | Valid |
| 56/15.4/0727 | Ravtagon Forte | drops | Valid |
| 56/15.4/0782 | Opturan | drops | Valid |
| A40/15.4/0511 | Duotrav 2.5ml | drops | Valid |

Showing 5 of 11 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List status could not be confirmed from the data compiled for this report.

<!-- review:begin za-lic-20261105-travoprost-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are currently valid. Essential Medicines List status could not be confirmed from the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-travoprost-1 -->

<!-- review:begin za-lf-20261225-travoprost-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Travoprost the data hold 11 registrations, of which 11 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | drops | 5 |
| Dosage form | solution | 3 |
| Dosage form | sterile solution | 1 |
| Pharmacological classification | 15.4 Others | 4 |
| Pharmacological classification | Not Indicated | 3 |
| Formulation | Combination product | 8 |
| Formulation | Single-ingredient product | 3 |
| Registration holder | Novartis South Africa (Pty) Ltd | 2 |
| Registration holder | Pharma Dynamics (Pty) Ltd | 2 |
| Registration holder | Austell Pharmaceuticals (Pty) Ltd | 2 |
| Registration holder | Cipla Medpro (Pty) Ltd | 2 |
| Registration holder | Trinity Pharma (Pty) Ltd | 1 |
| Registration holder | Other items: 2 | 2 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 11 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-travoprost-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease links, not label text): uveitis, iris disease, ciliary body disease, panuveitis, iritis, cystoid macular oedema and macular retinal oedema.
- **Case report signal:** uveal effusion with exudative retinal detachment after topical travoprost in a patient with Sturge-Weber syndrome (a vascular malformation disorder). This argues for caution in patients with vascular malformations.
- **Common ocular effect:** conjunctival hyperaemia (reported in up to about 50% of patients in one review) and iris pigmentation changes.
- **Drug interactions:** 49 interactions were recorded, all with an "Unknown" severity level, for example calcitriol, pantoprazole, morphine, metformin, prednisone and aspirin. Their clinical significance is not established.

Please also refer to the SAHPRA-approved Professional Information (PI) for full warnings and contraindications. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for visceral calciphylaxis rests on a model score alone, with no trials, no literature and no plausible mechanism. Retrieved studies concern glaucoma, and the one vascular-malformation report describes harm rather than benefit.

**To proceed, the following is needed:**
- A mechanistic rationale linking FP-receptor agonism to calciphylaxis pathology (vascular calcification, thrombosis)
- Preclinical or case-level evidence of benefit
- Mechanism of action data, which is currently missing
- SAHPRA Professional Information warnings and contraindications (not yet reviewed)
- A route and formulation assessment, since the only registered forms are eye drops with negligible systemic exposure

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5) |
| 2026-12-25 | Registration facts for South Africa (counted over 11 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

