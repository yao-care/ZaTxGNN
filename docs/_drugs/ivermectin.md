---
layout: default
title: Ivermectin
parent: Model Prediction Only (L5)
nav_order: 281
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Ivermectin"
predicted_indications: ["vulvovaginal candidiasis", "esophageal candidiasis", "anogenital human papillomavirus infection", "vulvovaginitis", "congenital candidiasis", "neonatal candidiasis", "candida glabrata", "postmenopausal atrophic vaginitis", "candidiasis, invasive"]
description: "Ivermectin: predicted new indication Vulvovaginal candidiasis (evidence level L5). In South Africa: 2 SAHPRA registrations (2 valid)"
---

# Ivermectin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Ivermectin: Vulvovaginal candidiasis
{: .text-alpha }

## One-Sentence Summary

Ivermectin is an antiparasitic drug, originally used to treat **strongyloidiasis** and **onchocerciasis**.
The TxGNN model predicts it may be effective for **vulvovaginal candidiasis**, but this is a model prediction only: **no clinical trials** and **no relevant publications** support this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Vulvovaginal candidiasis |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 2 of 2) |
| Number of SAHPRA Registrations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for ivermectin: "In vitro studies using human liver microsomes and recombinant CYP450 enzymes have shown that ivermectin is primarily metabolized by CYP3A4." ([DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd), label version 2024-09-20; accessed 2026-11-19.) Ivermectin is generally understood to act on glutamate-gated chloride channels in invertebrates, which is why it works against parasites such as *Strongyloides* and *Onchocerca*.

Fungi such as *Candida* lack these targets, so a plausible antifungal mechanism is **not established**. The high score (0.9995) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The prediction should be treated as a hypothesis only.

Other top-ranked predictions show the same pattern. Most are candidiasis-related conditions or vulvovaginal conditions (for example esophageal, congenital, neonatal and invasive candidiasis, vulvovaginitis and vulvitis). All are L5, with no supporting trials. Two are especially doubtful:
- **Postmenopausal atrophic vaginitis** is driven by oestrogen deficiency, not infection.
- **Candida glabrata** is a pathogen name, not a clinical indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No publications directly support ivermectin for vulvovaginal candidiasis. The only papers linked to the broader candidiasis predictions concern ivermectin's existing antiparasitic uses and give no antifungal evidence:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35835488](https://pubmed.ncbi.nlm.nih.gov/35835488/) | 2022 | Case report | BMJ Case Reports | Disseminated strongyloidiasis after prolonged corticosteroid treatment. This is the approved indication, not candidiasis (linked to the esophageal candidiasis prediction). |
| [10098288](https://pubmed.ncbi.nlm.nih.gov/10098288/) | 1999 | Case report | Australas J Dermatol | Oral ivermectin cleared crusted scabies in two immunocompromised children, one with chronic mucocutaneous candidiasis. Scabies, not candidiasis, was treated. At most this is an indirect safety observation (linked to the congenital candidiasis prediction). |

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 49/13.12/0906 | Soolantra | Crm | Valid |
| 56/12/0418 | Iladek 3 | tablet | Valid |

<!-- licenses:end -->

Soolantra is a topical cream registered as a single-ingredient product. An oral ivermectin tablet (Iladek 3) is also registered in the data compiled for this report; oral ivermectin is the conventional treatment for the original indications (strongyloidiasis, onchocerciasis). Essential Medicines List status was not available in the data.

<!-- review:begin za-lic-20261124b-ivermectin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "No oral ivermectin registration appears in the data compiled for this report. This matters because the original indications (strongyloidiasis, onchocerciasis) are conventionally treated with oral ivermectin." Corrected: the dosage forms or product types described here did not match the SAHPRA registration data as of 2026-11-23 (checked against the product name, dosage form and ingredient fields of every registration compiled for this report). The table under South Africa Market Information lists the registrations. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261124b-ivermectin-1 -->

<!-- review:begin za-lf-20261225-ivermectin-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Ivermectin the data hold 2 registrations, of which 2 are current and 0 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | Crm | 1 |
| Dosage form | tablet | 1 |
| Pharmacological classification | 12. Anthelmintics, bilharzia medicines, filaricides, etc. | 1 |
| Formulation | Single-ingredient product | 2 |
| Registration holder | Galderma Laboratories S.A. (Pty) Ltd | 1 |
| Registration holder | Trinity Pharma (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 2 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-ivermectin-1 -->

## Safety Considerations

- **Knowledge-graph contraindication associations**: loiasis and filariasis. These come from the TxGNN knowledge graph, not from SAHPRA label text.
- **Drug Interactions**: The interaction query returned 100 interacting drugs. Examples flagged as **Moderate** include:
  - Warfarin and dicoumarol (anticoagulants)
  - Clarithromycin
  - Aprepitant
  - Cobicistat
  - Deferasirox
  - Fostamatinib
  - Ethanol
  - Radioactive iodide (I-123, I-131)
  - Topical abametapir

  Several others (for example omeprazole, lansoprazole, prednisone, prednisolone, dexamethasone, ranitidine, famotidine, heparin and ursodeoxycholic acid) have an unclassified severity level.
- **Special populations**: Neonatal and young-infant use is not established for ivermectin, which is relevant to the neonatal and congenital candidiasis predictions.

For full warnings and contraindications, please refer to the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (Evidence Level L5). There are no clinical trials or relevant publications, and no plausible antifungal mechanism, since fungi lack ivermectin's known invertebrate targets. Established antifungal therapies already exist for candidiasis.

**To proceed, the following is needed:**
- In vitro data showing ivermectin activity against *Candida* species
- Detailed mechanism of action data, and a mechanistic rationale for antifungal or other vulvovaginal effects
- Confirmation of the SAHPRA PI warnings and contraindications for Soolantra
- An assessment of whether topical ivermectin can reach the intended site of infection (route compatibility has not yet been evaluated)
- Preclinical and early-phase clinical evidence before any further evaluation
- Drug-interaction review, especially for patients on anticoagulants

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd) |
| 2026-11-24 | Corrected: "No oral ivermectin registration appears in the data compiled for this report. This matters because the original indications (strongyloidiasis, onchocerciasis) are conventionally treated wi | Corrected | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-12-25 | Registration facts for South Africa (counted over 2 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

