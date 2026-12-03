# TxGNN 國際化 SOP - 從初始化包建立地區藥品老藥新用預測系統

## 目標

將此初始化包轉換為您國家的藥品老藥新用預測系統。

**使用方式**：
1. 解壓縮 TxGNN_init.zip
2. 閱讀本文件，按照階段化流程執行
3. 將 `.template` 檔案改名並填入當地資訊
4. 執行預測流程

---

## 一、元件分類總覽

### 1.1 通用元件（直接使用，約 60-70%）

| 類別 | 檔案 | 說明 |
|------|------|------|
| **TxGNN 知識圖譜** | `data/node.csv`, `data/kg.csv` | 知識圖譜基礎資料（需下載） |
| **詞彙表提取** | `scripts/prepare_external_data.py` | 從 TxGNN 提取 DrugBank/疾病詞彙 |
| **藥名正規化** | `src/txgnn/mapping/normalizer.py` | 通用藥名標準化 |
| **DrugBank 映射** | `src/txgnn/mapping/drugbank_mapper.py` | 成分 → DrugBank ID |
| **KG 預測** | `src/txgnn/predict/repurposing.py` | 知識圖譜方法 |
| **DL 預測** | `src/txgnn/predict/txgnn_model.py` | 深度學習方法 |
| **通用收集器** | `collectors/clinicaltrials.py`, `pubmed.py`, `drugbank.py`, `ictrp.py` | 全球資料來源 |
| **收集器基類** | `src/txgnn/collectors/base.py` | 收集器介面 |

### 1.2 需在地化元件（約 30-40%）

| 類別 | 模板檔案 | 需修改內容 |
|------|----------|------------|
| **專案設定** | `pyproject.toml.template` | 專案名稱 |
| **欄位映射** | `config/fields.yaml.template` | 藥監局資料欄位對應 |
| **資料載入** | `src/txgnn/data/loader.py.template` | 載入邏輯 |
| **疾病映射** | `src/txgnn/mapping/disease_mapper.py.template` | DISEASE_DICT（當地語言→英文） |
| **資料處理** | `scripts/process_fda_data.py.template` | ZIP/JSON 解析 |
| **預測腳本** | `scripts/run_kg_prediction.py.template` | 微調欄位名稱 |
| **FHIR 生成** | `scripts/generate_fhir_resources.py.template` | URL 和管轄區域 |
| **新聞同義詞** | `data/news/synonyms.json.template` | 疾病/藥物同義詞 |
| **網站設定** | `docs/_config.yml.template` | 標題、URL |
| **SMART App** | `docs/smart/launch.html.template` | Client ID |
| **CI/CD** | `.github/workflows/pages.yml.template` | 部署設定 |

---

## 二、階段化實施流程

### Phase 0：專案初始化

**目標**：設定專案基礎

#### 步驟：

1. **重新命名專案**
   ```bash
   # 建議命名：{Country}TxGNN
   # 例：JpTxGNN, KrTxGNN, ThTxGNN
   mv TxGNN_init {Country}TxGNN
   cd {Country}TxGNN
   ```

2. **設定 pyproject.toml**
   ```bash
   mv pyproject.toml.template pyproject.toml
   # 編輯 pyproject.toml，修改 name 和 description
   ```

3. **下載 TxGNN 資料**
   ```bash
   mkdir -p data
   curl -L -o data/node.csv "https://dataverse.harvard.edu/api/access/datafile/7144482"
   curl -L -o data/kg.csv "https://dataverse.harvard.edu/api/access/datafile/7144484"
   ```

4. **安裝依賴**
   ```bash
   uv sync
   ```

**品質檢查點**：
- [ ] 專案已重新命名
- [ ] `pyproject.toml` 已修改
- [ ] `uv sync` 執行成功
- [ ] TxGNN 資料下載完成（node.csv ~15MB, kg.csv ~500MB）

---

### Phase 1：FDA 資料整合

**目標**：整合當地藥監局資料

#### 1.1 調查資料來源

常見藥監局資料來源：

| 國家 | 藥監局 | 資料來源 |
|------|--------|----------|
| 日本 | PMDA | https://www.pmda.go.jp/ |
| 韓國 | MFDS | https://nedrug.mfds.go.kr/ |
| 泰國 | Thai FDA | https://www.fda.moph.go.th/ |

**產出**：記錄資料來源 URL、格式、欄位說明

#### 1.2 建立欄位映射設定

```bash
mv config/fields.yaml.template config/fields.yaml
# 編輯 fields.yaml，填入欄位對應
```

**fields.yaml 範例（日本 PMDA）**：
```yaml
country_code: JP
language: ja
regulatory_agency: PMDA

field_mapping:
  license_id: "承認番号"
  brand_name_local: "販売名"
  brand_name_en: "一般名"
  ingredients: "有効成分"
  indication: "効能・効果"
  dosage_form: "剤形"
  status: "承認状況"

withdrawn_statuses:
  - "取消"
  - "回収"
```

#### 1.3 實作資料載入器

```bash
mv src/txgnn/data/loader.py.template src/txgnn/data/loader.py
# 編輯 loader.py，實作載入邏輯
```

#### 1.4 實作資料處理腳本

```bash
mv scripts/process_fda_data.py.template scripts/process_fda_data.py
# 編輯並執行
uv run python scripts/process_fda_data.py
```

**品質檢查點**：
- [ ] `config/fields.yaml` 建立完成
- [ ] `loader.py` 能正確載入資料
- [ ] `process_fda_data.py` 執行成功
- [ ] `data/raw/{country}_fda_drugs.json` 產生

---

### Phase 2：疾病映射

**目標**：建立當地語言 → 英文疾病對照

#### 2.1 建立 DISEASE_DICT

```bash
mv src/txgnn/mapping/disease_mapper.py.template src/txgnn/mapping/disease_mapper.py
# 編輯 disease_mapper.py，填入 DISEASE_DICT
```

**目標數量**：150-200 個疾病詞條

**分類建議**：

| 分類 | 建議數量 |
|------|----------|
| 心血管系統 | 15-20 |
| 呼吸系統 | 10-15 |
| 消化系統 | 15-20 |
| 神經系統 | 10-15 |
| 精神疾病 | 8-12 |
| 內分泌系統 | 10-15 |
| 肌肉骨骼 | 10-15 |
| 皮膚疾病 | 10-15 |
| 泌尿系統 | 8-12 |
| 眼科 | 5-8 |
| 耳鼻喉 | 5-8 |
| 感染症 | 10-15 |
| 過敏 | 5-8 |
| 婦科 | 8-12 |
| 腫瘤/癌症 | 10-15 |
| 一般症狀 | 15-20 |

