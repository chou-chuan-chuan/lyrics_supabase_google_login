# 日文歷史校樣與舊指令對照

[字型建置與驗證](../../README.md) · [已保存的校樣](../../proofs/README.md) · [版本沿革](../../HISTORY.md)

## 重現校樣

從專案根目錄執行下列命令。第一行比較 1.023 與 1.024 的「お」，第二行把三張拗音校樣寫到指定的資料夾。

```sh
python tools/font/archive/japanese/render_o_proof.py
python tools/font/archive/japanese/render_yoon_position_proofs.py --output-dir ../yoon-proof
```

這裡的 18 支工具沿用原檔名。舊指令中的 `tools/font/` 改成 `tools/font/archive/japanese/` 即可。請先安裝 [Python 相依套件](../../requirements.txt)，並保留完整 Git 歷史。若為淺層複製，可用 `git fetch --unshallow` 補齊歷史。

- **輸入**　工具從 [版本清單](_proof.py) 讀取固定 commit 的 TTF，逐一比對 SHA-256，再將字型寫入暫存目錄。執行結束後會清除這些輸入檔。
- **本機字型**　可用 `--before-font`（或舊參數 `--baseline-font`）和 `--after-font` 指定已下載的同版檔案。兩個參數都會核對雜湊，傳錯版本會停止。單一版本的工具只需 `--after-font`。
- **輸出**　預設會建立獨立的系統暫存目錄，結束時印出結果位置。需長期保存時可指定 `--output-dir`。僅產出單一 PNG 檔的工具也接受 `--output` 指定檔案路徑。同時產出 TTF 或 JSON 的工具請用 `--output-dir`。請選擇新的輸出位置，避免自行覆寫原始存檔。

### 版本與檔名

| 用途 | 程式 | 字型版本 |
| --- | --- | --- |
| 初期母稿 TTF 與校樣 | [build_kana_master_proof.py](build_kana_master_proof.py) | 1.008 |
| 手寫平假名與中日混排 | [render_handwritten_hiragana_proof.py](render_handwritten_hiragana_proof.py) | 1.011 |
| す、り、懐、々 | [render_special_japanese_proof.py](render_special_japanese_proof.py) | 1.013 |
| 字面、大小假名與混排 | [render_font_review_gates.py](render_font_review_gates.py) | 1.013 → 1.014 |
| す 與漢字對齊 | [render_japanese_optical_alignment_proof.py](render_japanese_optical_alignment_proof.py) | 1.014 → 1.015 |
| け、う、こ、変、わ | [render_hiragana_ke_u_optical_proof.py](render_hiragana_ke_u_optical_proof.py) | 1.015 → 1.016 |
| 容 | [render_yong_alignment_proof.py](render_yong_alignment_proof.py) | 1.017 → 1.018 |
| 奥 的字面與位置 | [render_oku_optical_alignment_proof.py](render_oku_optical_alignment_proof.py) | 1.018 → 1.020 |
| 奥 的字框與基線 | [render_oku_diagnostic_proof.py](render_oku_diagnostic_proof.py) | 1.018 → 1.020 |
| き、ぎ | [render_ki_proof.py](render_ki_proof.py) | 1.020 → 1.021 |
| や、ゃ | [render_ya_proof.py](render_ya_proof.py) | 1.021 → 1.022 |
| 拗音位置與字框 | [render_yoon_position_proofs.py](render_yoon_position_proofs.py) | 1.022 → 1.023 |
| 壁、堅 | [render_cjk_vertical_alignment_proof.py](render_cjk_vertical_alignment_proof.py) | 1.023 → 1.024 |
| あ、い、さ、き、と、り | [render_hiragana_maintainer_batch_proof.py](render_hiragana_maintainer_batch_proof.py) | 1.023 → 1.024 |
| お、ぉ | [render_o_proof.py](render_o_proof.py) | 1.023 → 1.024 |
| す、ず | [render_su_proof.py](render_su_proof.py) | 1.023 → 1.024 |
| う、ぅ、ゔ | [render_u_proof.py](render_u_proof.py) | 1.023 → 1.024 |
| 手稿疊圖與 JSON 量測 | [render_handwriting_fidelity_proof.py](render_handwriting_fidelity_proof.py) | 1.024 提案 `a2a5705` → 1.024 發行版 `d89ee8b` |

本表依當時的校樣標題、版本沿革與 Git 紀錄選擇輸入。例如手寫平假名工具固定讀取標題標示的 1.011。部分舊 PNG 曾在後續版本重新產生，字形、標籤或渲染結果可能有差異。要看當時保存的畫面，請直接查看[校樣存檔](../../proofs/archive/)。

## 平假名字組驗證

七支舊程式共用同一套檢查，現在改用 [verify_hiragana_master_v2.py](../../verify_hiragana_master_v2.py) 的 `--case` 選擇字組。舊報告保留原始檔名，現行指令請用下表替換。

```sh
python tools/font/verify_hiragana_master_v2.py --case o
```

| 舊檔名 | 新參數 | 檢查字組 |
| --- | --- | --- |
| `verify_hiragana_ke_u_optical.py` | `--case ke_u_optical` | けうこわ |
| `verify_hiragana_maintainer_batch.py` | `--case maintainer_batch` | あいさきとり |
| `verify_hiragana_o.py` | `--case o` | お |
| `verify_hiragana_su.py` | `--case su` | す |
| `verify_hiragana_u.py` | `--case u` | う |
| `verify_hiragana_ya.py` | `--case ya` | や |
| `verify_yoon_position.py` | `--case yoon_position` | やゆよ |

此模式會檢查工作目錄中的手稿資料，並以 1.036 的 TTF、WOFF2 驗證舊版衍生規則與字形範圍。核對片假名時會先檢查 1.045「ヲ」的接筆變更，再於記憶體中比對修正前的筆畫與 1.025 清單。現行發行檔的檢查請見[建置說明](../../README.md#環境與命令)。

## 回歸測試

```sh
python -m unittest discover -s tools/font/tests -v
```

測試會實際產生 18 支工具的校樣、比對圖檔尺寸、確認錯誤字型會被拒絕，並檢查七組驗證參數與預設模式。需要執行完整字型比對時，請另跑上方的 `--case` 指令。
