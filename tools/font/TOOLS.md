# 荃方位補寫體 Python 工具索引

[建置與驗證](README.md) · [日文歷史工具](archive/japanese/README.md) · [版本沿革](HISTORY.md) · [校樣](proofs/README.md) · [驗證報告](reports/README.md)

可以用舊檔名搜尋下表。92 支工具都保留原檔名，路徑相對於 `tools/font/`。表中的「模組」只提供函式或資料，請從對應的入口呼叫。各版本的參數與執行條件見 [README](README.md)。

- 在專案根目錄執行原有的四個入口，例如 `python tools/font/verify_supplement_font.py`。
- 子目錄裡的指令從 `tools/font/` 執行，將路徑的 `/` 換成 `.` 並去掉 `.py`。例如舊指令 `python tools/font/verify_german_ipa.py` 改為下方寫法。相對路徑參數也從 `tools/font/` 起算，或改用絕對路徑。
- 部分檢查會讀取指定的 Git 歷史版本，請保留完整歷史。產圖、寫報告或調整手稿前，先確認輸出位置。

```sh
cd tools/font
python -m checks.ipa_latin.verify_german_ipa
```

[常用入口與歷史比對](#常用入口與歷史比對) · [字形建構](#字形建構) · [分析與量測](#分析與量測) · [筆記排版](#筆記排版) · [驗證](#驗證) · [校樣](#校樣)

## 常用入口與歷史比對

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`build_supplement_font.py`](build_supplement_font.py) | 正式建置 TTF、WOFF2 與發行說明 | 指令 |
| [`verify_supplement_font.py`](verify_supplement_font.py) | 主字型驗證與排版檢查 | 指令 |
| [`render_proof.py`](render_proof.py) | 一般校樣、基線與自然文字 | 指令 |
| [`verify_hiragana_master_v2.py`](verify_hiragana_master_v2.py) | 平假名第二版母稿與七組 --case | 指令 |
| [`quantum_symbols.py`](quantum_symbols.py) | 量子物理符號原始字形，歷史比對綁定原路徑 | 模組 |
| [`math_refinement.py`](math_refinement.py) | 數學筆畫、帽號與 MATH 表，歷史比對綁定原路徑 | 模組 |

## 字形建構

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`glyphs/build_simulator_symbols.py`](glyphs/build_simulator_symbols.py) | 模擬器公式符號建構 | 模組 |
| [`glyphs/french_ipa.py`](glyphs/french_ipa.py) | 法語 IPA 字形與鼻母音 | 模組 |
| [`glyphs/german_ipa.py`](glyphs/german_ipa.py) | 德語 IPA 字形與附加符號 | 模組 |
| [`glyphs/german_quotes.py`](glyphs/german_quotes.py) | 德文成對引號 | 模組 |
| [`glyphs/han_you_refinement.py`](glyphs/han_you_refinement.py) | 修正「憂」的多餘控制點 | 模組 |
| [`glyphs/handakuten_spacing.py`](glyphs/handakuten_spacing.py) | 半濁點位置 | 模組 |
| [`glyphs/katakana_junction_refinement.py`](glyphs/katakana_junction_refinement.py) | マ、ス 的接筆 | 模組 |
| [`glyphs/normalize_hiragana_metrics.py`](glyphs/normalize_hiragana_metrics.py) | 校正手稿量測值，會回寫來源 | 指令 |
| [`glyphs/umlaut_clearance.py`](glyphs/umlaut_clearance.py) | Ü、ü 的雙點位置 | 模組 |