#### 2.2 建立新聞同義詞

```bash
mv data/news/synonyms.json.template data/news/synonyms.json
# 編輯 synonyms.json，填入當地語言同義詞
```

**品質檢查點**：
- [ ] DISEASE_DICT 有 150+ 詞條
- [ ] 涵蓋所有主要疾病分類
- [ ] `synonyms.json` 建立完成

---

### Phase 3：KG 預測流程

**目標**：執行知識圖譜預測

#### 執行步驟：

```bash
# 1. 準備詞彙表
uv run python scripts/prepare_external_data.py

# 2. 設定預測腳本
mv scripts/run_kg_prediction.py.template scripts/run_kg_prediction.py
# 編輯並執行

# 3. 執行預測
uv run python scripts/run_kg_prediction.py
```

#### 預期產出：

| 檔案 | 預期內容 |
|------|----------|
| `data/external/drugbank_vocab.csv` | ~7,958 個藥物 |
| `data/external/disease_vocab.csv` | ~17,081 個疾病 |
| `data/external/drug_disease_relations.csv` | ~80,127 個關係 |
| `data/processed/repurposing_candidates.csv` | 視藥品數量而定 |

**品質檢查點**：
- [ ] 詞彙表正確產生
- [ ] `repurposing_candidates.csv` 產生
- [ ] DrugBank 映射率 > 30%
- [ ] 疾病映射率 > 20%

---

### Phase 4：網站與 FHIR

**目標**：部署文件網站與 FHIR API

#### 4.1 Jekyll 設定

```bash
mv docs/_config.yml.template docs/_config.yml
# 編輯 _config.yml，修改標題、URL、語言
```

#### 4.2 FHIR 資源設定

```bash
mv scripts/generate_fhir_resources.py.template scripts/generate_fhir_resources.py
# 編輯 BASE_URL 和 JURISDICTION
uv run python scripts/generate_fhir_resources.py
```

#### 4.3 SMART App 設定

```bash
mv docs/smart/launch.html.template docs/smart/launch.html
# 編輯 CLIENT_ID
```

#### 4.4 本地測試

```bash
cd docs
bundle install
bundle exec jekyll serve
# 訪問 http://localhost:4000
```

**品質檢查點**：
- [ ] Jekyll 本地建置成功
- [ ] `/fhir/metadata` 可存取
- [ ] FHIR 資源正確產生

---

### Phase 5：證據收集

**目標**：設定證據收集器

#### 5.1 建立當地 FDA 收集器

建立 `src/txgnn/collectors/{country}fda.py`：

```python
from .base import BaseCollector, CollectorResult

class {Country}FDACollector(BaseCollector):
    source_name = "{country}fda"

    def search(self, drug: str, disease: str | None = None) -> CollectorResult:
        # 實作搜尋邏輯
        pass
```

#### 5.2 區域臨床試驗註冊

ICTRP 涵蓋的區域註冊：
- 日本：JPRN (UMIN-CTR, JapicCTI)
- 韓國：CRIS
- 泰國：TCTR

**品質檢查點**：
- [ ] 當地 FDA 收集器建立
- [ ] ClinicalTrials.gov 收集器正常
- [ ] PubMed 收集器正常

---

### Phase 6：新聞監測

**目標**：設定健康新聞監測

#### 6.1 設定關鍵字模式

建立 `scripts/generate_news_keywords.py`，參考 TwTxGNN 版本。

#### 6.2 新增當地新聞來源

建立 `scripts/fetchers/{country}_news.py`

**品質檢查點**：
- [ ] `keywords.json` 產生
- [ ] 新聞爬蟲正常運作

---

### Phase 7：驗證與部署

**目標**：端對端驗證並部署

#### 7.1 設定 GitHub Actions

```bash
mv .github/workflows/pages.yml.template .github/workflows/pages.yml
# 編輯部署設定
```

#### 7.2 完整流程測試

```bash
uv run python scripts/process_fda_data.py
uv run python scripts/prepare_external_data.py
uv run python scripts/run_kg_prediction.py
uv run python scripts/generate_fhir_resources.py
```

#### 7.3 品質指標

| 指標 | 台灣參考值 | 目標 |
|------|-----------|------|
| FDA 藥品總數 | 71,552 | 記錄 |
| 有效藥品比例 | 33% | > 20% |
| DrugBank 映射率 | 73.87% | > 50% |
| 疾病映射率 | 44.85% | > 30% |
| 預測候選數 | 142,328 | 記錄 |

**品質檢查點**：
- [ ] 端對端流程通過
- [ ] GitHub Pages 部署成功
- [ ] SMART App 可從 SMART Launcher 啟動

---

## 三、關鍵檔案詳解

### 3.1 `config/fields.yaml`

欄位映射設定檔，定義藥監局資料欄位與標準欄位的對應關係。

### 3.2 `src/txgnn/data/loader.py`

資料載入器，根據 `fields.yaml` 載入並過濾藥品資料。

### 3.3 `src/txgnn/mapping/disease_mapper.py`

疾病映射模組，包含 `DISEASE_DICT`（當地語言→英文對照表）。

### 3.4 `scripts/process_fda_data.py`

資料處理腳本，將原始資料轉換為標準 JSON 格式。

---

## 四、GitHub Actions 設定

### 需設定的 Workflow：

| Workflow | 功能 | 需修改 |
|----------|------|--------|
| `pages.yml` | Jekyll 部署 | URL |
| `link-check.yml` | 連結檢查 | 無 |
| `check-new-evidence.yml` | 證據檢查 | 無 |

### 需設定的 Secrets：

| Secret | 用途 |
|--------|------|
| `GITHUB_TOKEN` | 自動提供 |
| `NCBI_API_KEY` | PubMed API（可選，提高速率限制） |

---

## 五、驗證清單

### 總體完成檢查

- [ ] Phase 0：專案初始化完成
- [ ] Phase 1：FDA 資料整合完成
- [ ] Phase 2：疾病映射完成
- [ ] Phase 3：KG 預測完成
- [ ] Phase 4：網站與 FHIR 完成
- [ ] Phase 5：證據收集完成
- [ ] Phase 6：新聞監測完成
- [ ] Phase 7：驗證與部署完成

### YMYL 檢查（醫療內容必檢）

- [ ] 免責聲明：「僅供研究參考，不構成醫療建議」
- [ ] 預測結果標註：「需經臨床驗證」
- [ ] 資料來源標註完整

---

## 六、附錄：區域特殊考量

