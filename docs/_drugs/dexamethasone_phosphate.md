---
layout: default
title: Dexamethasone Phosphate
parent: Model Prediction Only (L5)
nav_order: 163
evidence_level: L5
indication_count: 9
drugbank_id: DB01234
monitor_inn: "Dexamethasone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo", "prolapse of lacrimal gland"]
last_modified_at: 2026-12-22
description: "Dexamethasone Phosphate: predicted new indication Alopecia mucinosa (evidence level L5). In South Africa: 50 SAHPRA registrations (37 valid)"
---

# Dexamethasone Phosphate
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

## Dexamethasone Phosphate: Alopecia mucinosa
{: .text-alpha }

## One-Sentence Summary

Dexamethasone phosphate is a phosphate ester prodrug of dexamethasone, a potent synthetic glucocorticoid corticosteroid widely used for its anti-inflammatory and immunosuppressive properties. The TxGNN model has **not generated any predicted new indications** for this compound, and the evidence pack contains significant data gaps that prevent a meaningful repurposing assessment at this time.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Alopecia mucinosa |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 (No predictions or supporting studies) |
| South Africa Market Status | Marketed (valid licences: 37 of 50; 1 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 50 (valid: 37, of which 1 not confirmed by SAHPRA) |
| Recommended Decision | **Hold** |

## Why is This Prediction Reasonable?

This section cannot be completed as the TxGNN model did not generate any predicted new indications for dexamethasone phosphate.

According to the Mechanism of Action section of the US FDA-approved prescribing information for dexamethasone phosphate: "Dexamethasone, a corticosteroid, has been shown to suppress inflammation by inhibiting multiple inflammatory cytokines resulting in decreased edema, fibrin deposition, capillary leakage and migration of inflammatory cells." ([DailyMed: Ozurdex (dexamethasone) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b204f44-6e8a-4d17-803c-268f0b04679f), label version 2026-03-11; accessed 2026-12-21.) Based on established pharmacological knowledge, dexamethasone phosphate is a water-soluble prodrug of dexamethasone — a long-acting fluorinated corticosteroid that acts by binding to intracellular glucocorticoid receptors, modulating gene transcription to suppress inflammatory and immune responses. It is one of the most widely used corticosteroids globally for conditions ranging from inflammatory disorders, allergic reactions, and autoimmune diseases to cerebral oedema, chemotherapy-induced nausea, and as part of COVID-19 treatment protocols (per the RECOVERY trial).

However, since no TxGNN repurposing candidates were generated, no mechanism-based assessment of a new indication can be provided. The absence of predictions may be due to: (1) a failure to map dexamethasone phosphate to a DrugBank ID (noted as `null` in the evidence pack), (2) the compound being a salt/prodrug form not directly represented in the TxGNN knowledge graph, or (3) insufficient linkage between the drug entity and the knowledge graph nodes.

## Clinical Trial Evidence

Currently no related clinical trials registered in the evidence pack. Note that dexamethasone (the parent compound) has extensive global clinical trial data — the absence here reflects a data collection gap rather than true absence of evidence.

## Literature Evidence

Currently no related literature available in the evidence pack.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 44/15.2/0045 | Ozurdex intravitreal | Imp | Valid |
| 54/32/0323 | Neofordex | tablet | Valid |
| H1143 | Maxidex 5ml | drops | Valid |
| 33/21.5.1/0512 | Pharma-q dexamethasone phosphate ampoule | injection | Valid |
| 41/21.5.1/0814 | Tagalon | injection | Valid |

Showing 5 of 50 registrations (valid registrations first).

<!-- licenses:end -->

However, it should be noted that **dexamethasone** (the parent compound) is included on the **South African Essential Medicines List (EML)** and is widely available in South Africa in multiple formulations (oral tablets, injectable solutions, ophthalmic preparations).

## Safety Considerations

> Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

**Note:** All safety fields (key warnings, contraindications, drug interactions) in the evidence pack are flagged as data gaps. Given that dexamethasone is a well-established medicine, comprehensive safety information is available in standard pharmacological references and the SAHPRA-approved PI documents. Key considerations for dexamethasone include:
- Adrenal suppression with prolonged use
- Immunosuppression and infection risk
- Hyperglycaemia and diabetogenic effects
- Osteoporosis with chronic use
- Multiple significant drug-drug interactions (CYP3A4 substrate)

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence pack contains critical data gaps — no DrugBank ID mapping, no TxGNN predictions, no regulatory data, and no safety information. A meaningful drug repurposing evaluation cannot be conducted without these foundational elements.

**To proceed, the following is needed:**
- **Resolve DrugBank ID mapping**: Dexamethasone phosphate (DrugBank: DB14649) or parent compound dexamethasone (DrugBank: DB01234) should be correctly linked to enable TxGNN TxGNN model (deep learning) predictions
- **Re-run TxGNN prediction pipeline** with the corrected DrugBank mapping to generate repurposing candidates
- **Collect SAHPRA registration data** for dexamethasone and its salt forms available in South Africa
- **Obtain safety data** from the SAHPRA-approved Professional Information (PI) and DrugBank

---

*Disclaimer: This report is for research purposes only and does not constitute medical advice. Drug repurposing candidates require clinical validation before application. All predictions require further verification through appropriately designed clinical studies.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the evidence pack" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ozurdex (dexamethasone) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b204f44-6e8a-4d17-803c-268f0b04679f) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