## 分析與量測

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`metrics/analyze_glyphs.py`](metrics/analyze_glyphs.py) | 字元、度量、組件與附加符號分析 | 指令 |
| [`metrics/analyze_kana_style.py`](metrics/analyze_kana_style.py) | 日文筆觸參考分析 | 指令 |
| [`metrics/analyze_oku_optical_alignment.py`](metrics/analyze_oku_optical_alignment.py) | 「奥」的視覺對齊分析 | 指令 |
| [`metrics/audit_japanese_coverage.py`](metrics/audit_japanese_coverage.py) | 日文 Unicode 覆蓋率 | 指令 |
| [`metrics/audit_japanese_kanji.py`](metrics/audit_japanese_kanji.py) | 掃描歌詞中的漢字缺字 | 指令 |
| [`metrics/audit_japanese_weight.py`](metrics/audit_japanese_weight.py) | 字重與筆畫稽核 | 指令 |
| [`metrics/measure_de_dakuten_clearance.py`](metrics/measure_de_dakuten_clearance.py) | て、で 的濁點間距 | 模組 |
| [`metrics/measure_do_base_clearance.py`](metrics/measure_do_base_clearance.py) | と、ど 的字面與間距 | 模組 |
| [`metrics/measure_hiragana_reference_metrics.py`](metrics/measure_hiragana_reference_metrics.py) | 參考字型的平假名量測 | 指令 |
| [`metrics/measure_kana_kanji_balance.py`](metrics/measure_kana_kanji_balance.py) | 假名與漢字的比例 | 指令 |
| [`metrics/measure_kanji_odoru_optical.py`](metrics/measure_kanji_odoru_optical.py) | 「踊」的字面大小 | 模組 |

## 筆記排版

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`layout/math_layout.py`](layout/math_layout.py) | 數學校樣的 shaping、行列與分數排版 | 模組 |
| [`layout/note_annotation_layout.py`](layout/note_annotation_layout.py) | 筆記文字與行內數學式換行 | 模組 |
| [`layout/note_figure_layout.py`](layout/note_figure_layout.py) | 筆記圖表標籤與註解位置 | 模組 |
| [`layout/note_math_layout.py`](layout/note_math_layout.py) | 筆記公式、根號、積分與上下標 | 模組 |

## 驗證

### 日文驗證

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`checks/japanese/verify_cjk_vertical_alignment.py`](checks/japanese/verify_cjk_vertical_alignment.py) | 壁、堅 與中日混排位置 | 指令 |
| [`checks/japanese/verify_de_dakuten_clearance.py`](checks/japanese/verify_de_dakuten_clearance.py) | て、で 的濁點修正 | 指令 |
| [`checks/japanese/verify_do_base_clearance.py`](checks/japanese/verify_do_base_clearance.py) | と、ど 的字身比例與間距 | 指令 |
| [`checks/japanese/verify_handwriting_fidelity.py`](checks/japanese/verify_handwriting_fidelity.py) | 平假名母稿與字形保留 | 指令 |
| [`checks/japanese/verify_handwritten_hiragana_svg.py`](checks/japanese/verify_handwritten_hiragana_svg.py) | 手稿 SVG 與來源對照 | 指令 |
| [`checks/japanese/verify_hiragana_metrics.py`](checks/japanese/verify_hiragana_metrics.py) | 平假名歷史量測 | 指令 |
| [`checks/japanese/verify_japanese_optical_alignment.py`](checks/japanese/verify_japanese_optical_alignment.py) | 日文字形視覺對齊 | 指令 |
| [`checks/japanese/verify_japanese_weight.py`](checks/japanese/verify_japanese_weight.py) | 日文字重與筆形保留 | 指令 |
| [`checks/japanese/verify_kana_bottom_alignment.py`](checks/japanese/verify_kana_bottom_alignment.py) | 假名與漢字底部對齊 | 指令 |
| [`checks/japanese/verify_kana_kanji_scale_balance.py`](checks/japanese/verify_kana_kanji_scale_balance.py) | 假名與漢字尺度及衍生字檢查 | 指令 |
| [`checks/japanese/verify_kana_refinements.py`](checks/japanese/verify_kana_refinements.py) | マ、ス 與半濁點 | 指令 |
| [`checks/japanese/verify_kanji_odoru_optical.py`](checks/japanese/verify_kanji_odoru_optical.py) | 「踊」的視覺大小 | 指令 |
| [`checks/japanese/verify_katakana_wo_junction.py`](checks/japanese/verify_katakana_wo_junction.py) | ヲ 接筆的變更範圍 | 指令 |
| [`checks/japanese/verify_oku_optical_alignment.py`](checks/japanese/verify_oku_optical_alignment.py) | 「奥」的字面與位置 | 指令 |
| [`checks/japanese/verify_small_katakana_vowel_position.py`](checks/japanese/verify_small_katakana_vowel_position.py) | 小片假名母音與凍結來源比對 | 指令 |
| [`checks/japanese/verify_sokuon_position.py`](checks/japanese/verify_sokuon_position.py) | 促音位置與歷史量測報告 | 指令 |
| [`checks/japanese/verify_special_japanese_overrides.py`](checks/japanese/verify_special_japanese_overrides.py) | 特定日文字形覆寫 | 指令 |
| [`checks/japanese/verify_yong_alignment.py`](checks/japanese/verify_yong_alignment.py) | 「容」的中日文對齊 | 指令 |

