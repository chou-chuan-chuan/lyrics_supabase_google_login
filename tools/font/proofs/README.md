# 荃方位補寫體校樣

這裡收錄各次補字時保存的畫面。要查看目前字型的實際效果，可在專案根目錄執行 `python -m http.server 8000`，再開啟 [瀏覽器校樣](http://localhost:8000/tools/font/browser-proof.html)。

| 想檢查的項目 | 校樣 | 驗證紀錄 |
| --- | --- | --- |
| 漢字與符號 | [告、吿、❖](quanfangwei-gao-floret.png) · [憂](quanfangwei-han-you.png) | [1.051 補字](../reports/han-symbols/gao-floret.md) |
| 法語 | [鼻母音與連音](quanfangwei-french-ipa.png) · [引號](quanfangwei-french-guillemets.png) | [法語 IPA](../reports/ipa-latin/french-ipa.md) |
| 德語 | [IPA](quanfangwei-german-ipa.pdf) · [ɐ、ə](quanfangwei-turned-a.png) · [雙點](quanfangwei-umlaut-clearance.png) · [引號](quanfangwei-german-quotes.png) | [德語 IPA](../reports/ipa-latin/german-ipa.md) |
| 日文 | [46 字母稿](quanfangwei-hiragana-master-v2-full-46.png) · [假名與漢字](quanfangwei-kana-kanji-scale-balance.png) · [ヲ](quanfangwei-katakana-wo-junction.png) | [母稿驗證](../reports/japanese/hiragana-master-v2.md) |
| 數學 | [45 個符號](quanfangwei-quantum-glyphs.png) · [帽號與分數](quanfangwei-math-refinement.png) | [字形與定位](../reports/math/math-refinement.md) |
| 一般排版 | [自然文字](quanfangwei-natural-proof.png) · [基線與字距](quanfangwei-optical-proof.png) | [字形量測](quanfangwei-glyph-analysis.json) |

## 日文手稿存檔

1.025 改用第二版完整手寫母稿。[存檔目錄](archive/) 收錄換稿前的校樣與量測資料，方便比對筆形、字面與位置的演變。

| 版本 | 對照內容 |
| --- | --- |
| 1.010–1.014 | [手寫平假名](archive/quanfangwei-user-handwritten-hiragana-proof.png) · [特殊字形](archive/quanfangwei-special-japanese-1.012-proof.png) · [穩定版](archive/quanfangwei-stable-1.013-control-proof.png) · [字面調整](archive/quanfangwei-hiragana-optical-before-after-proof.png) |
| 1.015–1.020 | [視覺對齊](archive/quanfangwei-japanese-optical-alignment-proof.png) · [筆畫粗細](archive/quanfangwei-japanese-weight-before-after-proof.png) · [容](archive/quanfangwei-yong-alignment-proof.png) · [奥](archive/quanfangwei-oku-optical-alignment-proof.png) |
| 1.021–1.024 | [き](archive/quanfangwei-ki-proof.png) · [や與ゃ](archive/quanfangwei-hiragana-ya-redesign-proof.png) · [拗音](archive/quanfangwei-yoon-position-proof.png) · [手稿疊圖](archive/quanfangwei-handwriting-fidelity-proof.png) · [量測資料](archive/quanfangwei-handwriting-fidelity-metrics.json) |

[日文歷史校樣工具](../archive/japanese/README.md) 會讀取固定的歷史字型，並預設將結果寫入暫存目錄。其餘工具可能使用工作目錄中的字型並覆寫原校樣，重跑前請確認輸入版本與輸出位置。

[版本沿革](../HISTORY.md) · [驗證報告](../reports/README.md) · [建置工具](../README.md)
