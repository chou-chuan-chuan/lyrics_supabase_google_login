# 荃方位補寫體驗證報告

依主題查閱歷次補字的量測、瀏覽器測試與審閱紀錄。想看實際字形，請開啟[校樣索引](../proofs/README.md)。要查某一版改了哪些字，請看[版本沿革](../HISTORY.md)。

同一列的說明與數據可能來自不同次修訂。比對字型時，請以各檔記載的版本、commit 或 SHA-256 為準。標有 **†** 的檔案會由對應版本的驗證程式讀取，重跑時請避免覆寫原始紀錄。

部分報告保留當時的檔名與指令。要在目前的目錄中找同一支程式，請以檔名查閱 [Python 工具索引](../TOOLS.md)。

## IPA、變音符號與西文標點

| 項目 | 說明與測試紀錄 |
| --- | --- |
| 德語 IPA | [1.036 基準清單](ipa-latin/german-ipa-baseline.json) † · [補字與定位](ipa-latin/german-ipa.md) · [逐字形比對](ipa-latin/german-ipa-results.json) · [瀏覽器](ipa-latin/german-ipa-browser.json) |
| Ü、ü 雙點間距 | [1.040 報告](ipa-latin/umlaut-clearance.md) · [瀏覽器](ipa-latin/umlaut-browser.json) |
| 德文成對引號 | [1.041 報告](ipa-latin/german-quotes.md) · [瀏覽器](ipa-latin/german-quotes-browser.json) |
| ə、ɐ 的辨識度 | [1.042 報告](ipa-latin/turned-a.md) · [瀏覽器](ipa-latin/turned-a-browser.json) |
| ɥ 的字形與字寬 | [1.043 報告](ipa-latin/turned-h.md) · [瀏覽器](ipa-latin/turned-h-browser.json) |
| 法語 IPA、鼻母音與連音 | [1.049 報告](ipa-latin/french-ipa.md) |
| 法文引號 « » | [1.031 報告](ipa-latin/french-guillemets.md) · [量測](ipa-latin/french-guillemets.json) |
| 倒驚嘆號 ¡ | [1.044 報告](ipa-latin/exclamdown.md) |

## 日文假名與漢字

| 項目 | 說明與測試紀錄 |
| --- | --- |
| 字元覆蓋率 | [日文覆蓋率](japanese/japanese_coverage.md) · [逐字資料](japanese/japanese_coverage.json) |
| 歌詞中的漢字 | [缺字檢查](japanese/japanese_kanji_missing.md) · [掃描結果](japanese/japanese_kanji_missing.json)。當次未找到可掃描的歌詞檔。 |
| 筆形、辨識度與字重 | [原字型筆觸](japanese/kana_style_analysis.md) · [目視審閱](japanese/japanese_visual_review.md) · [調整前](japanese/japanese_weight_audit.before.json) · [調整後](japanese/japanese_weight_audit.json) |
| 平假名手稿 | [1.011 手稿範本](japanese/user_handwritten_hiragana_template.md) · [1.025 第二版母稿](japanese/hiragana-master-v2.md) · [驗證紀錄](japanese/hiragana-master-v2-validation.json) |
| 平假名字面與基線 | [1.025 量測方法](japanese/hiragana-standard-metrics.md) · [JSON](japanese/hiragana-standard-metrics.json) · [CSV](japanese/hiragana-standard-metrics.csv) |
| 假名與漢字的比例 | [1.026 報告](japanese/kana-kanji-scale-balance.md) · [量測](japanese/kana-kanji-scale-balance.json) † |
| 假名與漢字的底部對齊 | [1.027 報告](japanese/kana-bottom-alignment.md) · [量測](japanese/kana-bottom-alignment.json) † |
| て、で 的濁點間距 | [1.027 報告](japanese/de-dakuten-clearance.md) · [量測](japanese/de-dakuten-clearance.json) † |
| と、ど 的字面與濁點 | [1.030 報告](japanese/do-base-clearance.md) · [量測](japanese/do-base-clearance.json) † |
| 奥、踊 的視覺對齊與大小 | [奥 的量測](japanese/oku-optical-alignment.json) · [踊 的報告](japanese/kanji-odoru-optical-size.md) · [踊 的量測](japanese/kanji-odoru-optical-size.json) † |
| 促音與小片假名母音 | [1.032 っ、ッ](japanese/sokuon-position.md) † · [1.035 ァィゥェォ](japanese/small-katakana-vowel-position.md) † |
| 接筆與半濁點 | [1.036 マ、ス 與半濁點](japanese/kana-refinements.md) † · [1.045 ヲ](japanese/katakana-wo-junction.md) |

## 數學符號與筆記排版

| 項目 | 說明與測試紀錄 |
| --- | --- |
| 量子物理符號 | [1.033 補字報告](math/quantum-symbols.md) · [驗證結果](math/quantum-symbols.json) |
| 筆畫、帽號與分數中線 | [1.034 報告](math/math-refinement.md) · [字形量測](math/math-refinement.json) · [排版校樣數據](math/math-layout-proof.json) |
| 筆記整合 | [公式與頁面](math/note-math-layout.json) · [圖表標籤間距](math/figure-label-clearance.json) |

## 漢字與裝飾符號

| 項目 | 說明與測試紀錄 |
| --- | --- |
| 憂 | [1.046 移除多餘斜線](han-symbols/han-you.md) |
| 吿、❖ | [1.051 補字與驗證](han-symbols/gao-floret.md) |

## 查找舊路徑與重現結果

- 舊路徑 `tools/font/reports/<檔名>` 保留原檔名，依上表加上主題目錄即可。受歷史版本逐位元比對的 [build_kana.py](../japanese/build_kana.py) 註解中，兩份舊報告都在 [japanese/](japanese/)。
- 早期日文報告保留原始程式名稱。重跑校樣或字組驗證時，請參考[舊指令對照](../archive/japanese/README.md)。
- 舊版報告中的 GitHub 連結固定在當時的 commit。要重現某次量測，請在該版本的獨立工作目錄執行當時的程式。驗證目前版本請依照[建置與驗證說明](../README.md)操作。