### IPA 與西文驗證

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`checks/ipa_latin/verify_exclamdown.py`](checks/ipa_latin/verify_exclamdown.py) | 倒驚嘆號 ¡ | 指令 |
| [`checks/ipa_latin/verify_french_guillemets.py`](checks/ipa_latin/verify_french_guillemets.py) | 法文引號與歷史字形保留 | 指令 |
| [`checks/ipa_latin/verify_french_ipa.py`](checks/ipa_latin/verify_french_ipa.py) | 法語 IPA 與組合定位 | 指令 |
| [`checks/ipa_latin/verify_german_ipa.py`](checks/ipa_latin/verify_german_ipa.py) | 德語 IPA 基準與組合定位 | 指令 |
| [`checks/ipa_latin/verify_german_quotes.py`](checks/ipa_latin/verify_german_quotes.py) | 德文引號的配對字形 | 模組 |
| [`checks/ipa_latin/verify_turned_a.py`](checks/ipa_latin/verify_turned_a.py) | 母音 ə、ɐ 修訂範圍 | 模組 |
| [`checks/ipa_latin/verify_turned_h.py`](checks/ipa_latin/verify_turned_h.py) | 音標 ɥ 的字形 | 模組 |
| [`checks/ipa_latin/verify_umlaut_clearance.py`](checks/ipa_latin/verify_umlaut_clearance.py) | 雙點間距與基底字形保留 | 模組 |

### 數學與圖表驗證

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`checks/math/verify_figure_label_clearance.py`](checks/math/verify_figure_label_clearance.py) | 圖表標籤與線條的間距 | 指令 |
| [`checks/math/verify_gaussian_comparison.py`](checks/math/verify_gaussian_comparison.py) | 高斯函數比較圖與積分 | 指令 |
| [`checks/math/verify_math_refinement.py`](checks/math/verify_math_refinement.py) | 數學字形與排版表 | 指令 |
| [`checks/math/verify_note_annotation_layout.py`](checks/math/verify_note_annotation_layout.py) | 筆記註解換行 | 指令 |
| [`checks/math/verify_note_math_layout.py`](checks/math/verify_note_math_layout.py) | 筆記公式排版 | 指令 |
| [`checks/math/verify_quantum_symbols.py`](checks/math/verify_quantum_symbols.py) | 量子物理符號與舊字形保留 | 指令 |
| [`checks/math/verify_simulator_symbols.py`](checks/math/verify_simulator_symbols.py) | 模擬器公式符號 | 指令 |

### 漢字與符號驗證

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`checks/han_symbols/verify_gao_floret.py`](checks/han_symbols/verify_gao_floret.py) | 吿、❖ 的字形與覆蓋率 | 指令 |
| [`checks/han_symbols/verify_han_you.py`](checks/han_symbols/verify_han_you.py) | 「憂」字輪廓修正 | 指令 |
| [`checks/han_symbols/verify_square_brackets.py`](checks/han_symbols/verify_square_brackets.py) | 全形方括號 | 指令 |

## 校樣

