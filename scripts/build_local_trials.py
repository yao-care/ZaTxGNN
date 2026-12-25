#!/usr/bin/env python3
"""藥物頁「## Registered Clinical Trials in South Africa」（在地試驗表）的薄殼（ZaTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「Clinical Trial Evidence」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、英文字樣、插入位置、紀錄 id 前綴。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文，不翻譯、不改寫**。
（SANCTR／PACTR 從容器連不上，2026-12-25 量測：母 repo .claude/LOCAL_SOURCES_20261225.md；所以只用 CTG 國別篩選。）

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py [--dry-run] [--check] [--check-online]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "South Africa"
HEADING = "## Registered Clinical Trials in South Africa"
BEFORE = [r"^## South Africa Market Information\b", r"^## Cytotoxicity\b", r"^## Safety Considerations\b",
          r"^## Conclusion and Next Steps\b", r"^## Review Log\b", r"^## Disclaimer\b"]

TEXT = {
    "country": "South Africa",
    "cols": ["Registry ID", "Trial title", "Phase", "Status", "Enrolment",
             "Trial sites in South Africa", "Period"],
    "lead": ("This table lists interventional clinical trials registered on ClinicalTrials.gov in which {drug} is an "
             "intervention and at least one trial site is in {country}. "
             "It is not the same as the \"Clinical Trial Evidence\" section on this page, which covers trials of the "
             "indications predicted by the model and is not restricted by country; this table answers a different "
             "question: has this drug been studied in registered trials in {country}? "
             "Trial titles and site names are copied from the registry record and are not rewritten. "
             "Registration of a trial is not evidence of efficacy and does not change the evidence level or the "
             "recommendation on this page."),
    "fac_sep": " · ",   # 分隔符用「·」：CTG 的 facility 名稱本身含「;」與「 / 」（例「Steve Biko Academic Hospital; Oncology」），2026-12-25 對南非全部 4,953 個機構名實測「 · 」0 次
    "fac_more": " and {n} more",
    "tail": ("Source: ClinicalTrials.gov (filter AREA[LocationCountry]South Africa AND AREA[StudyType]INTERVENTIONAL) — "
             "{total} trials found, {shown} shown in the table, ordered by phase and enrolment. Accessed {accessed}."),
    "summary": "Registered clinical trials in {country}: {n} (filtered from ClinicalTrials.gov by trial-site country)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在南非的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("The table lists registry records only. Registration is not evidence of efficacy, and the evidence level "
             "on this page is unchanged."),
}

CFG = L.Cfg(ROOT, "za", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
