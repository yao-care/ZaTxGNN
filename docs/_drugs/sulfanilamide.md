---
layout: default
title: Sulfanilamide
parent: Model Prediction Only (L5)
nav_order: 431
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Sulfanilamide"
predicted_indications: ["postmenopausal atrophic vaginitis", "ulceration of vulva", "vulvar neoplasm", "trichomonal vulvovaginitis"]
description: "Sulfanilamide: predicted new indication Postmenopausal atrophic vaginitis (evidence level L5). In South Africa: 7 SAHPRA registrations (5 valid)"
---

# Sulfanilamide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Sulfanilamide: Postmenopausal atrophic vaginitis
{: .text-alpha }

## One-Sentence Summary

Sulfanilamide is a sulfonamide antibacterial, originally used for vulvovaginal infections such as vulvovaginal candidiasis, bacterial vaginosis and vaginitis.
The TxGNN model predicts it may be effective for **postmenopausal atrophic vaginitis**, but **no clinical trials and no publications** currently support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Postmenopausal atrophic vaginitis |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| South Africa Market Status | Marketed (valid licences: 5 of 7) |
| Number of SAHPRA Registrations | 7 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sulfanilamide as: Bacterial dihydropteroate synthase inhibitor ([ChEMBL CHEMBL21 (sulfanilamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL21), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, sulfanilamide is a bacteriostatic sulfonamide. It blocks bacterial folate synthesis by competing with para-aminobenzoic acid (PABA) and inhibiting dihydropteroate synthase.

Postmenopausal atrophic vaginitis is a different problem. It is driven by oestrogen deficiency and thinning of the vaginal epithelium, not by infection. Sulfanilamide has no known oestrogenic or tissue-restorative action. Treat this prediction with caution.

### Other predicted indications

The other nine predictions fall into three groups:

- Trichomonal vulvovaginitis and vaginal discharge are infection-related, but the evidence is weak (see below).
- **Plausible only for secondary bacterial infection:** Ulceration of vulva and herpetic vulvovaginitis. The underlying causes (herpes, syphilis, autoimmune disease) are not bacterial, and herpes needs antivirals such as acyclovir.
- **No plausible mechanism:** Vulvar neoplasm, leukoplakia of vagina, apocrine adenosis of breast and blunt duct adenosis of breast. The last two share an identical score, which suggests a TxGNN model (deep learning) artefact.

## Clinical Trial Evidence

Currently no related clinical trials registered for postmenopausal atrophic vaginitis. None were found for any of the other nine predicted indications either.

## Literature Evidence

There is no literature for the top-ranked prediction, postmenopausal atrophic vaginitis. The most relevant publications found for other predictions are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9132982](https://pubmed.ncbi.nlm.nih.gov/9132982/) | 1997 | RCT (comparator study) | Sex Transm Dis | Multicentre comparison of clotrimazole vaginal tablets, oral metronidazole and sulfanilamide/aminacrine/allantoin vaginal suppositories in symptomatic trichomoniasis. Sulfanilamide was not the focus. (Linked to infective vaginitis) |
| [7330756](https://pubmed.ncbi.nlm.nih.gov/7330756/) | 1981 | Review | Sex Transm Dis | General review of vulvovaginitis therapy. Metronidazole is the reliable treatment for trichomoniasis, and imidazole antifungals are superior to polyenes for candidiasis. (Linked to trichomonal vulvovaginitis and infective vaginitis) |
| [13333451](https://pubmed.ncbi.nlm.nih.gov/13333451/) | 1956 | Review / clinical experience | Med Times | Office management of leukorrhoea. (Linked to vaginal discharge) |
| [14360612](https://pubmed.ncbi.nlm.nih.gov/14360612/) | 1954 | Case series | Zentralbl Gynakol | Clinical experience with a vaginal preparation for fluor vaginalis. (Linked to vaginal discharge) |
| [14896783](https://pubmed.ncbi.nlm.nih.gov/14896783/) | 1951 | Case series | Dtsch Med Wochenschr | Leukorrhoea treated with Viozol. (Linked to vaginal discharge) |
| [14796369](https://pubmed.ncbi.nlm.nih.gov/14796369/) | 1950 | Case series | Med Klin | New treatment of leukorrhoea with Gynaedron. (Linked to vaginal discharge) |

**Limitations:** Apart from the 1997 comparator trial, the publications are decades old, are mostly uncontrolled clinical experience reports, and largely do not assess sulfanilamide directly. Several further retrieved papers (a nitrofuran animal study and two gonorrhoea papers, PMIDs 15830472, 14107752 and 14148729) were off-topic and are not listed.

## South Africa Market Information

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| H1078 | Ams | ointment | Valid |
| G1639 | Resmed A.M.S. Cream | Not recorded | Valid |
| G1957 | K.J.K. Antiseptic Cream | Not recorded | Valid |
| G2087 | Daromide Ointment | Not recorded | Valid |
| H1076 | Gensulph Ointment | Not recorded | Valid |

Showing 5 of 7 registrations (valid registrations first).

<!-- licenses:end -->

Essential Medicines List (EML) status could not be determined from the data compiled for this report.

<!-- review:begin za-lic-20261105-sulfanilamide-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Both registrations are valid single-ingredient entries. The Adco-ipratropium entry is named for a different drug (ipratropium), so the registration match should be checked against the SAHPRA register before it is relied upon. Essential Medicines List (EML) status could not be determined from the data compiled for this report." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-sulfanilamide-1 -->

<!-- review:begin za-lf-20261225-sulfanilamide-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Sulfanilamide the data hold 7 registrations, of which 5 are current and 2 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | ointment | 1 |
| Pharmacological classification | A 1301, ANTISEPTICS, DISINFECTANTS AND CLEANSING AGENTS | 3 |
| Pharmacological classification | A 1401, WOUND DISINFECTANTS | 2 |
| Formulation | Combination product | 5 |
| Registration holder | Adcock Ingram Limited | 1 |
| Registration holder | Resmed Healthcare | 1 |
| Registration holder | DELMAAK LABORATORIES (PTY) LTD | 1 |
| Registration holder | QUATROMED LIMITED | 1 |
| Registration holder | Alliance Pharma (Pty) Ltd | 1 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 5 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-sulfanilamide-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these are graph associations, not label text): inherited porphyria, porphyrin metabolism disease, porphyria, kidney disease, pyoureter, haematologic disease, liver disease, gallbladder disease, G6PD deficiency, glycogen storage disease, cystinuria and galactosemia.
- **Drug interactions:** No interaction records were found.

For label-based warnings, contraindications and dosing, please refer to the SAHPRA-approved Professional Information (PI). Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The top prediction, postmenopausal atrophic vaginitis, is an oestrogen-deficiency condition with no plausible sulfanilamide mechanism, and no trials or publications support it. All ten predictions remain at the model-prediction stage (L4–L5), and the evidence behind the best-supported ones is old, indirect and of low quality. Modern guidelines favour other agents for the infective conditions.

**To proceed, the following is needed:**
- SAHPRA Professional Information (package insert) warnings, contraindications and approved indications. This is currently a blocking gap for safety screening.
- Mechanism of action data from DrugBank.
- Confirmation of the two SAHPRA registrations, including the product-to-drug match and EML status.
- A reassessment of whether the non-infective predictions (atrophic vaginitis, vulvar neoplasm, leukoplakia, breast adenosis) merit any further work. On current evidence they do not.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Both registrations are valid single-ingredient entries. The Adco-ipratropium entry is named for a different drug (ipratropium), so the regis" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL21 (sulfanilamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL21) |
| 2026-12-25 | Registration facts for South Africa (counted over 5 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

