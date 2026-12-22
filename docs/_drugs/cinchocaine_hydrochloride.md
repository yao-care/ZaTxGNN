---
layout: default
title: Cinchocaine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 119
evidence_level: L5
indication_count: 7
drugbank_id: DB00527
monitor_inn: "Cinchocaine"
predicted_indications: ["bronchitis", "acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "acne keloid", "hydroa vacciniforme, familial", "amyopathic dermatomyositis"]
last_modified_at: 2026-12-22
description: "Cinchocaine Hydrochloride: predicted new indication Bronchitis (evidence level L5). In South Africa: 6 SAHPRA registrations (5 valid)"
---

# Cinchocaine Hydrochloride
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

## Cinchocaine Hydrochloride: Bronchitis
{: .text-alpha }

## One-Sentence Summary

The TxGNN model was **unable to generate repurposing predictions** for this drug because a DrugBank ID and mechanism of action data were not available in the current Evidence Pack.
A meaningful repurposing evaluation cannot proceed until the two identified critical data gaps (DG001, DG002) are resolved.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 — No model predictions or studies available |
| South Africa Market Status | Marketed (valid licences: 5 of 6; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 6 (valid: 5, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

---

## Why No Prediction Was Generated

The TxGNN repurposing pipeline requires a valid **DrugBank ID** to anchor the drug within the knowledge graph and retrieve mechanism of action data.

> **Likely cause:** The query may have matched on a synonym or salt form without returning a resolvable DrugBank accession number. Cinchocaine is also marketed under the INN **dibucaine** — a targeted search using this alternative name may resolve the mapping.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| E/11.8/0667 | Scheriproct (new formulary) | ointment | Valid |
| E/11.8/0668 | Scheriproct (new formulary) | Suh | Valid |
| E529 (ACT 101 1965) | Proctosedyl Suppositories | suppository | Valid (status not confirmed by SAHPRA) |
| E530 (ACT 101 1965) | Proctosedyl Ointment | ointment | Valid (status not confirmed by SAHPRA) |
| H/16.3/199 | MEDI-KEEL A Throat Gargle | solution | Valid |

Showing 5 of 6 registrations (valid registrations first).

<!-- licenses:end -->

> **Note for reviewers:** Cinchocaine is commonly used in multi-ingredient combination products (e.g., cinchocaine + hydrocortisone for haemorrhoidal conditions, or cinchocaine + prednisolone in suppository/ointment forms) that are registered in other jurisdictions. A targeted SAHPRA search covering combination products containing cinchocaine is recommended to confirm whether any such products hold South African registration.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA via the online MedSafety portal (https://www.sahpra.org.za).

> **Critical Notice:** Both safety data gaps in this Evidence Pack are unresolved:
> - **DG001 (Blocking):** SAHPRA-approved warnings and contraindications were not retrieved. This prevents completion of the mandatory Safety Screening Step 1 (S1). No clinical repurposing evaluation can begin until this is resolved.
> - **DDI data:** The drug interaction query returned no results (`query_status: not_found`). This may reflect an unresolved drug identifier rather than a true absence of interactions — cinchocaine is known to interact with other sodium channel-blocking agents and certain antiarrhythmics.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Without these, no repurposing candidates were predicted, and the safety screening process cannot be initiated. There is no evidence base to evaluate at this time.

**To proceed, the following is needed:**

- [ ] **\[Blocking — DG001\]** Retrieve the SAHPRA-approved Professional Information (PI) PDF from the SAHPRA product database and extract key warnings, contraindications, and special population precautions
- [ ] **\[High — DG002\]** Re-query DrugBank using the alternative INN **dibucaine** (and variant spellings: cinchocaine, cincocaína) to obtain a confirmed DrugBank accession ID and mechanism of action
- [ ] Once DrugBank ID is confirmed, re-run the TxGNN prediction pipeline to generate ranked repurposing candidates
- [ ] Conduct a SAHPRA product search for **combination products** containing cinchocaine (e.g., with hydrocortisone, prednisolone) to accurately characterise South African market presence
- [ ] Re-run drug interaction query using the confirmed DrugBank ID to populate DDI data

---

*This report is generated for research purposes only and does not constitute medical advice. All repurposing candidates require clinical validation before application. Data sourced from TxGNN Evidence Pack version v4, data cutoff 2026-04-05.*
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

