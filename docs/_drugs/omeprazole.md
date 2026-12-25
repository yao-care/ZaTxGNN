---
layout: default
title: Omeprazole
parent: Model Prediction Only (L5)
nav_order: 356
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
description: "Omeprazole: predicted new indication Duodenal obstruction (evidence level L5). In South Africa: 48 SAHPRA registrations (39 valid)"
---

# Omeprazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Omeprazole: Duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Omeprazole is a proton pump inhibitor, originally used for gastric and duodenal ulcers, gastro-oesophageal reflux disease (GORD), oesophagitis and Zollinger-Ellison syndrome.
Of the ten predictions, the best-supported is **gastrojejunal (marginal) ulcer**, which is addressed in the conclusion.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Duodenal obstruction |
| TxGNN Prediction Score | 0.9964 |
| Evidence Level | L5 (small human studies in Barrett's oesophagus; no controlled efficacy trial) |
| South Africa Market Status | Marketed (valid licences: 39 of 48; 2 of the valid not confirmed by SAHPRA) |
| Number of SAHPRA Registrations | 48 (valid: 39, of which 2 not confirmed by SAHPRA) |
| Recommended Decision | Hold for duodenogastric reflux (Research Question); Proceed with Guardrails for gastrojejunal ulcer |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for omeprazole: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179), label version 2024-03-19; accessed 2026-11-19.) Omeprazole is a proton pump inhibitor. The literature describes it as irreversibly blocking the H+/K+ ATPase of the gastric parietal cell, which markedly reduces gastric acid secretion. Its efficacy in acid-related disease is well established.

For duodenogastric reflux, the rationale is only partial. Acid suppression may reduce mucosal injury from refluxed duodenal contents, but omeprazole does not stop bile reflux itself. Small human studies in Barrett's oesophagus (1998, 2000) examined its effect on duodenogastric and bile reflux, and a paediatric study (2006) looked at oesophageal bile reflux. Animal studies raise a safety concern: acid blockade under duodenogastric reflux promoted foregut growth stimulation and gastric carcinogenesis in rats (1996, 1999). The link is therefore plausible but unproven, and potentially harmful.

