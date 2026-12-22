---
layout: default
title: Econazole Nitrate
parent: Model Prediction Only (L5)
nav_order: 210
evidence_level: L5
indication_count: 2
drugbank_id: DB01127
monitor_inn: "Econazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-12-23
description: "Econazole Nitrate: predicted new indication Ectothrix infectious disease (evidence level L5). In South Africa: 8 SAHPRA registrations (4 valid)"
---

# Econazole Nitrate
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

## Econazole Nitrate: Ectothrix infectious disease
{: .text-alpha }

## One-Sentence Summary

Econazole nitrate is an imidazole antifungal that is currently marketed in South Africa in topical and vaginal forms. The TxGNN model predicts it may be useful for **ectothrix infectious disease** (a fungal infection in which spores form on the outside of the hair shaft), with a prediction score of **0.9997**. No clinical trials or publications were found for this prediction, so it rests on model output and general pharmacology alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ectothrix infectious disease |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 4 of 8) |
| Number of SAHPRA Registrations | 8 (valid: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for econazole nitrate: "Ecoza topical foam is an azole antifungal. […] Econazole nitrate, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. The accumulation of 14 alpha-methyl sterols correlates with the subsequent loss of ergosterol in the fungal cell wall and may be responsible for the fungistatic activity of econazole." ([DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577), label version 2023-12-04; accessed 2026-12-22.) The following is based on general pharmacological knowledge.

Econazole is an imidazole antifungal. It inhibits lanosterol 14-alpha-demethylase, which lowers ergosterol production and disrupts the fungal cell membrane. It is active against dermatophytes such as *Microsporum* and *Trichophyton*, the fungi that cause ectothrix hair infection. The antifungal link is therefore biologically plausible.

The main limitation is delivery. Topical econazole is unlikely to reach adequate concentrations inside the hair shaft and follicle, where these infections sit. Infections of the scalp and hair generally need systemic antifungal therapy, such as griseofulvin or terbinafine. Topical agents are used only as adjuncts. The locally registered forms are topical and vaginal, and no systemic route is available, so any use here would be limited to supportive topical care.

The model also lists **endothrix infectious disease** as a second prediction (score 0.9997). The same delivery limitation applies to it, and it has no supporting studies either.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| J/18.6/176 | Gyno pevaryl | vaginal cream | Valid |
| 36/18.6/0130 | Vari-econazole nitrate mm vc | Vcr | Valid |
| H/13.9.2/165 | Pevaryl spr sln 30g | Spr | Valid |
| Q/13.4.1/0220 | Pevisone | cream | Valid |
| R/18.6/179 | Gyno pevaryl depot | vaginal cream | Cancelled |

Showing 5 of 8 registrations (valid registrations first).

<!-- licenses:end -->

Econazole nitrate is **marketed** in South Africa. Four SAHPRA licences are currently valid: one single-ingredient product (a vaginal cream) and three combination products. The other four licences are cancelled. The registered dosage forms are creams, a spray, a powder and vaginal creams. The detailed licence listing is provided separately by the site.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but the evidence level is L5: there are no clinical trials or publications for this disease, and the mechanism data is incomplete. Topical econazole is also unlikely to penetrate the hair shaft, and systemic therapy is the standard of care for these infections.

**To proceed, the following is needed:**
- Mechanism of action data from a curated source such as DrugBank
- The SAHPRA Professional Information (PI) warnings and contraindications
- Evidence of hair and follicle penetration for topical econazole, or a rationale for use only as an adjunct to systemic therapy
- Published or registered studies of econazole in ectothrix hair infection
- Review of the available routes of administration against the route needed for this indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

