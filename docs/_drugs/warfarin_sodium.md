---
layout: default
title: Warfarin Sodium
parent: Model Prediction Only (L5)
nav_order: 553
evidence_level: L5
indication_count: 7
drugbank_id: DB00682
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-12-22
description: "Warfarin Sodium: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). In South Africa: 23 SAHPRA registrations (17 valid)"
---

# Warfarin Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Warfarin Sodium: Heparin cofactor 2 deficiency
{: .text-alpha }

## One-Sentence Summary

Warfarin sodium is an oral vitamin K antagonist anticoagulant that is widely marketed in South Africa. The TxGNN model predicts it may be useful for **heparin cofactor 2 deficiency**, with a score of 0.9987. The evidence is limited to **3 case or family reports** and no registered clinical trials.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 17 of 23; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 23 (valid: 17, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for warfarin sodium: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), label version 2026-10-28; accessed 2026-12-21.) Warfarin is generally known to inhibit the synthesis of vitamin K-dependent clotting factors (II, VII, IX and X) as well as proteins C and S, producing long-term anticoagulation.

Heparin cofactor II inhibits thrombin through a dermatan sulfate-dependent route, so its deficiency creates a hypercoagulable state. Long-term anticoagulation is therefore biologically plausible for affected patients. However, this is a mechanistic argument only. The available reports describe thrombosis in patients with the deficiency and do not show that warfarin prevents it.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Case report | Nihon Kyobu Shikkan Gakkai zasshi | Congenital deficiency with repeated venous thrombosis and pulmonary infarction in a 48-year-old woman. She was treated with warfarin for 7 years and then switched to low-dose heparin after admission. |
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Case report | Kyobu geka | Familial deficiency in a 14-year-old girl with a large right ventricular thrombus that was surgically removed. |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Case report (family) | Journal of UOEH | Family with multiple thromboses, including an infant death at 56 days. A sibling developed recurrent deep vein thrombosis despite warfarin. |

These reports describe the disease and thrombosis in affected patients. None of them is a controlled study of warfarin for heparin cofactor II deficiency, so they do not establish efficacy.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 49/8.2/1056 | Warfarin 5Mg Austell | tablet | Valid |
| 54/8.2/0676 | Segavin 5 Mg | tablet | Valid (status not confirmed by SAHPRA) |
| 54/8.2/0680.676 | Warfarin 5 Unicorn | tablet | Valid (status not confirmed by SAHPRA) |
| 56/8.2/0658 | Warfarin 5 Biotech | tablet | Valid |
| A38/8.2/0422 | Cipla-warfarin | tablet | Valid |

Showing 5 of 23 registrations (valid registrations first).

<!-- licenses:end -->

Warfarin is registered as a single-ingredient oral tablet by multiple manufacturers (for example Austell, Biotech Laboratories, Cipla, Aspen and Macleods). Several other registrations are cancelled. The registration records carry no approved indication text.

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials or controlled studies address this disease directly. The only support is three case or family reports, so the prediction is a research question rather than an actionable indication.

**To proceed, the following is needed:**
- Controlled or cohort data on warfarin for thrombosis prevention in heparin cofactor II deficiency
- Mechanism of action data for warfarin
- Warnings and contraindications from the SAHPRA-approved package insert
- A monitoring plan covering INR and bleeding risk, with teratogenicity precautions in pregnancy

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

