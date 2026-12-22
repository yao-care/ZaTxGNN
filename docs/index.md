---
layout: default
title: Drug Repurposing Reports
nav_order: 1
description: "AI-powered drug repurposing predictions for 414 South African Health Products Regulatory Authority (SAHPRA) approved drugs. TxGNN model identifies potential new therapeutic uses with evidence-based validation."
last_modified_at: 2026-11-05
permalink: /
---

# Drug Repurposing: From AI to Evidence

**ZaTxGNN** uses the Harvard TxGNN model to predict drug repurposing candidates for **{{ site.data.drug_stats.total_drugs }}** SAHPRA-approved drugs, identifying potential new therapeutic uses.

[Browse Drug Reports](/drugs/){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }
[Learn Methodology](/methodology/){: .btn .fs-5 .mb-4 .mb-md-0 }

---

<!-- local-home:start（母目錄 .claude/gen_local_home_20261029.py 產生，勿手改）-->
## South Africa: what this site covers

This site publishes reports for **{{ site.data.drug_stats.total_drugs }}** medicines listed in the [Medicine Price Registry](https://medicineprices.org.za/) (South Africa); registration status comes from [SAHPRA](https://www.sahpra.org.za/) data.

### South Africa medicine data

| Item | Detail |
|------|--------|
| Drug list | Medicine Price Registry, retrieved through the search API at <https://medicineprices.org.za/api/v2/search> |
| Registration status | SAHPRA medapps export by registration date: `https://medapps.sahpra.org.za:6006/DateSearch/ExportData` |
| Publisher | South African Health Products Regulatory Authority (SAHPRA) for registration status |
| Update | The SAHPRA export is downloaded again every Monday by an automated workflow; registration status in drug reports (Registered / Canceled / Old Medicine) is updated from the new file |

Details: [Data Sources]({{ '/sources/' | relative_url }}).

{% assign za = site.data.sahpra_registrations %}
### SAHPRA registration status in these reports

Registration status comes from the [SAHPRA](https://www.sahpra.org.za/) medapps export, downloaded again every Monday. The table counts the medicines on this site by the status of the SAHPRA registrations listed in each report.

| Registrations listed in the report | Medicines |
|---|---|
| All valid | {{ za.medicines.all_valid }} |
| Some cancelled or no longer current | {{ za.medicines.some_cancelled }} |
| All cancelled or no longer current | {{ za.medicines.all_cancelled }} |
| Only part of the list held in the data | {{ za.medicines.partial_list }} |
{% if za.medicines.none_listed > 0 %}| No SAHPRA registration found in the data | {{ za.medicines.none_listed }} |
{% endif %}
The {{ za.complete_reports }} reports with a complete list name {{ za.registrations.listed }} SAHPRA registration numbers, {{ za.registrations.valid }} of them valid{% if za.registrations.valid_not_confirmed_by_sahpra > 0 %} ({{ za.registrations.valid_not_confirmed_by_sahpra }} of the valid ones appear only in the Medicine Price Registry, and their status is not confirmed by SAHPRA){% endif %}.

### Medicines with the most SAHPRA registrations listed

| Medicine | Registrations listed | Valid | Evidence level |
|---|---|---|---|
{% for d in za.most_registrations %}| [{{ d.title }}]({{ d.url }}) | {{ d.listed }} | {{ d.valid }} | {{ d.level }} |
{% endfor %}

Reports by evidence level:

| Evidence level | Reports | Share |
|---|---|---|
| L1 | {{ site.data.drug_stats.level_counts.L1 }} | {{ site.data.drug_stats.level_counts.L1 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L2 | {{ site.data.drug_stats.level_counts.L2 }} | {{ site.data.drug_stats.level_counts.L2 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L3 | {{ site.data.drug_stats.level_counts.L3 }} | {{ site.data.drug_stats.level_counts.L3 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L4 | {{ site.data.drug_stats.level_counts.L4 }} | {{ site.data.drug_stats.level_counts.L4 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L5 | {{ site.data.drug_stats.level_counts.L5 }} | {{ site.data.drug_stats.level_counts.L5 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
{% assign na = site.data.drug_stats.total_drugs | minus: site.data.drug_stats.level_counts.L1 | minus: site.data.drug_stats.level_counts.L2 | minus: site.data.drug_stats.level_counts.L3 | minus: site.data.drug_stats.level_counts.L4 | minus: site.data.drug_stats.level_counts.L5 %}{% if na > 0 %}| N/A | {{ na }} | {{ na | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |{% endif %}

18 predicted drug–disease pairs on this site appear on no other of the 30 TxGNN sites.

### Highest evidence levels on this site

| Medicine | Evidence level | SAHPRA registrations listed |
|---|---|---|
| [Clomipramine](/drugs/clomipramine/) | L1 | {{ za.by_drug["clomipramine"] }} |
| [Potassium](/drugs/potassium/) | L1 | {{ za.by_drug["potassium"] }} |
| [Tacrolimus](/drugs/tacrolimus/) | L1 | {{ za.by_drug["tacrolimus"] }} |
| [Bupropion](/drugs/bupropion/) | L2 | {{ za.by_drug["bupropion"] }} |
| [Mycophenolate Mofetil](/drugs/mycophenolate-mofetil/) | L2 | {{ za.by_drug["mycophenolate-mofetil"] }} |
| [Candesartan](/drugs/candesartan/) | L2 | {{ za.by_drug["candesartan"] }} |
| [Hydrocortisone](/drugs/hydrocortisone/) | L2 | {{ za.by_drug["hydrocortisone"] }} |
| [Hydrocortisone Acetate](/drugs/hydrocortisone-acetate/) | L2 | {{ za.by_drug["hydrocortisone-acetate"] }} |
| [Prednisolone](/drugs/prednisolone/) | L2 | {{ za.by_drug["prednisolone"] }} |
| [Prednisone](/drugs/prednisone/) | L2 | {{ za.by_drug["prednisone"] }} |

### Medicines covered only by this site among the 30 TxGNN sites

| Medicine | Evidence level | SAHPRA registrations listed |
|---|---|---|
| [Omega-3 Fatty Acids](/drugs/omega-3-fatty-acids/) | L4 | {{ za.by_drug["omega-3-fatty-acids"] }} |
| [Cupric Chloride Dihydrate](/drugs/cupric-chloride-dihydrate/) | L5 | {{ za.by_drug["cupric-chloride-dihydrate"] }} |
| [Bismuth Subcarbonate](/drugs/bismuth-subcarbonate/) | L5 | {{ za.by_drug["bismuth-subcarbonate"] }} |
| [Dextropropoxyphene](/drugs/dextropropoxyphene/) | L5 | {{ za.by_drug["dextropropoxyphene"] }} |
| [Bismuth Subgallate](/drugs/bismuth-subgallate/) | N/A | {{ za.by_drug["bismuth-subgallate"] }} |
| [Magnesium Acetate](/drugs/magnesium-acetate/) | N/A | {{ za.by_drug["magnesium-acetate"] }} |
| [Methylprednisolone Aceponate](/drugs/methylprednisolone-aceponate/) | N/A | {{ za.by_drug["methylprednisolone-aceponate"] }} |
| [Phosphoric Acid](/drugs/phosphoric-acid/) | N/A | {{ za.by_drug["phosphoric-acid"] }} |

<!-- local-home:end -->

## Drug Search

Enter a **drug name** or **disease name** to find repurposing predictions. Supports generic names, brand names, and disease keywords.

<style>
.drug-lookup-container { margin: 1.5rem 0; }
.lookup-search-box { display: flex; gap: 0.5rem; margin-bottom: 1rem; }
.lookup-input-wrapper { flex: 1; position: relative; }
#lookup-input { width: 100%; padding: 0.75rem 2.5rem 0.75rem 1rem; border: 2px solid #ddd; border-radius: 8px; font-size: 1rem; }
#lookup-input:focus { outline: none; border-color: #1976D2; }
.lookup-clear-btn { position: absolute; right: 0.75rem; top: 50%; transform: translateY(-50%); background: none; border: none; cursor: pointer; color: #999; font-size: 1.2rem; }
.lookup-search-btn { padding: 0.75rem 1.5rem; background: #1976D2; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
.lookup-search-btn:hover { background: #1565C0; }
.lookup-filters { display: flex; gap: 1rem; align-items: center; flex-wrap: wrap; margin-bottom: 1rem; }
.filter-label { font-weight: 600; color: #666; }
.lookup-filters label { display: flex; align-items: center; gap: 0.25rem; cursor: pointer; }
.lookup-results { margin-top: 1rem; }
</style>

<div class="drug-lookup-container">
  <div class="lookup-search-box">
    <div class="lookup-input-wrapper">
      <input type="text" id="lookup-input" placeholder="Enter drug name or disease name..." autocomplete="off">
      <button id="lookup-clear" class="lookup-clear-btn" style="display: none;">✕</button>
    </div>
    <button id="lookup-search" class="lookup-search-btn">Search</button>
  </div>
  <div class="lookup-filters">
    <span class="filter-label">Evidence Level:</span>
    <label><input type="checkbox" class="level-filter" value="L1" checked> L1</label>
    <label><input type="checkbox" class="level-filter" value="L2" checked> L2</label>
    <label><input type="checkbox" class="level-filter" value="L3" checked> L3</label>
    <label><input type="checkbox" class="level-filter" value="L4" checked> L4</label>
    <label><input type="checkbox" class="level-filter" value="L5" checked> L5</label>
  </div>
  <div id="lookup-results" class="lookup-results"></div>
</div>

<script src="https://cdn.jsdelivr.net/npm/fuse.js@7.0.0/dist/fuse.min.js" integrity="sha384-PCSoOZTpbkikBEtd/+uV3WNdc676i9KUf01KOA8CnJotvlx8rRrETbDuwdjqTYvt" crossorigin="anonymous"></script>
<script>
  window.ZATXGNN_CONFIG = {
    searchIndexUrl: '{{ "/data/search-index.json" | relative_url }}',
    drugsBaseUrl: '{{ "/drugs/" | relative_url }}'
  };
</script>
<script src="{{ '/assets/js/drug-lookup.js' | relative_url }}"></script>

<!-- home-lists:start（母目錄 .claude/gen_home_lists_20261214.py 產生，勿手改；清單內容由 docs/_data/local_facts.json 經 Liquid 帶入，資料檔重算後自動更新）-->
### Medicines with the most SAHPRA registrations in these data

| Medicine | Valid registrations | Evidence level |
|---|---|---|
{% for d in site.data.local_facts.top_licensed %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.lv }} of {{ d.lt }} | {{ d.l }} |
{% endfor %}
{% if site.data.local_facts.no_current.size > 0 %}
### Medicines with no current SAHPRA registration

These medicines appear in these data, but none of their registrations is current: each was cancelled by SAHPRA, or is not on the SAHPRA register and is discontinued in or absent from the Medicine Price Registry.

| Medicine | Registrations in these data | Evidence level |
|---|---|---|
{% for d in site.data.local_facts.no_current %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.lt }} | {{ d.l }} |
{% endfor %}{% if site.data.local_facts.no_current_more > 0 %}
…and {{ site.data.local_facts.no_current_more }} more.
{% endif %}{% endif %}
{% if site.data.local_facts.recent_licence_reviews.size > 0 %}
### Latest corrections in the review logs

Facts on a report page that were checked against the SAHPRA register and corrected; each page lists its corrections in its Review Log.

| Medicine | Corrected on |
|---|---|
{% for d in site.data.local_facts.recent_licence_reviews limit: 8 %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.d }} |
{% endfor %}{% endif %}
<!-- home-lists:end -->

## More about this site

How the predictions are made is on [Methodology]({{ '/methodology/' | relative_url }}); the data behind them on [Data Sources]({{ '/sources/' | relative_url }}); the FHIR R4 API and open data files on [Downloads]({{ '/downloads/' | relative_url }}); the developer and contact details on [About]({{ '/about/' | relative_url }}).

<div style="background: #fff3cd; padding: 1rem; border-left: 4px solid #ffc107; border-radius: 4px; margin: 1rem 0;">
<strong>Disclaimer</strong><br>
This report is for <strong>research purposes only</strong> and does not constitute medical advice. Drug use should follow physician guidance. Any drug repurposing decisions require complete clinical validation and regulatory review.
<br><br>
<small>Last updated: {{ page.last_modified_at | date: "%Y-%m-%d" }} | Maintainer: 藥提醒科技有限公司 (yao.care)</small>
</div>
