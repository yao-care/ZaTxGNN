---
layout: default
title: Ephedrine Hcl
parent: Model Prediction Only (L5)
nav_order: 216
evidence_level: L5
indication_count: 2
drugbank_id: DB01364
monitor_inn: "Ephedrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-22
description: "Ephedrine Hcl: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 42 SAHPRA registrations (25 valid)"
---

# Ephedrine Hcl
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

## Ephedrine Hcl: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Ephedrine HCl is a sympathomimetic drug that is marketed in South Africa mostly in combination products, including cough and cold preparations and an injection.
The TxGNN model predicts it may be useful for **nasal cavity disease**, with a score of 0.9990.
No clinical trials are registered and only **2 publications** (one uncontrolled observation from 2000 and one 1964 combination-product study) touch on this direction, so the evidence is limited to the model prediction and general pharmacology.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 25 of 42; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 42 (valid: 25, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ephedrine hcl: "Ephedrine sulfate is a sympathomimetic amine that directly acts as an agonist at α- and β-adrenergic receptors and indirectly causes the release of norepinephrine from sympathetic neurons. Pressor effects by direct alpha- and beta-adrenergic receptor activation are mediated by increases in arterial pressures, cardiac output, and peripheral resistance." ([DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f), label version 2024-09-16; accessed 2026-12-21.) The following rests on general pharmacology rather than on the supplied record.

Ephedrine acts on adrenergic receptors directly (alpha and beta agonism) and indirectly (release of norepinephrine). Alpha-1 mediated vasoconstriction of nasal mucosal vessels reduces swelling and congestion. This is biologically plausible for rhinitis and nasal obstruction, and sympathomimetics are widely known as nasal decongestants. This is consistent with the high model score.

Practical concerns would need to be addressed: systemic effects (raised blood pressure, fast heart rate, central nervous system stimulation), and tachyphylaxis or rebound congestion with prolonged topical use.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11789239](https://pubmed.ncbi.nlm.nih.gov/11789239/) | 2000 | Preliminary clinical observation (uncontrolled) | Zhongguo Zhong Xi Yi Jie He Za Zhi | Observation of a rhinitis spray in chronic rhinitis; likely a multi-ingredient formulation, so the contribution of ephedrine cannot be separated |
| [14211229](https://pubmed.ncbi.nlm.nih.gov/14211229/) | 1964 | Experimental clinical testing (combination product) | Svenska Lakartidningen | Antihistamine (N-hydroxyethylpromethazine chloride) combined with ephedrine hydrochloride tested in the nasal cavity; no abstract available |

Neither publication tests ephedrine alone in a controlled design, so they are treated as weak, indirect support.

---

## South Africa Market Information

Of the licences recorded, 25 are valid combination-product licences, 17 are cancelled, and none is a valid single-ingredient licence. The licence records carry no indication text, and the data compiled for this report does not include Essential Medicines List status. Representative valid combination products:

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 28/5.8/0273 | Flusin | capsule | Valid |
| 29/5.8/0782 | Sinuend | tablet | Valid |
| C0795 | Grippon Cold And Flu Syrup | syrup | Valid |
| C0810 | Colcleer(cold+flu) | tablet | Valid |
| G0533 | Lenazine Forte | syrup | Valid |

Showing 5 of 42 registrations (valid registrations first).

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible, but no registered trials exist, the two publications are weak and indirect, and no study directly and clearly shows ephedrine alone benefiting nasal cavity disease. Safety data from the product labels are also missing, so the work cannot move beyond a research question.

**To proceed, the following is needed:**
- Download and review the SAHPRA package inserts for warnings and contraindications
- Obtain mechanism of action data (for example from DrugBank)
- Controlled clinical evidence of ephedrine in nasal conditions, with attention to systemic exposure and rebound congestion
- Clarification of the approved indications of the local products, since the licence records carry no indication text

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

