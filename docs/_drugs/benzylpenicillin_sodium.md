---
layout: default
title: Benzylpenicillin Sodium
parent: Model Prediction Only (L5)
nav_order: 63
evidence_level: L5
indication_count: 7
drugbank_id: DB01053
monitor_inn: "Benzylpenicillin"
predicted_indications: ["pericoronitis", "gingival recession", "canker sore", "ulcerative stomatitis", "denture stomatitis", "chemotherapy-induced oral mucositis", "leukoplakia of gingiva"]
last_modified_at: 2026-12-22
description: "Benzylpenicillin Sodium: predicted new indication Pericoronitis (evidence level L5). In South Africa: 25 SAHPRA registrations (22 valid)"
---

# Benzylpenicillin Sodium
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

## Benzylpenicillin Sodium: Pericoronitis
{: .text-alpha }

## One-Sentence Summary

Benzylpenicillin Sodium (Penicillin G) is a foundational beta-lactam antibiotic with well-established use in treating serious bacterial infections such as pneumococcal pneumonia, syphilis, meningococcal meningitis, and streptococcal septicaemia.
The TxGNN model **did not generate any repurposing predictions** for this drug in the current run, likely due to an unresolved DrugBank identifier and absent regulatory input data.
Without prediction output, mechanism of action documentation, or SAHPRA registration records in the Evidence Pack, **no evidence-based repurposing recommendation can be made at this stage**.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pericoronitis |
| TxGNN Prediction Score | 0.9936 |
| Evidence Level | N/A — no prediction output produced |
| South Africa Market Status | Marketed (valid licences: 22 of 25; 3 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 25 (valid: 22, of which 3 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 56/20.1.2/0384 | Benzathine Benzylpenicillin 1.2Mu Ando | injection | Valid |
| 56/20.1.2/0385 | Benzathine Benzylpenicillin 2.4Mu Ando | injection | Valid |
| 56/20.1.2/0929 | Benpen 1Mu | injection | Valid |
| 56/20.1.2/0930 | Benpen 5Mu | injection | Valid |
| A/20.1.2/626 | Benzyl Penicillin Fresenius 1Mu | injection | Valid |

Showing 5 of 25 registrations (valid registrations first).

<!-- licenses:end -->

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA via the MedErr reporting system.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN pipeline returned no predictions for Benzylpenicillin Sodium, and the Evidence Pack is missing all three inputs required for evaluation — a resolved DrugBank ID, SAHPRA licensing records, and mechanism of action data — making any repurposing recommendation premature.

> **Note for reviewers:** Benzylpenicillin Sodium (Penicillin G) is a WHO Essential Medicine and is in routine clinical use across South Africa (e.g., for syphilis treatment in PMTCT programmes and rheumatic fever prophylaxis). The absence of SAHPRA records in this Evidence Pack most likely reflects a **data ingestion gap** rather than a genuine lack of registration.

**To proceed, the following is needed:**

- **Resolve DrugBank ID**: Query the DrugBank API for "Benzylpenicillin" / "Penicillin G" to obtain the canonical identifier (expected: DB01053) and retrieve the full mechanism of action
- **Verify SAHPRA registration**: Cross-check the SAHPRA online medicines register directly; Penicillin G injections are expected to appear under several licence holders
- **Check Essential Medicines List (EML) status**: Confirm inclusion on the South African Standard Treatment Guidelines and EML (adult and paediatric), which would affect formulary access decisions
- **Re-run TxGNN prediction** once drug identity and regulatory inputs are confirmed
- **Retrieve PI document**: Download the SAHPRA-approved package insert to populate contraindications, warnings (particularly penicillin hypersensitivity / anaphylaxis risk), and drug interaction data
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

