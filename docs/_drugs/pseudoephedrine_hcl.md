---
layout: default
title: Pseudoephedrine Hcl
parent: Model Prediction Only (L5)
nav_order: 448
evidence_level: L5
indication_count: 2
drugbank_id: DB00852
monitor_inn: "Pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Pseudoephedrine Hcl: predicted new indication Nasal cavity disease (evidence level L5). In South Africa: 124 SAHPRA registrations (62 valid)"
---

# Pseudoephedrine Hcl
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

## Pseudoephedrine Hcl: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Pseudoephedrine HCl is an oral sympathomimetic decongestant that is widely marketed in South Africa, mostly in combination cold and flu products.
The TxGNN model predicts it may be useful for **nasal cavity disease**, with a score of **0.9975**.
Currently there are **no registered clinical trials** and **6 publications** (mostly animal studies and one review), so the support is indirect.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 62 of 124; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 124 (valid: 62, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pseudoephedrine hcl as: Norepinephrine transporter releasing agent ([ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483), CC BY-SA 3.0; accessed 2026-12-21.) From general pharmacology, pseudoephedrine releases norepinephrine indirectly and has some direct alpha-adrenergic agonist activity. This constricts the blood vessels in the nasal mucosa, reduces swelling and relieves congestion.

That mechanism fits nasal congestion, a main symptom in many nasal cavity conditions such as nonallergic rhinitis. This fit is probably why the model gave a high score.

The supporting literature is largely preclinical. It consists of dog and cat nasal congestion models, including a comparison of oral pseudoephedrine with phenylpropanolamine, and one review chapter on nonallergic rhinitis. None of these studies directly tests pseudoephedrine in a defined human "nasal cavity disease" population. Because "nasal cavity disease" is a broad category and the drug is already sold as a decongestant, this prediction may describe a use that is already established. Whether the current label covers it should be checked against the approved Professional Information (PI).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Review | Allergy Asthma Proc | Overview of nonallergic rhinitis, with symptoms of congestion, rhinorrhoea and sneezing, and its inflammatory and non-inflammatory causes |
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | Preclinical | Am J Rhinol | Compared oral and topical decongestant effects of phenylpropanolamine and d-pseudoephedrine using acoustic rhinometry |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Preclinical | J Pharmacol Toxicol Methods | Characterised a chronic dog model of nasal congestion for studying decongestant drugs |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Preclinical | Am J Rhinol | Dog model of nasal congestion measured by acoustic rhinometry |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Preclinical | Am J Rhinol | Model of allergic nasal congestion in ragweed-sensitised dogs |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Preclinical | Am J Rhinol Allergy | Loratadine plus montelukast produced decongestion in a cat model; d-pseudoephedrine was also studied |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | Preclinical | J Pharmacol Exp Ther | Selective α2C-adrenergic agonists tested in animal models of nasal congestion |

---

## South Africa Market Information

The South African market status is **Marketed**. The data compiled for this report list 124 SAHPRA registrations. 62 are valid (4 single-ingredient and 58 combination products), 62 are cancelled, and the status of 2 could not be confirmed. The list is complete. Most valid registrations are combination cold, flu, cough and sinus products.

The register entries carry no approved-indication text, so no indication summary can be given. Essential Medicines List status is not available in the data compiled for this report.

Single-ingredient products with valid registrations:

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 27/5.8/0533 | Drilix | syrup | Valid (status not confirmed by SAHPRA) |
| 29/11.3/0316 | Relislim | tablet | Valid |
| Y/5.8/136 | Merck-Fed Tablets | tablet | Valid |
| 27/10.1/0002 | Benylin Dmd | syrup | Valid |
| 27/10.1/0490 | Coryx Cough And Cold | solution | Valid |

Showing 5 of 124 registrations (valid registrations first).

<!-- licenses:end -->

A fourth single-ingredient registration (27/5.8/0533, Drilix syrup) is listed as valid but its status is unconfirmed.

---

## Safety Considerations

Please refer to the SAHPRA-approved Professional Information (PI) for safety information. Report adverse drug reactions to SAHPRA.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The score is very high (0.9975), and the mechanism is plausible for nasal congestion. However, no study directly examines this disease, so the evidence level is L5. The evidence is limited to animal models and a general review, and no human trial data are available. Safety information from the PI is also missing.

**To proceed, the following is needed:**
- Check the approved PI to see whether nasal congestion or nasal cavity conditions are already labelled uses
- Define which specific nasal cavity condition is meant, since the term is broad
- Human clinical data (trials or systematic reviews) of pseudoephedrine in that condition
- Mechanism of action data and PI safety information (warnings, contraindications, interactions), particularly for cardiovascular risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