These are not true repurposing candidates. Others are weakly supported, such as duodenal obstruction and the two mastocytosis entries.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02685150](https://clinicaltrials.gov/study/NCT02685150) | N/A | Completed | 157 | Endoscopic tri-modal imaging to distinguish functional dyspepsia from reflux disease. A diagnostic study that does not test omeprazole for this indication. |

**Gastrojejunal ulcer (best-supported prediction)**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05799105](https://clinicaltrials.gov/study/NCT05799105) | Phase 4 | Recruiting | 122 | Open-capsule vs intact-capsule PPI for marginal ulcers after gastric bypass; directly relevant, no results yet |
| [NCT00557349](https://clinicaltrials.gov/study/NCT00557349) | Phase 4 | Completed | 40 | Zegerid (omeprazole/sodium bicarbonate) vs famotidine to prevent anastomotic ulcers after gastric bypass |
| [NCT03163680](https://clinicaltrials.gov/study/NCT03163680) | N/A | Completed | 295 | Low-dose PPI in acute peptic ulcer bleeding; related setting, not specific to gastrojejunal ulcer |
| [NCT02724150](https://clinicaltrials.gov/study/NCT02724150) | Phase 4 | Withdrawn | 0 | High vs low dose PPI in peptic ulcer bleeding; withdrawn, no evidence |

**Other predictions:** [NCT00557921](https://clinicaltrials.gov/study/NCT00557921) (COGENT-1, Phase 3, terminated, n=5000) tested clopidogrel plus omeprazole against clopidogrel to reduce upper GI bleeding and ulcer disease. It was listed for duodenal obstruction and peptic ulcer perforation, but it does not target either condition and its early termination limits interpretation.

## Literature Evidence

**Duodenogastric reflux**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9824338](https://pubmed.ncbi.nlm.nih.gov/9824338/) | 1998 | Clinical study (Barrett's) | Gut | Effect of omeprazole 20 mg twice daily on duodenogastric and gastro-oesophageal bile reflux |
| [10994616](https://pubmed.ncbi.nlm.nih.gov/10994616/) | 2000 | Clinical study (Barrett's) | Scand J Gastroenterol | Omeprazole may reduce antral duodenogastric reflux, despite higher intragastric pH increasing refluxate cytotoxicity |
| [16641575](https://pubmed.ncbi.nlm.nih.gov/16641575/) | 2006 | Prospective study (children) | J Pediatr Gastroenterol Nutr | Effect of omeprazole on oesophageal bile reflux in children |
| [10389684](https://pubmed.ncbi.nlm.nih.gov/10389684/) | 1999 | Animal study | Dig Dis Sci | Acid blockade with omeprazole promoted gastric carcinogenesis induced by duodenogastric reflux in rats (safety signal) |
| [8943968](https://pubmed.ncbi.nlm.nih.gov/8943968/) | 1996 | Animal study | Dig Dis Sci | Duodenogastric reflux stimulated foregut mucosal growth, potentiated by acid blockade |
| [33027361](https://pubmed.ncbi.nlm.nih.gov/33027361/) | 2020 | Animal study | Acta Cir Bras | Omeprazole and gastric adenocarcinoma in rats with duodenogastric reflux |

**Gastrojejunal ulcer and related conditions**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20925534](https://pubmed.ncbi.nlm.nih.gov/20925534/) | 2010 | RCT | N Engl J Med | Clopidogrel with or without omeprazole in coronary artery disease (cited for gastroduodenitis) |
| [8858742](https://pubmed.ncbi.nlm.nih.gov/8858742/) | 1996 | RCT | Scand J Gastroenterol | Omeprazole prevented peptic ulcer and dyspeptic symptoms in NSAID users |
| [37307528](https://pubmed.ncbi.nlm.nih.gov/37307528/) | 2023 | RCT | Am J Gastroenterol | Poliprotect vs omeprazole for heartburn and epigastric pain in endoscopy-negative patients |
| [39466269](https://pubmed.ncbi.nlm.nih.gov/39466269/) | 2024 | Review | JAMA | Peptic ulcer disease review |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Case report | Surg Endosc | Giant marginal ulcer after gastroenterostomy |

<!-- review:begin za-lt-20261225-omeprazole-1 -->

## Registered Clinical Trials in South Africa

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Omeprazole is an intervention and at least one trial site is in South Africa. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in South Africa? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in South Africa | Period |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | University of Kwazulu-Natal · Grey's Hospital · University of the Free State and 1 more | 2013-01 – 2018-03-01 |
| [NCT05646862](https://clinicaltrials.gov/study/NCT05646862) | A Study Evaluating the Efficacy and Safety of Inavolisib Plus Fulvestrant Compared With Alpelisib Plus Fulvestrant in Participants With HR-Positive, H… | Phase 3 | Recruiting | 420 | Dr. W.M. Szpak Incorporated trading as Rainbow Oncology · Hopelands Cancer Centre · Medical Oncology Centre of Rosebank and 2 more | 2023-06-07 – 2029-03-30 |
| [NCT00003617](https://clinicaltrials.gov/study/NCT00003617) | Chlorambucil Compared With No Further Therapy Following Anti-Helicobacter Therapy in Treating Patients With Low-Grade Lymphoma of the Stomach | Phase 3 | Unknown | 200 | Frere Hospital | 1995-03 |
| [NCT01911728](https://clinicaltrials.gov/study/NCT01911728) | Drug-drug Interaction Study With MDV3100 and a Cocktail of Substrates | Phase 1 | Completed | 14 | Parexel · Parexel/Qdot Pharma | 2011-07-25 – 2012-02-21 |
| [NCT01636557](https://clinicaltrials.gov/study/NCT01636557) | A Study to Evaluate the Effect of a Single Dose of CNTO 136 (Sirukumab) on CYP450 Enzyme Activities After Subcutaneous Administration in Patients With… | Phase 1 | Completed | 12 | Bloemfontein | 2012-10-11 – 2013-10-19 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — 6 trials found, 6 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end za-lt-20261225-omeprazole-1 -->

## South Africa Market Information

Approved indication text and manufacturer details are not available. Essential Medicines List status is not available in the data compiled for this report.

<!-- review:begin za-lic-20261105-omeprazole-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Omeprazole has 3 valid SAHPRA registrations, all single-ingredient oral products. Approved indication text and manufacturer details are not available." Removed: the number or status of registrations stated here did not match the SAHPRA registration data as of 2026-11-05, after registrations were matched by ingredient. The Quick Overview and the table under South Africa Market Information show the current figures. Source: [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/).

<!-- review:end za-lic-20261105-omeprazole-1 -->

<!-- licenses:begin -->

| Licence | Product | Dosage form | Status |
|------|------|------|------|
| 32/11.4.3/0087 | Altosec | capsule | Valid |
| 32/11.4.3/0222 | Losec mups | tablet | Valid |
| 32/11.4.3/0223 | Losec mups | tablet | Valid |
| 32/11.4.3/0224 | Losec Mups 40 | tablet | Valid |
| 34/11.4.3/0081 | Omiloc | capsule | Valid (status not confirmed by SAHPRA) |

Showing 5 of 48 registrations (valid registrations first).

<!-- licenses:end -->

<!-- review:begin za-lf-20261225-omeprazole-1 -->

## South Africa Registration Facts

This table is generated by programme from the South African registration data used in this report. For Omeprazole the data hold 48 registrations, of which 39 are current and 9 are no longer on the register. The counts below cover current registrations only, and the text in the Item column is copied from the source data without rewriting.

| Category | Item (as recorded by SAHPRA) | Current registrations |
|------|------|------|
| Dosage form | capsule | 31 |
| Dosage form | tablet | 5 |
| Dosage form | syringe | 1 |
| Dosage form | vial | 1 |
| Pharmacological classification | 11.4.3 Other | 21 |
| Pharmacological classification | 8.4 Plasma expanders | 1 |
| Pharmacological classification | 11.4.3 Antacids, Other | 1 |
| Formulation | Single-ingredient product | 39 |
| Registration holder | Dr ReddyÆs Laboratories (Pty) Ltd | 6 |
| Registration holder | Adcock Ingram Limited | 6 |
| Registration holder | Activo Health (Pty) Ltd | 4 |
| Registration holder | Equity Pharmaceutical (Pty) Ltd | 3 |
| Registration holder | Dezzo Trading 392 (Pty) Ltd | 3 |
| Registration holder | Other items: 9 | 15 |

Source: SAHPRA registration data (medapps export, with the Medicine Price Registry where noted) as used in this report, counted over 39 current registrations. The programme recounts this table whenever the registration data change. Accessed 2026-12-25.

<!-- review:end za-lf-20261225-omeprazole-1 -->

## Safety Considerations

**Contraindications and warnings in the knowledge graph** (these come from knowledge-graph drug-disease edges, not label text, and need checking against the SAHPRA-approved Professional Information):
- Liver failure and liver disease
- Gallbladder disease
- Congestive heart failure
- Osteoporosis, postmenopausal osteoporosis and bone fracture
- Chronic atrophic gastritis

**Drug interactions:** 100 interactions were identified; the first 20 are reviewed here.
- **Major:** acalabrutinib, atazanavir
- **Moderate:** abametapir (topical), hydrochlorothiazide, alprazolam, amphotericin B (including lipid, cholesteryl sulfate and liposomal forms), amikacin, amphetamine, anagrelide, fenofibrate, apalutamide, armodafinil, atorvastatin
- **Minor:** lidocaine, nifedipine, ambrisentan, acetylsalicylic acid

**Other signals from the literature:**
- Animal data suggest acid blockade may promote gastric carcinogenesis in the presence of duodenogastric reflux. This is directly relevant to the top prediction.
- Reports describe nephrotoxicity (acute interstitial nephritis and chronic kidney disease) and a case of rhabdomyolysis.
- A 2025 real-world pharmacovigilance analysis reassesses omeprazole's adverse-event profile.

Please refer to the SAHPRA-approved Professional Information (PI) for full safety information. Report adverse drug reactions to SAHPRA.

## Conclusion and Next Steps

**Decision: Hold for duodenogastric reflux (Research Question); Proceed with Guardrails for gastrojejunal (marginal) ulcer**

**Rationale:**
- This is a research question, not an actionable repurposing candidate.
- Gastrojejunal ulcer is acid-mediated, so PPI use is mechanistically plausible, and several Phase 4 trials are testing PPIs after bariatric surgery (L2). Those trials mainly compare formulations, doses or comparators rather than placebo-controlled omeprazole efficacy.
- Duodenal obstruction, peptic ulcer perforation, glucagon secretion abnormality and the two mastocytosis entries have indirect or no supporting evidence, and all stay on Hold.

**To proceed, the following is needed:**
- The SAHPRA Professional Information, including approved indications, warnings and contraindications. This is a blocking gap for safety screening.
- Detailed mechanism of action data from DrugBank.
- Results from NCT05799105 and NCT00557349, and a placebo-controlled or well-designed comparative trial of omeprazole for marginal ulcer prevention or treatment.
- For duodenogastric reflux, a controlled human study with bile-reflux endpoints and a long-term safety assessment (gastric mucosal and carcinogenesis risk).
- A review of the knowledge-graph contraindications (hepatic disease, osteoporosis and fracture risk, atrophic gastritis) and key interactions (atazanavir, acalabrutinib) against the label.
- Confirmation of Essential Medicines List status and of formulations suitable for post-bariatric patients (for example, capsule opening).

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against SAHPRA registration data (the SAHPRA medicine register export). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Omeprazole has 3 valid SAHPRA registrations, all single-ingredient oral products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [SAHPRA medicine register (medapps export)](https://medapps.sahpra.org.za:6006/DateSearch/ExportData); [SAHPRA](https://www.sahpra.org.za/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-12-25 | Registration facts for South Africa (counted over 39 current registrations) | Added a sourced section | [SAHPRA registered health products (medapps export)](https://www.sahpra.org.za/registered-health-products/) |
| 2026-12-25 | Registered clinical trials in South Africa: 6 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

