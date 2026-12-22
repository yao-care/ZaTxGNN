---
layout: default
title: Pravastatin Sodium
parent: Model Prediction Only (L5)
nav_order: 435
evidence_level: L5
indication_count: 6
drugbank_id: DB00175
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-22
description: "Pravastatin Sodium: predicted new indication HIV infectious disease (evidence level L5). In South Africa: 32 SAHPRA registrations (17 valid)"
---

# Pravastatin Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Pravastatin Sodium: HIV infectious disease
{: .text-alpha }

## One-Sentence Summary

Pravastatin sodium is a statin, a drug that inhibits the HMG-CoA reductase enzyme. The TxGNN model predicts it may be relevant to **HIV infectious disease**, with **13 clinical trials** and **20 publications** in the compiled data. These studies mostly look at lipid and cardiovascular problems in people living with HIV. None tests whether pravastatin treats HIV infection itself, so the evidence is weaker than the volume suggests.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9974 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 17 of 32; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 32 (valid: 17, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pravastatin sodium: "Pravastatin is a reversible inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4), label version 2026-12-03; accessed 2026-12-21.) Pravastatin belongs to the statin class, which blocks cholesterol synthesis in the liver. The compiled data contain no study showing that it acts directly on HIV or on viral replication.

The link between pravastatin and HIV in the data is indirect. People with HIV, especially those on protease inhibitor-based antiretroviral therapy, commonly develop abnormal blood lipids and have a higher cardiovascular risk. Pravastatin does not depend mainly on cytochrome P450 enzymes for its metabolism. For this reason, several trials in the data tested it in HIV-positive patients on antiretrovirals.

The model's score therefore reflects a strong association between pravastatin and HIV-related clinical settings. It does not show that pravastatin treats the infection. Any use would be as supportive care for HIV-associated metabolic and cardiovascular complications, not as an antiviral.

---

## Clinical Trial Evidence

All trials below enrolled people with HIV, but they studied lipid control, cardiovascular risk or drug interactions. None used HIV infection itself as the treatment target. The table shows 10 of the 13 trials in the data. No SANCTR or PACTR identifiers were found in the compiled data.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Phase 3 | Completed | 630 | Fenofibrate vs pravastatin for safety and effectiveness in HIV-positive patients with abnormal blood lipids |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Phase 4 | Completed | 40 | Randomised, double-blind, placebo-controlled study of pravastatin for hyperlipidaemia in HIV patients on protease inhibitors |
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Phase 2 | Completed | 21 | Randomised double-blind study of pravastatin in hypercholesterolaemic HIV patients on protease inhibitors |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Phase 4 | Unknown | 60 | Ezetimibe plus fenofibrate vs pravastatin 40 mg alone in HIV patients on protease inhibitors |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | Completed | 86 | Rosuvastatin vs pravastatin efficacy and safety in dyslipidaemic patients on antiretrovirals (ANRS 126) |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | Completed | 10 | Pravastatin 40 mg vs high-dose rosuvastatin in HIV patients with coronary heart disease on antiretroviral therapy (HILLCLIMBER) |
| [NCT00982189](https://clinicaltrials.gov/study/NCT00982189) | Not applicable | Completed | 37 | Polypill pilot study for cardiovascular risk reduction in people with HIV |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Phase 4 | Completed | 32 | Role of SLCO1B1 gene variants in the interaction between darunavir/ritonavir and pravastatin |
| [NCT00039663](https://clinicaltrials.gov/study/NCT00039663) | Phase 1 | Completed | 75 | Endothelial dysfunction as a cardiovascular risk factor in HIV patients on antiretroviral therapy |
| [NCT00665717](https://clinicaltrials.gov/study/NCT00665717) | Phase 1 | Completed | 24 | Effect of raltegravir on pravastatin pharmacokinetics in healthy volunteers |

---

## Literature Evidence

The article types below were inferred from titles and abstracts. Key findings are limited to what the abstracts state.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28416195](https://pubmed.ncbi.nlm.nih.gov/28416195/) | 2017 | RCT (Phase 4) | Lancet HIV | INTREPID: pitavastatin vs pravastatin in adults with HIV-1 and dyslipidaemia, a double-blind superiority trial at 12 and 52 weeks |
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | RCT | AIDS | Randomised, placebo-controlled study of pravastatin on body composition and cardiovascular markers in HIV-infected men on protease inhibitors |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | Randomised open-label study | Current HIV Research | Rosuvastatin, pravastatin and atorvastatin for protease inhibitor-associated hypercholesterolaemia in 94 adults |
| [30174281](https://pubmed.ncbi.nlm.nih.gov/30174281/) | 2018 | Secondary analysis of RCT | EBioMedicine | Proteomic analysis of statin effects on cardiovascular pathways in HIV, using INTREPID data |
| [28011249](https://pubmed.ncbi.nlm.nih.gov/28011249/) | 2017 | Clinical study | Comptes Rendus Biologies | Effect of 45 days of rosuvastatin or pravastatin on HDL subfractions in HIV patients on boosted protease inhibitors |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | Systematic review | Am J Cardiol | Usefulness of statin therapy in HIV-infected patients |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | Review | Am J Cardiovasc Drugs | Recommendations for managing drug interactions between statins and HIV medications |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | Real-life study | J Antimicrob Chemother | Management of interactions between antiretrovirals and statins in practice |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clin Pharmacokinet | Interactions between statins and antiviral protease inhibitors |
| [14727985](https://pubmed.ncbi.nlm.nih.gov/14727985/) | 2002 | Review | Am J Cardiovasc Drugs | Management of protease inhibitor-associated hyperlipidaemia |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 37/7.5/0638 | Pranalip | tablet | Valid (status not confirmed by SAHPRA) |
| 37/7.5/0639 | Pranalip 20 | tablet | Valid (status not confirmed by SAHPRA) |
| 37/7.5/0640 | Pranalip 40 | tablet | Valid (status not confirmed by SAHPRA) |
| 38/7.5/0123 | Aspen pravastatin | tablet | Valid |
| 38/7.5/0139 | Aspen pravastatin | tablet | Valid |

Showing 5 of 32 registrations (valid registrations first).

<!-- licenses:end -->

Pravastatin is currently **marketed** in South Africa. The SAHPRA-registered products are oral tablets from several manufacturers. The detailed licence table is generated by the site program from the licence records, so it is not repeated here. Essential Medicines List status is not recorded in the data compiled for this report.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

The compiled literature and trials do show that interactions with antiretrovirals matter in this setting. They include protease inhibitors such as darunavir/ritonavir, which can raise pravastatin levels. The degree of interaction varies between patients and may be influenced by SLCO1B1 gene variants.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The 13 trials and 20 publications address lipid and cardiovascular management in people with HIV, not treatment of HIV infection itself. No cited study directly tests pravastatin against the predicted disease, so the evidence level is L5. The high TxGNN score of 0.9974 alone does not justify moving forward.

**To proceed, the following is needed:**
- A clear statement of the intended use, either as an antiviral or as supportive care for HIV-associated dyslipidaemia, with studies that directly test that use
- Mechanism of action data linking pravastatin to HIV biology, if an antiviral effect is claimed
- Warnings and contraindications from the SAHPRA-approved Professional Information, which were not available for this report
- An interaction review against antiretroviral regimens used in South Africa

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

