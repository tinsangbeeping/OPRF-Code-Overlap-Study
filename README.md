# OPRF Code Overlap Study

**題目與解答都曾出現，能否推論它們出現在同一筆資料？** 在十筆刻意重組的查詢中，兩欄各自匹配了十次，配對匹配了零次。這項差異來自比對單位。V3 使用 OPRF token 進行集合比對，並以相同表示的明文結果逐筆核對。

This repository accompanies a cryptography course report. It tests equality of selected representations in a single-process simulation. It does not establish model exposure, memorization, real contamination rates or end-to-end PSI security.

## 不需要課程資料的快速查核

下載並解壓此專案，或執行以下指令。查核程式只使用 Python 標準函式庫。

```sh
git clone https://github.com/tinsangbeeping/OPRF-Code-Overlap-Study.git
cd OPRF-Code-Overlap-Study
python check_v3.py
```

預期看到 `OK 10 separate hits, 0 pair hits` 與 `OK 21 run records`。程式重算 [details.csv](details.csv) 與 [summary.csv](summary.csv) 的一致性，並檢查 [runs.csv](runs.csv) 的輪次。已保存的 CSV 不含各輪完整的明文與 token 對照，若要重新驗證每輪一致性，請執行 notebook。

## V3 資料與結果

103 筆訓練資料作為比對集合。31 筆開發資料加上 10 道題各 7 個受控情境，共 101 筆查詢。下表列出三種正規化表示的匹配筆數。

| Group | N | Body | Names | PairNorm |
|---|---:|---:|---:|---:|
| Dev | 31 | 0 | 0 | 0 |
| Original | 10 | 10 | 10 | 10 |
| Format | 10 | 10 | 10 | 10 |
| Paraphrase | 10 | 0 | 10 | 0 |
| Alternative | 10 | 10 | 0 | 0 |
| BothChanged | 10 | 0 | 0 | 0 |
| WrongAnswer | 10 | 10 | 0 | 0 |
| CrossRecord | 10 | 10 | 10 | 0 |

- Full 與 Body 分別比對完整題目及移除固定指示、函式簽名後的正規化題目。
- Raw、AST、Names 分別比對原始程式、Python 語法樹及統一部分函式與參數名稱的語法樹。
- PairRaw 和 PairNorm 分別以 JSON 陣列編碼 [Full, Raw] 和 [Body, Names]。both_hits 表示 Body 和 Names 各自匹配，可能來自不同列。
- 在 details.csv 找到 CrossRecord 的 MBPP/629。題目來自 MBPP/629，解答來自 MBPP/632。來源欄位是本機明文核對資訊，OPRF 不會直接提供這些 ID。
- [checks.csv](checks.csv) 記錄替代解法的有限測試。測試通過無法證明所有輸入都語義等價。執行時間不含網路延遲。

## 完整重跑

1. 準備 Python 3.12、Jupyter、Node.js 24 及 npm。確認 Jupyter kernel 可以呼叫 node 和 npm。
2. 持有原始 CS5631 HW4 資料的讀者，請將 `nthu-nlp-2026-assignment-4-code-generation.zip` 放在 [CodePSI_HW4_v3.ipynb](CodePSI_HW4_v3.ipynb) 同一目錄。資料未隨專案散布。
3. 從專案根目錄開啟 notebook，依序執行全部儲存格。首次安裝鎖定的 npm 套件需連網。程式會執行十道已檢查過的參考函式與變體，請保留訓練檔 SHA-256 檢查，只使用原始課程壓縮檔。
4. 比較 CodePSI_v3_results/ 產生的結果與根目錄快照。每種表示使用獨立前綴及三把新金鑰。每輪以 assert.deepEqual(pred,truth) 比對全部查詢。共 101 × 7 × 3 = 2,121 個布林值，包含重複資料。執行時間及金鑰會改變。

實作採用 [RFC 9497](https://www.rfc-editor.org/rfc/rfc9497.html) 的 base OPRF 模式、P256-SHA256 和 [Cloudflare voprf-ts](https://github.com/cloudflare/voprf-ts) 1.0.0。程式未直接比較 HashDH 與 2HashDH。理論背景見 [Game Changer](https://eprint.iacr.org/2025/1565)。實驗程式及受控案例由 ChatGPT 協助撰寫。
