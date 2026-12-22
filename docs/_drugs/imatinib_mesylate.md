---
layout: default
title: Imatinib Mesylate
parent: Model Prediction Only (L5)
nav_order: 270
evidence_level: L5
indication_count: 10
drugbank_id: DB00619
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
last_modified_at: 2026-12-22
description: "Imatinib Mesylate: predicted new indication Heart fibrosarcoma (evidence level L5). In South Africa: 26 SAHPRA registrations (23 valid)"
---

# Imatinib Mesylate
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

## Imatinib Mesylate: Heart fibrosarcoma
{: .text-alpha }

---

## One-Sentence Summary

Imatinib mesylate is a targeted tyrosine kinase inhibitor with a well-established role in oncology, most widely recognised for its use in chronic myeloid leukaemia (CML) and gastrointestinal stromal tumours (GIST). A **Hold** decision is recommended until the critical data gaps are resolved.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heart fibrosarcoma |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | Unable to assess |
| South Africa Market Status | Marketed (valid licences: 23 of 26) |
| Number of SAHPRA Registrations | 26 (valid: 23) |
| Recommended Decision | **Hold** |

---

## Why a Prediction Cannot Be Assessed Yet

This Evidence Pack did not return any TxGNN predicted indications for imatinib mesylate. Without a model-generated candidate disease, no mechanistic bridge between a known indication and a new target condition can be formally evaluated.

According to the Mechanism of Action section of the US FDA-approved prescribing information for imatinib mesylate: "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), label version 2026-12-08; accessed 2026-12-21.) From published pharmacological literature, imatinib mesylate is known to selectively inhibit the BCR-ABL, c-Kit, and PDGF receptor (PDGFR) tyrosine kinases. This multi-kinase inhibitory profile is the basis for its use in haematological malignancies and solid tumours driven by oncogenic kinase signalling. Once MOA data is retrieved from DrugBank and TxGNN predictions are generated, this mechanistic profile could support repurposing into several kinase-driven disease contexts.

Until the pipeline is run successfully and indications are predicted, the repurposing rationale remains speculative and cannot be responsibly presented to clinicians.

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 38/34/0143 | Gleevec | tablet | Valid |
| 38/34/0144 | Gleevec | tablet | Valid |
| 42/34/0496 | Imavec | capsule | Valid |
| 44/26/0886 | Sunmatin | tablet | Valid |
| 44/26/0887 | Sunmatin | tablet | Valid |

Showing 5 of 26 registrations (valid registrations first).

<!-- licenses:end -->

## Cytotoxicity

Imatinib mesylate belongs to the targeted antineoplastic class (tyrosine kinase inhibitor). The following information reflects its established pharmacological classification.

| Item | Content |
|------|---------|
| Cytotoxicity Classification | Targeted therapy — BCR-ABL / c-Kit / PDGFR tyrosine kinase inhibitor |
| Myelosuppression Risk | Moderate — neutropenia and thrombocytopenia are frequently reported class effects |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | Full blood count (FBC) with differential, liver function tests (LFTs), renal function, body weight and fluid retention |
| Handling Protection | Standard cytotoxic handling precautions apply; oral tablet formulation requires care during dispensing |

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for complete safety information. Report adverse drug reactions to SAHPRA via the MedSafety reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Proceeding to clinical evaluation or procurement planning without these inputs would not be appropriate.

**To proceed, the following is needed:**

- **DrugBank linkage**: Map "IMATINIB MESYLATE" to its DrugBank entry to unlock MOA, category, and toxicity data
- **SAHPRA registration audit**: Confirm whether any imatinib products (e.g., Gleevec, generic imatinib) hold current SAHPRA approval; download and parse the PI for approved indications, warnings, and contraindications
- **Safety data extraction**: Retrieve key warnings, contraindications, and drug-drug interaction data from the SAHPRA PI and DrugBank interaction database
- **Evidence collection**: Once a predicted indication is confirmed, run ClinicalTrials.gov, PubMed, ICTRP, and PACTR collectors against the drug–disease pair

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data was not provided in this Evidence Pack" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