### 日本 (PMDA)
- 資料格式：可能有 Shift-JIS 編碼
- 藥名：漢字/平假名/片假名混用
- 臨床試驗：JPRN (UMIN-CTR, JapicCTI, JMACCT)

### 韓國 (MFDS)
- 資料格式：UTF-8
- 藥名：韓文 + 英文音譯
- 臨床試驗：CRIS

### 泰國 (Thai FDA)
- 資料格式：UTF-8
- 藥名：泰文 + 英文
- 臨床試驗：TCTR

### 常見挑戰

1. **成分名稱變異**：同一藥物可能有不同鹽類形式
2. **品牌名映射**：當地品牌名需對應到國際名稱
3. **適應症文字解析**：不同語言的標點符號慣例不同
4. **日期格式**：各地區日期格式不同
5. **狀態碼**：有效/註銷的術語不同

---

## 常用命令

```bash
# 安裝依賴
uv sync

# 處理 FDA 資料
uv run python scripts/process_fda_data.py

# 準備詞彙表資料
uv run python scripts/prepare_external_data.py

# 執行知識圖譜預測
uv run python scripts/run_kg_prediction.py

# 生成 FHIR 資源
uv run python scripts/generate_fhir_resources.py

# 本地測試網站
cd docs && bundle exec jekyll serve

# 執行測試
uv run pytest tests/ -v
```

---

## 注意事項