### 日文校樣

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`renderers/japanese/render_de_dakuten_clearance_proof.py`](renderers/japanese/render_de_dakuten_clearance_proof.py) | て、で 的濁點 | 指令 |
| [`renderers/japanese/render_do_base_clearance_proof.py`](renderers/japanese/render_do_base_clearance_proof.py) | と、ど 的字身與濁點 | 指令 |
| [`renderers/japanese/render_hiragana_master_v2_proofs.py`](renderers/japanese/render_hiragana_master_v2_proofs.py) | 第二版平假名手稿與衍生字 | 指令 |
| [`renderers/japanese/render_hiragana_metrics_proof.py`](renderers/japanese/render_hiragana_metrics_proof.py) | 平假名字面與基線 | 指令 |
| [`renderers/japanese/render_japanese_weight_proof.py`](renderers/japanese/render_japanese_weight_proof.py) | 日文字重校樣與共用範例文字 | 指令 |
| [`renderers/japanese/render_kana_bottom_alignment_proof.py`](renderers/japanese/render_kana_bottom_alignment_proof.py) | 假名與漢字底部對齊 | 指令 |
| [`renderers/japanese/render_kana_kanji_balance.py`](renderers/japanese/render_kana_kanji_balance.py) | 假名與漢字比例 | 指令 |
| [`renderers/japanese/render_kana_refinements_proof.py`](renderers/japanese/render_kana_refinements_proof.py) | 接筆與半濁點 | 指令 |
| [`renderers/japanese/render_kanji_odoru_optical_proof.py`](renderers/japanese/render_kanji_odoru_optical_proof.py) | 「踊」的字面比例 | 指令 |
| [`renderers/japanese/render_katakana_wo_junction.py`](renderers/japanese/render_katakana_wo_junction.py) | ヲ 的接筆 | 指令 |
| [`renderers/japanese/render_small_katakana_vowel_position_proof.py`](renderers/japanese/render_small_katakana_vowel_position_proof.py) | 小片假名母音位置 | 指令 |
| [`renderers/japanese/render_sokuon_position_proof.py`](renderers/japanese/render_sokuon_position_proof.py) | 促音 っ、ッ | 指令 |

### IPA 與西文校樣

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`renderers/ipa_latin/render_exclamdown.py`](renderers/ipa_latin/render_exclamdown.py) | 倒驚嘆號 ¡ | 指令 |
| [`renderers/ipa_latin/render_french_guillemets_proof.py`](renderers/ipa_latin/render_french_guillemets_proof.py) | 法文引號 « » | 指令 |
| [`renderers/ipa_latin/render_german_ipa_style.py`](renderers/ipa_latin/render_german_ipa_style.py) | 德語 IPA 筆形與字重 | 指令 |
| [`renderers/ipa_latin/render_german_quotes.py`](renderers/ipa_latin/render_german_quotes.py) | 德文高低引號 | 指令 |
| [`renderers/ipa_latin/render_ipa_length.py`](renderers/ipa_latin/render_ipa_length.py) | IPA 長音符號 ː | 指令 |
| [`renderers/ipa_latin/render_oe_proof.py`](renderers/ipa_latin/render_oe_proof.py) | Œ、œ 連字 | 指令 |
| [`renderers/ipa_latin/render_turned_a.py`](renderers/ipa_latin/render_turned_a.py) | 母音 ɐ、ə 和拉丁字形的辨識度 | 指令 |
| [`renderers/ipa_latin/render_turned_h.py`](renderers/ipa_latin/render_turned_h.py) | 音標 ɥ | 指令 |
| [`renderers/ipa_latin/render_umlaut_clearance.py`](renderers/ipa_latin/render_umlaut_clearance.py) | Ü、ü 的雙點間距 | 指令 |

### 數學與圖表校樣

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`renderers/math/render_figure_label_proof.py`](renderers/math/render_figure_label_proof.py) | 圖表標籤間距 | 指令 |
| [`renderers/math/render_math_refinement.py`](renderers/math/render_math_refinement.py) | 數學字形、帽號與分數線 | 指令 |
| [`renderers/math/render_note_math_proof.py`](renderers/math/render_note_math_proof.py) | 筆記公式排版 | 指令 |
| [`renderers/math/render_quantum_proof.py`](renderers/math/render_quantum_proof.py) | 量子符號校準 | 指令 |

### 漢字與符號校樣

| 檔案 | 用途 | 類型 |
| --- | --- | --- |
| [`renderers/han_symbols/render_han_you.py`](renderers/han_symbols/render_han_you.py) | 「憂」的修正前後 | 指令 |