- 本專案結果僅供研究參考，不構成醫療建議
- 老藥新用候選需經過臨床驗證才能應用
- 所有網站頁面需包含 YMYL 免責聲明

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」「藥物頁許可證表與張數」兩節；
做法同 UsTxGNN，見 UsTxGNN/CLAUDE.md 同名一節）。規則與程式都在本 repo；頁面文字用英文，依據是SAHPRA 註冊（medapps 匯出；MPR 價格登錄補的有效註冊加註「status not confirmed by SAHPRA」）。本站的在地設定集中在 `src/zatxgnn/regulatory/site.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、每頁查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/zatxgnn/regulatory/page_format.py`（規則在 site.py 的 HEADER_RULE） | 頁首＝Quick Overview「Evidence Level」格的**第一個**等級（主預測）。2026-11-12 實測 354 頁有總覽等級，全部符合；整格取最高會有 5 頁不同 |
| 撤回預測 | `src/zatxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `scripts/sync_license_pages.py`、`snapshots/za_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/zatxgnn/regulatory/licenses.py` | 程式產生的表前後有 `<!-- licenses:begin/end -->` 標記；快照存程式表列、總數、本藥號碼、事實層；gate 依快照驗程式區塊、號碼歸屬、狀態列與張數列 |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依成分重建刪句後（`scripts/license_rebuild_run.py` 有的話會自動跑）或依 git 前後版本，把正文刪改轉成 correct 紀錄 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證；證據包沒有適應症文字的頁不比對，程式照實回報 |
| gate | `scripts/check_seo_docs.py` 第 17–20 項 | 紀錄都已套用、許可證＝快照、頁首＝本站規則算出的等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、license_rebuild_run.py、每週排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（排程與重建會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 依成分重建後直接刪掉的矛盾子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 395 筆紀錄（304 頁；其中 0 筆因報告在 11 月經 AI 重產、原句已不在頁面，標 resolved_by_regeneration）。
`scripts/sync_notes_to_docs.py` 依 notes 重寫整頁時，會重套紀錄（有程式許可證表的站也保留舊頁的程式區塊），notes 裡的舊錯句會被紀錄再更正一次。
2026-11-12 正文張數對事實層再掃一次：calcipotriol（只有 2 個產品）、fenofibrate（唯一註冊可能是複方）、citalopram（4 個產品）、pseudoephedrine（19 張）、donepezil_hydrochloride（目前零註冊）跟 SAHPRA 事實層相反，以 `za-lic-20261112-*` 刪掉矛盾子句。

## 新資料查不到的註冊號（2026-11-17）

2026-11-17 每週排程：證據包 12,918 張註冊號，SAHPRA medapps 匯出（21,435 筆）只涵蓋 93.4%，「新資料查不到」847 張（摘要只列前 300；本站 COVER_MIN 較寬，沒開 issue）。
用戶要求確認實際狀態，逐號比對 Release data-20261116-101839 裡 GitHub Actions 下載的匯出（data/raw/sahpra_status.json；medapps 在 6006 埠，雲端代理不支援，雲端 session 無法重新下載）：
- 847 張裡 844 張是只在 MPR 價格登錄有、頁面本來就標「status not confirmed by SAHPRA」的號碼，3 張是 SAHPRA 以前匯出的六碼寫法（590209 等）。
- 56 張其實是 SAHPRA 匯出上的註冊、只差號碼寫法（`scripts/rebuild_licenses_by_ingredient.py` 新增 R7、R8，每週更新與依成分重建共用；只在原有 R1–R6 對不到時才試，
  只認品牌字整字出現在 SAHPRA 產品名、SAHPRA 只有一個號碼的數字段相同）：
  R7 字首字母漏打或打錯 53 張（例 38/2.2/0565＝A38/2.2/0565 PHARMA-Q MIDAZOLAM、A48/1.2/0910＝48/1.2/0910 ILLOVEX XR、Z/3.1/0153＝W/3.1/153 NAPFLAM、
  REG NO. G/5.7/80＝G/5.7/80 ASIC）；R8 六碼連寫 3 張（590209＝59/8.2/0209 PIXULANT 5、590463＝59/21.1/0463 BLASILIN、590984＝59/2.9/0984 SEDMEDEX RTU 100 ml）。
  其中 49 張 Registered（狀態不變，拿掉「not confirmed」、號碼改 SAHPRA 寫法）、7 張 SAHPRA 是 Canceled，頁面原本寫成有效：VOMIZ INJECTION A39/5.10/0581、
  ESTALIS SEQUI PLUS 50/140、50/250（A40/21.8.2/0112、0113）、ILOSONE 250 P（B/20.1.1/168）、COXEP 100／200 mg（47/3.1/0690、0691）、MEGAPYN TABLETS（X/2.8/240）。
  同一個證據包本來就有 SAHPRA 號碼的，merge_records 合併（60 筆）。`scripts/license_adapter.py` 的 record_id 改成對所有 SAHPRA 匯出沒有的號碼套寫法統一（原本只對 status_unconfirmed）。
- ESTALIS SEQUI PLUS 50/140 在 MPR 成分欄錯植 paracetamol、pseudoephedrine，對回 SAHPRA（成分 estradiol＋norethisterone）後從 acetaminophen、paracetamol、
  pseudoephedrine（含 _hcl、_hydrochloride）5 個證據包移到 excluded_records（重建時「SAHPRA 成分全文不含本藥」會自動剔除）。
- 其餘 791 張當時判斷不了，維持原狀態（Valid, status not confirmed by SAHPRA）；同日人工查證結果見下一節（「匯出依註冊日期篩選漏收」的假設後來證明不成立）。
- 頁面：34 頁概覽狀態列／張數列與許可證表由排程程式同步（張數多半因合併與 Estalis 剔除而減少）；正文沒有跟新事實矛盾的句子，沒有新查核紀錄。
  celecoxib、pseudoephedrine 的 11-05 查核框寫「as of 2026-11-05」的張數，是當時的數字，不改。

## 只在 MPR 有的 791 張查證（2026-11-17）

用戶要求自己查證上節 791 列（788 個號碼，人工查核清單 txgnn/.claude/manual_license_lookup_20261117/）。來源：
- SAHPRA medapps 首頁的伺服器端產品表（POST https://medapps.sahpra.org.za:6006/Home/getData，`.github/workflows/medapps-lookup.yml` 取得，2026-11-17）全部 21,439 筆
  （Registered 14,386、Canceled 5,162、Old Medicine 1,817、Registrered 74），跟每週排程用的匯出是同一批；全部列都有 reg_date，所以「匯出依註冊日期篩選漏收」不成立。
  Canceled 列的到期日幾乎都在 2020 年以後：medapps 只收新系統時期（約 2020 年起）的撤銷，更早撤銷的註冊整筆不在。
- 衛生部 MPR（Database of Medicine Prices）現行一期 2026-10-01（https://www.health.gov.za/nhi-pee/ 上的 Database_Of_Medicine_Prices_1_October_2026.xlsx，
  13,734 個產品列、10,731 個註冊號；另比對 2026-04-30 那期）。本站 MPR 紀錄原本取自 medicineprices.org.za API（data/raw/mpr_medicines.json 2026-03、
  mpr_by_ingredient 快取 2026-11-05），788 個號碼全部仍在 2026-10-01 那期（號碼與 NAPPI 都對得上）。MPR 有 Status 欄（Discontinued 1,228 列等）。
結果：
- (c) SAHPRA 有同一品項、只差號碼寫法 7 張（全部 Registered）：`scripts/rebuild_licenses_by_ingredient.py` 加 R9（藥理分類段點號位置：43/7.13/0939＝43/7.1.3/0939 MIXANVAL 10/5、
  51/20.1.1/0109＝51/20.11/0109 FUROCSEM 500、55/7.1.3/0356＝55/7.13/0356 ENPRESIL 20、56/10.2.2/0911＝56/10.22/0911 MONTEFLO 4 mg）與 R10（SAHPRA 自己寫六碼：
  56/7.1.3/0003＝560003 DIPTATRIS、55/7.1.3/0670＝550670 TESDYN 80/5、55/18.5/0863＝550863 NITROFURANTOIN 100 PHARMC）；條件同 R7、R8（品牌字整字出現、SAHPRA 只有一個號碼相符）。
  同證據包本來就有 SAHPRA 號碼的合併（19 筆）。
- (a) SAHPRA 沒有、現行 MPR 該號每一列都是 Discontinued 270 張（例 Zerit 5 張、Serenace 4 張、Aurorix／Clorix、Requip 0.5–5.0、Berotec、Monopril、Inhibace Y/7.1.3/65、
  Cilest／Tricilest、Tredaptive、Besobrial、Phosphosorb 660、Estracombi TTS）：兩個官方來源都不列為現行，判為非有效。SAHPRA 與 MPR 都完全不列的號碼 0 張。
  `scripts/license_adapter.py`：fetch() 另下載 nhi-pee 頁上日期最新的一期 MPR（少於 MPR_MIN＝8,000 個號碼或下載失敗不判定）；preprocess 對 SAHPRA（含寫法統一）沒有、
  MPR 不列或全部 Discontinued 的號碼標 `license_status: cancelled`＋`mpr_not_current`（第一次發現日）＋`mpr_status`＋`mpr_edition`，status 改
  「Not on SAHPRA register; discontinued in MPR (Database of Medicine Prices, <日期>)」（原值存 `status_before_mpr_not_current`），拿掉 status_unconfirmed；
  MPR 又列為現行或 SAHPRA 查得到就還原。`confirmed_absent()` 讓排程把這些列成「主管機關現行清單確認已不列」。許可證表狀態格寫「Not on SAHPRA register; discontinued in MPR」
  （`scripts/sync_license_pages.py` 的 MPR_LAB），不寫 SAHPRA 撤銷；sync_tables 對有這種紀錄的藥一律重排。全部非有效的頁狀態列＝母目錄 check_drug_page.py 的
  SCOPE_CANCELLED["ZaTxGNN"]「Not marketed (no current registration: N of N cancelled by SAHPRA, or not on the SAHPRA register and discontinued in or absent from the current
  Medicine Price Registry)」（本站 tools/txgnn 同步同一份；母目錄 gen_local_home 首頁表的字樣跟著改）。本機試跑讀已下載的 SAHPRA 匯出：環境變數 ZA_SAHPRA_RAW。
  依成分重建（rebuild_licenses_by_ingredient.py）會把這些號碼重設成 status_unconfirmed，下一次每週排程的 preprocess 會再標回（第一次發現日會變成那天）。
- (b) SAHPRA 沒有、現行 MPR 仍列（沒有 Discontinued）511 張，維持 Valid（status not confirmed by SAHPRA）：MPR 是價格登錄、不是註冊登錄，2026-10-01 那期仍列 2010 年就撤市的
  sibutramine（Reductil 10／15 33/11.3/0025–0026、Ectiva 10／15 0027–0028、Leantil 41/11.3/0180、0153、Ciplatrim 10／15 0312–0313，價格照年度 SEP 調整、生效日 2026-10-01）
  與 dextropropoxyphene（Doloxene、Distalgesic），不能當成仍註冊的證據；但 SAHPRA 只收約 2020 年起的撤銷，「不在 SAHPRA」也不能推定撤銷。sibutramine 8 張照這條規則維持 not confirmed
  （2010-10 政府新聞稿說 Abbott 與 MCC 協商後撤下 Reductil／Ectiva、MCC 要對學名藥採取行動；雲端連不到 sanews.gov.za，沒有取得 MCC／SAHPRA 撤銷註冊的官方文件）。
- 頁面：140 頁概覽狀態列／張數列與許可證表由程式同步（8 頁變成全部非有效：acamprosate、acamprosate_calcium、calcium、calcium_acetate、conjugated_estrogens、ginseng、niacin、norgestimate；
  另 buclizine、metoprolol 原本就全部 SAHPRA 註銷，狀態列跟著換成 SCOPE_CANCELLED 寫法）；正文矛盾 1 句：norgestimate「Both registrations are valid」以 `za-lic-20261106-norgestimate-1` 同 id 重發更正（前版存 history）。

## 官方撤市的人工確認表（2026-11-18）

用戶 2026-11-18 決定：上節 (b) 裡 MPR 仍列、SAHPRA 不列的 sibutramine 與 dextropropoxyphene 產品「加人工確認表、寫成已撤市」。只收找得到官方撤市依據、能對到號碼的：
- sibutramine 4 張：Reductil 10／15（33/11.3/0025、0026）、Ectiva 10／15 mg（33/11.3/0027、0028）。依據 SAnews（GCIS）2010-10-13「Ectiva, Reductil off SA shelves」
  （https://www.sanews.gov.za/south-africa/ectiva-reductil-sa-shelves：Abbott 與 MCC 協商後同意撤出南非市場）；Abbott 公告（bizcommunity 轉載）。
- dextropropoxyphene 4 張：Distalgesic E/2.8/0090、Doloxene Plain B0586 (ACT 101)、Doloxene Co-65 B0584 (ACT 101)、Lentogesic B1334(ACT 101/1965) OM*（證據包在 acetaminophen、paracetamol、
  acetylsalicylic_acid、caffeine、caffeine_anhydrous、dextropropoxyphene）。依據 MCC 2011-05-03 媒體聲明（gov.za「Withdrawal of dextropropoxyphene containing medicines from the South African market」：
  MCC 2011-04-14～15 決議所有含 DPP 藥品撤出南非市場，點名 Distalgesic、Doloxene、Doloxene CO-65、Doxyfene、Lentogesic、Synap Forte，3 個月過渡期）。
- 沒收：Ciplatrim 10／15（41/11.3/0312–0313）、Leantil 10／15 mg（41/11.3/0180、0153）——MCC 2010 只說對學名藥會「take appropriate action」，媒體（news24／Health24 2012–2013，雲端連不到）
  提到 Ciplatrim 暫停上市，但沒找到 MCC／SAHPRA 官方文件，維持 Valid（not confirmed）。SAHPRA 註冊表仍列 Registered 的 Doxyfene E/2.9/97、Synap Forte J/2.8/252 與 Old Medicine 的
  Lentogesic B1334、Zomax B0882 跟 MCC 2011 決議有出入，照 SAHPRA 不改，dextropropoxyphene 頁以 `za-lic-20261118-dextropropoxyphene-1`（annotate）加註 MCC 決議。
- `scripts/license_adapter.py` 的 ZA_WITHDRAWN（每筆附依據網址、日期、摘要）：preprocess 對表內、SAHPRA 匯出（含寫法統一）查不到的號碼標 `license_status: cancelled`＋`za_withdrawn`（第一次標記日）
  ＋`za_withdrawn_basis`，status 改「Withdrawn from the South African market (<年>; MCC, <依據網址>); not on SAHPRA register」（原值存 `status_before_za_withdrawn`），拿掉 status_unconfirmed；
  表不依賴下載，依成分重建重設成 status_unconfirmed 後下一次 preprocess 會再標回；移出表或 SAHPRA 查得到就還原。`confirmed_absent()` 回真。許可證表狀態格寫
  「Withdrawn from the South African market (<年>); not on SAHPRA register」（`scripts/sync_license_pages.py` 的 WD_LAB），不寫 SAHPRA 撤銷；sync_tables 對有 za_withdrawn 的藥一律重排。
- 頁面：5 頁概覽狀態列／張數列與 2 頁許可證表由排程同步（sibutramine 8 張中有效 8→4、dextropropoxyphene 12 張中有效 8→4；acetaminophen、acetylsalicylic_acid、caffeine 各少 1～2 張）；
  正文沒有說這些產品有效或在售的句子，沒有 correct 紀錄。沒有頁變成全部非有效。

- 2026-11-19：MPR 把 Leantil Capsules 15 Mg（41/11.3/0153，sibutramine；SAHPRA 匯出與產品總表都沒有這個號碼）的成分欄錯寫成 sibutramine＋paracetamol 400 mg＋codeine phosphate 8 mg，
  被收進 acetaminophen、paracetamol、codeine、codeine_hcl、codeine_phosphate 5 個證據包。同品牌 Leantil 10 Mg（41/11.3/0180）的 MPR 成分只有 sibutramine、藥理分類 11.3 與其他 sibutramine 產品相同，
  判為錯植：`scripts/rebuild_licenses_by_ingredient.py` 的 MISMATCH 加 ("41/11.3/0153", "*sibutramine")（SAHPRA 沒有這號，「成分全文不含本藥」自動判定用不上），5 個證據包的這一列移到 excluded_records（附理由）；
  sibutramine 證據包照舊收。acetaminophen（564→563）、codeine（272→271）2 頁狀態列／張數列與許可證表由排程同步，正文沒有矛盾句。
- 2026-11-19（同日，用戶決定照 Leantil 做法）：另兩筆 MPR 成分欄錯植列進 MISMATCH——Alli（43/11.3/0192，orlistat 60 mg 減重膠囊，MPR S2；成分欄另列 salmeterol、tetanus toxoid、pertussis toxoid、polio 等吸入劑與疫苗成分）
  原被收進 salmeterol 證據包，移到 excluded_records（("43/11.3/0192", "*orlistat")；本站沒有 orlistat 證據包，所以哪裡都不收），salmeterol 頁狀態列／張數列與許可證表由排程同步（44→43 張，有效 38 不變）；
  Ciplatrim 15（41/11.3/0313，sibutramine 15 mg；同品牌 Ciplatrim 10 41/11.3/0312 的 MPR 成分只有 sibutramine，成分欄另列 Isophane Insulin 70%）沒有被收進任何 insulin 類證據包，只加 ("41/11.3/0313", "*sibutramine") 防止以後重建收進，
  sibutramine 證據包照舊收。兩個號碼 SAHPRA 匯出與產品總表都沒有。重建 dry-run 確認 Alli 從 salmeterol 剔除、Ciplatrim 15 留在 sibutramine、insulin 類證據包不變；正文沒有矛盾句。

## 只在 MPR 有的 506 張：pm 瀏覽器查證（2026-11-21）

用戶 2026-11-21 請 pm session 用瀏覽器在 SAHPRA medapps 逐筆查上節 (b) 仍標「status not confirmed by SAHPRA」的 506 個號碼（清單與結果在母目錄 `.claude/manual_license_lookup_20261117/` 的 `za_sahpra_unconfirmed_20261119.csv`、`za_sahpra_result_20261121.csv`；只看、不登入、不送表單）。
這 506 個號碼在 medapps 產品總表（21,439 筆）都對不到，所以改用品名搜尋：62 筆確認是同一品項、只差號碼寫法（年份、藥理分類段、序號後綴 .650 等，自動規則 R1–R10 認不到；例 51/20.2.8/1035＝50/20.2.8/1035 DIVUDINE 120/60、45/7.1.3/0301＝45/7.1/0301 MYLACAND 8 mg、51/2.6.5/0654＝51/2.6.5/0654.650 APRIZON 5），98 筆只有疑似候選（不收），346 筆查不到。
- `config/sahpra_manual_alias.json`（62 筆，每筆附 pm 的品名搜尋結果）：`scripts/rebuild_licenses_by_ingredient.py` 的 build_alias 在自動規則對不到時才用，仍要通過 same_product（品名或成分）與一對一檢查（62 筆另以程式逐筆比對，全部通過）；狀態一律取 SAHPRA 匯出（Entresto 50 mg 50/7.6/1016 pm 當天網頁看到 Canceled、11-16 匯出是 Registered，照匯出，下次每週排程會跟上）。每週更新與依成分重建共用。
- 套用（2026-11-21，SAHPRA 匯出用 11-16 版）：142 筆跟證據包裡原有的 SAHPRA 號碼重複，合併成一筆；13 筆（3 張：Meticorten LX/21.5.1/269、Fansidar K/20.3.6/68、Lavem 52/20.2.8/0090.089）改成 SAHPRA 狀態 Registered。
  Fansidar（SAHPRA 成分只有 pyrimethamine＋sulfadoxine）原被 MPR 成分欄錯植收進 codeine、diphenhydramine 共 6 個證據包，Meticorten（只有 prednisone）收進 betamethasone 3 個證據包；對回 SAHPRA 後照重建的「SAHPRA 成分全文不含本藥」規則移到 excluded_records（附原因）。
  66 頁概覽狀態列／張數列與許可證表由程式同步（多數張數減少，例 codeine 271→269、amlodipine 321→318），description 句尾照快照重算；正文沒有跟新事實矛盾的句子，沒有新查核紀錄。這次改到的頁超過排程停損門檻 43 頁，手動補跑設 LICENSE_REFRESH_MAX_PAGES=80。
- 2026-11-22：pm 標「疑似」的 98 筆以 SAHPRA 匯出逐筆比對，9 筆跟 pm 確認的同類（號碼本體相同、SAHPRA 只多序號後綴，產品名含劑量相同、只有一個候選；pm 沒收是因為網頁沒有成分）補進對照表（Amlodipine 5／10 mg Alkem、Aripiprazole 5／10／15 Kiara、Abipip 10／15 ODT、Albrex 200、Zercap 20），共 71 筆；其餘 89 筆號碼本體不同（另一張註冊）不收。
  狀態更新 14 筆（Albrex 200 51/3.1/0725.723 SAHPRA 為 Canceled，celecoxib 有效 55→54）；amlodipine、aripiprazole、celecoxib 3 頁概覽列同步，正文沒有矛盾句。同類問題另修：母目錄 license_refresh 的「正文仍寫全部有效」提醒也跳過 description 在地化句尾。
- 同日修母目錄 check_drug_page.py：M3 不再比對 description 的在地化句尾（description_local_log.json 的 tail，數字由 gate 的 drug_meta_description --check 對快照把關）。原本每週排程在 checker 之後才重算句尾，張數一變 checker 就會整批擋下（30 站都會遇到）。

## 同一 DrugBank ID 的重複公開頁改轉址（2026-11-19）

用戶 2026-11-19 決定（照 ARTxGNN 同日做法）：公開藥物頁同一 DrugBank ID（front matter drugbank_id，沒有的用證據包與 dbXXXXX 轉址頁推斷）、預測相同的，留一頁、另一頁改轉址（layout: id_redirect、permalink 不變、sitemap: false、search_exclude、nav_exclude）。
4 組，各組預測、等級、SAHPRA 註冊號完全相同；保留順序：查核紀錄數→字數：d-biotin→biotin、arginine_hydrochloride→arginine、dl-threonine→threonine、cupric_chloride→cupric_chloride_dihydrate（db09131 轉址頁改成直接指保留頁）。
被轉址頁的查核紀錄（d-biotin 1 筆、arginine_hydrochloride 2 筆，全是 resolved_by_regeneration）留在 drug_reviews.json 當歷史（apply_drug_reviews 跳過轉址頁）。
公開藥物頁 399→395；FHIR：cupric_chloride 的 DB09131 由 sync_fhir_levels 當重複刪；d-biotin、arginine_hydrochloride、dl-threonine 以頁名命名的 MK 跟保留頁的 DB00121／DB00125／DB00156（經 dbXXXXX 轉址頁對到）重複、預測相同，連同 CUD 手動刪掉（MK 399→395、CUD 1852→1845）；衍生檔、hreflang 照重產。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 343 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「Detailed mechanism of action data is not available in the data compiled for this report.」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `za-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：「According to the … section of the US FDA-approved prescribing information for <藥>: "…" ([DailyMed: …](…), label version …; accessed …)」。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 2026-11-19 結果：269 頁寫入紀錄（美國仿單 244、ChEMBL 25），74 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 21 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；偵測漏抓的「不可得」句補 1 筆紀錄；節錄後面接著 AI 說明「上面描述依據」的句子（會讀成美國仿單的出處）6 筆改成那句在節錄前（原文不改，只換順序）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 74 項 → 0；找到來源 8 頁（8 筆：美國仿單 8、ChEMBL 0），仍查不到的 66 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：ethinylestradiol 美國只有複方仿單，原節錄的 12.1 句子講的是複方與痤瘡改善的關係、不是本藥作用機轉，`za-moa-20261201-ethinylestradiol-1` 同 id 重發改用 ChEMBL CHEMBL691（Estrogen receptor alpha agonist），前版存 history；`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「Approved use: Not recorded in the local data」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：SAHPRA 註冊（含 MPR 補的）。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：acetic_acid「Approved use: Not recorded in the local data」→「In South Africa: 26 SAHPRA registrations (18 valid)」；2026-11-19 改了 234 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site ZaTxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 正文許可證張數由程式改寫（2026-11-24）

用戶 2026-11-24 決定（各站同日，「許可證張數與狀態不再每週過期」）：本站市場段落早在 2026-11-05 就是程式許可證表（`scripts/sync_license_pages.py`，A 不重做），這次只做 B——AI 正文裡寫死的 SAHPRA 註冊張數由程式依快照事實層改寫。
- `scripts/rewrite_license_counts.py`＋`src/zatxgnn/regulatory/count_prose.py`（照 CaTxGNN／Kr／My／DE 移植，英文句型：「N valid (SAHPRA) registrations」「Of the M registrations, N are valid」「N registrations are cancelled」等）。本站口徑：total 含只在 MPR 有的「status not confirmed by SAHPRA」號碼，valid 含 not confirmed；
  有效數也接受「只算 SAHPRA 確認的」讀法（valid−unconfirmed）；cancelled 含 SAHPRA 撤銷、mpr_not_current、ZA_WITHDRAWN。有保留、講證據包或查詢、相對數、劑型／產品類型（含 infusion、parenteral nutrition）或廠商子集、顯示筆數（main registrations、shown below）、待辦條目、partial 頁不動；
  同一行有判斷不了的整行不動；0／1 張與單複數（grammar）、單方張數（single，本站證據包的單方切法不一定可靠，數字只驗不改）、說 all／both … valid 而事實不符（premise）不改、`--uncertain` 列待查。不寫查核框（同 Tw／Kr／My）；查核紀錄 replacement／anchor 所在的句子不改。
- 接上：`scripts/apply_drug_reviews.py`（非 --check）結尾；`scripts/build_license_snapshot.py` 寫完快照後先用 `sync_license_pages.resync_tables` 重排全部有證據包的程式表、再跑改寫（不給 --ws 時不重建快照、只做這兩步；`--no-rewrite` 都不跑，`license_rebuild_run.py` 轉紀錄前那次用）；
  母目錄每週排程 3a' 在 checker 前跑 build_license_snapshot.py。gate 第 22 項擋「再跑一次會變」。
- 查核紀錄更正文字裡的張數（用戶追加決定）：`site.py` 的 `_fig()`（reviews_from_edits 寫紀錄說明用）不再寫「The SAHPRA data list N registrations…, V valid」，只指向概覽表與程式表；現有 385 筆 active 紀錄的 note 同 id 重發拿掉這段數字（前版存 history，reason 註明 2026-11-24 用戶決定），281 頁的查核框與查核紀錄表跟著換。
- 2026-11-24 第一次套用（資料 data-20261123-184252）：公開藥物頁 395 頁，程式改寫 0 句（10-31～11-06 刪句後，句型明確的張數句已不剩）；表格重排 1 頁（cupric_chloride_dihydrate 原本是 AI 表、11-19 轉址合併後留下，重排成程式表並以 `--mark-existing` 補標記）。
  另寫一支更寬的獨立偵測全量掃（正文、快速總覽格裡寫死張數／狀態跟事實層不符）：改前 32 句（其中 8 句是「single-ingredient product(s)」泛稱、「At least one」被當成 1 張的誤中），改後 26 句（8 句誤中＋18 句列待查）；以 7 筆 `za-lic-20261124-*` 更正（ezetimibe、formoterol 的單方張數、fexofenadine「A single valid single-ingredient registration」、sacubitril「single-ingredient」實為 sacubitril–valsartan 複方、flucloxacillin「under six SAHPRA registrations」、emtricitabine 舊表說明句與快速總覽「Number of Approvals」列），
  19 句列待查（寬偵測 18 句＋potassium_acetate 劑型句：「five local registrations」剛好等於程式表列數、寬偵測沒算進去；待辦條目寫死張數 13 句、快速總覽 Original Indication 格括號張數 4 句、potassium_acetate 劑型句、mepyramine「All eight South African products」）。checker 全量前後都是 0；gate exit 0。
- 已知、沒處理（A 的範圍）：公開頁有 6 頁市場段落沒有許可證表（amlodipine、clioquinol、clotrimazole、dorzolamide、dutasteride、ipratropium；amlodipine 正文還寫「The detailed registration table is added by the site programme」），程式照舊不新增表。

## 第二輪：待查舊錯句、劑型說法、缺表頁（2026-11-24）

用戶 2026-11-24 決定（第二輪，30 站逐站做）：第一輪（程式許可證表＋正文張數程式改寫）列進待查的舊錯句逐句寫紀錄、劑型說法全站掃、市場段落沒有程式表的頁補表。全部逐句對照證據包（Release data-20261123-184252）全部紀錄與快照事實層，新紀錄 id `za-lic-20261124b-<藥>-N`，更正文字不寫死張數。
- 缺表的頁補程式表：`scripts/sync_license_pages.py --add-missing`（市場段落沒有任何表、證據包有紀錄的頁，在段落開頭補程式區塊，列數 min(5, 總數)，之後照常由每週排程 resync_table 重排）；補了 7 頁（amlodipine、clioquinol、clotrimazole、dorzolamide、dutasteride、ipratropium 6 個公開頁＋noindex 的 amitriptyline_hydrochloride）。
  gate（site.program_block_problems）另擋「市場段落沒有程式表、快照有註冊」。跟新表矛盾的說明句（amlodipine「The detailed registration table is added by the site programme…」、dorzolamide「The registration table is generated separately…」）以紀錄刪掉；ipratropium 的劑型句（寫有錠劑、沒有鼻噴劑，實際有 3 張 xylometazoline 複方鼻噴劑、沒有錠劑）3 筆更正；clotrimazole 11-05 刪句留下的「They are mainly…」主語改寫（za-lic-20261105-clotrimazole-1 同 id 重發）。
- 待查清單 19 項（第一輪寬偵測與 count_prose 判斷不了的句子）：待辦條目寫死張數 11 句只拿掉張數（「for the three registered products」→「for the registered products」），快速總覽原適應症格括號裡的張數 4 句拿掉張數（類型說法逐張確認成立），formoterol 待辦的 Seroquel 前提（已不在證據包）拿掉，glycine、potassium_acetate、mepyramine 的全稱說法照證據包改寫；19 項全部標 resolved 附 record_ids。
- 劑型／產品類型說法全站掃：兩支獨立偵測（全稱字樣＋劑型詞＋註冊語境 156 句；「registered as／marketed as／component of／no oral…」等另一組 68 句）全量掃公開頁，逐句對照證據包全部品項的劑型、品名與成分欄：不成立的 66 句以新紀錄、5 句以舊紀錄同 id 重發更正
  （例：aripiprazole「marketed as a single-ingredient injectable」實為以錠劑為主、amylmetacresol「single-ingredient oral tablet」實為複方含錠、ivermectin「No oral ivermectin registration」實有 Iladek 3 錠、midazolam「the only SAHPRA registration is an injectable」另有 Dormicum 錠與鼻噴劑、sacubitril「single-ingredient tablet」實為全部含 valsartan 的複方）；
  待辦條目只拿掉錯的前提，建議內容不動；成立的（atenolol「All registered products are oral tablets」、dorzolamide「eye drops only」等）不改。另 6 頁表下的「Only part of the licence list is held in the data…」（10-22 known_use_pages 程式句，快照事實層 partial＝False）刪掉；zidovudine「Simayla Simvastatin 40」、clavulanic_acid「several entries appear to be unrelated」兩條待辦的前提已不在證據包，拿掉。
- 錨在被改句子上的舊紀錄：同 id 重發（aspartic_acid、clotrimazole、dl-alpha-tocopherol、fexofenadine、threonine、vitamin_e）或改錨（fenofibrate 11-12 紀錄），前版存 history。紀錄說明的張數樣板（site._fig）第一輪已改成不寫數字，確認無誤。
- 合計新紀錄 99 筆（82 頁）、同 id 重發／改錨 7 筆；checker 全量前後都是 0、gate exit 0；正文有變的頁 last_modified_at 改 2026-11-24。

## 缺市場段落的公開頁（2026-11-24 第三輪）

用戶 2026-11-24 決定（比照 JpTxGNN 第二輪 `add_section`）：公開頁（非 noindex、非轉址）整頁沒有市場段落（## South Africa Market Information）、證據包卻有許可證紀錄的，要補段落與程式表。
2026-11-24 全量量測本站 0 頁，所以只加 gate：`src/zatxgnn/regulatory/licenses.py` 的 page_problems 擋「公開頁快照有程式表列卻沒有市場段落」（之後若出現，再比照 Jp 在本站的 `scripts/sync_license_pages.py` 加 add_section）。gate exit 0。
2026-11-24 第四輪（用戶決定）：補上自動補段落的程式。`scripts/sync_license_pages.py` 的 `add_section`：公開頁整頁沒有「## South Africa Market Information」、證據包有紀錄的，
在「## Cytotoxicity」之前（沒有就 Safety Considerations、Conclusion and Next Steps、Review Log、Disclaimer 之前；查核紀錄段標題在 `<!-- review:begin log -->` 區塊裡時放在區塊之前）
補段落與程式區塊（min(5, 總數) 列，總數較多時加 Showing 句，同 add_missing）；noindex 頁、沒有紀錄的頁不補。接在 resync_table（每週排程 license_adapter.sync_tables、build_license_snapshot.py 結尾）
與 `--add-missing`；license_adapter 的 PAGE_NOTE 放行新標題行與程式區塊標記。apply_drug_reviews.py 本站照舊不動程式表。全量量測 0 頁要補。
驗證：拿掉 abacavir（後接 Safety Considerations）、benzoyl_peroxide（後接 Cytotoxicity）兩個公開頁與 noindex 的 amitriptyline_hydrochloride 的市場段落：gate 擋 abacavir（noindex 不擋），
adapter sync_tables 補回的程式表與原頁一字不差（AI 寫的段落說明句與錨在上面的查核框不會補回，預期內）、noindex 不補、再跑 0 頁；`--add-missing` 同樣補得回；
另以拿掉市場／安全性／結論段的 abacavir 確認段落放在 log 區塊之前、可重複執行；之後還原原頁。checker 全量 0、gate exit 0。

## 正文寫死的許可證狀態改成不寫死（2026-12-01）

用戶 2026-12-01 決定（DE、ES 試點後，其餘站照同做法分批做）：每週主管機關資料一改某張許可的狀態，正文寫死狀態或張數的句子（「全部有效」「唯一一張已註銷」「N 張中 N 張有效」「沒有註銷」等）就跟新事實矛盾，checker 擋頁、排程失敗；程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：母目錄 `.claude/status_claim_sim.py <站> <輸出.json>` 模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（程式區塊不算）；另寫獨立寬掃（全稱／唯一＋許可＋狀態字樣）逐句讀過。
- 2026-12-01 處理：新紀錄 `za-lic-20261201s-*` 10 筆、既有紀錄同 id 重發約 1 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。本機排程用 ZA_SAHPRA_RAW 指向 Release 的 sahpra_status.json（medapps 6006 埠雲端連不到）。
- 部分收錄頁：逐頁掃過，沒有沒保留語的全稱或寫死張數的狀態句（「至少 N」這類保留句不動）。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0（另註明者除外）；full_check.sh 通過。
- 之後新寫或重產的報告若又出現這類句子，重跑模擬即可找出。

## 概覽表同義列由程式同步（2026-12-01）

用戶 2026-12-01 決定（30 站量測，有不一致的照 FRTxGNN／ThTxGNN 做法改程式同步）：報告（AI）在概覽表另寫了跟程式狀態列「South Africa Market Status」、張數列「Number of SAHPRA Registrations」同義的列，每週排程的 sync_market_rows 不認，一直停在舊值。
- `scripts/sync_known_rows.py`：「Number of approvals」（張數）、「Number of Approvals」（張數），照同頁程式列的值同步（狀態類照狀態列、張數類照張數列）；寫「見上列」的指向寫法、頁上沒有程式列的頁、轉址頁、查核紀錄 claim／replacement／anchor 用到的列不動。`apply_drug_reviews.py`（非 --check）結尾每次跑（sync_notes_to_docs.py、每週排程 4b 都經過）；`check_seo_docs.py` 第 23 項擋兩列不一致。
- 2026-12-01 套用：1 頁（noindex 0 頁）同步，last_modified_at 改 2026-12-01；受查核紀錄保護而沒同步的 0 列；正文沒有因此矛盾的句子，沒有新查核紀錄。emtricitabine 寫「See Number of SAHPRA Registrations above」的 1 列不動。
- 驗證：apply --check 0、gate exit 0、full_check.sh 通過。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：395 個藥中 371 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 51 個）。頁面沒有改。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 5 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：14 頁、新紀錄 14 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 52 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 389 個條目，在地詞放在 Tw 樣板的「zh」鍵（內容其實是 synonyms.json 的英文詞），預測病名多半沒有在地說法；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 en、在地詞放在 keywords.json 的「local」鍵、Google News hl=en-ZA&gl=ZA&ceid=ZA:en、同義詞語言「English as used in South Africa」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「English as used in South Africa」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：568 個預測病名全部處理，收 227 個病名、327 個詞，不收 106 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 149 則、對到 59 則；新聞頁 藥物 72、適應症 21；關鍵字 589 個（有預測藥物 567、有原適應症藥物 44；太寬的詞 6 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。
