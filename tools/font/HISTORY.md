# 荃方位補寫體版本沿革與校樣

各節記錄該次發行的字形、量測值與驗收方式。初期手稿和中間版本可供比較，現行建置依據請見[建置工具](README.md)、[字形清單](glyph_manifest.json)和[修改紀錄](../../assets/fonts/quanfangwei-supplement/MODIFICATIONS.md)。

[回到網站說明](../../README.md) · [Python 工具索引](TOOLS.md) · [校樣索引](proofs/README.md) · [驗證報告](reports/README.md)

## 近期補字與標點

### 1.051 — 補上「吿」與「❖」

「吿」保留獨立編碼，顯示時與「告」同形、同寬。「❖」由四枚縮小的手寫菱形組成。[字樣對照](proofs/quanfangwei-gao-floret.png)｜[驗證紀錄](reports/han-symbols/gao-floret.md)

### 1.049 — 法語音標

補上 ɑ、ɲ 與連音符 ‿，四個鼻母音 ɑ̃、ɛ̃、ɔ̃、œ̃ 共用原字型的手寫波浪符。[驗證紀錄](reports/ipa-latin/french-ipa.md)

### 1.048 — 天文公式符號

修整根號的水平接點，新增原生下標 ⱼ、ₖ、ₚ 與太陽符號 ☉。

### 1.047 — 全形中括號修整

將 `［］` 的原手寫輪廓縮至 82% 並置中，字格與全形小括號同寬，括號左右增加留白。ASCII 中括號與小括號不變。

### 1.046 — 「憂」多餘斜線修正

移除 U+6182 輪廓中伸出字格的控制點，保留原有手寫筆畫、字距與垂直原點。[前後樣張](proofs/quanfangwei-han-you.png)、[驗證紀錄](reports/han-symbols/han-you.md)。

### 1.045 — 片假名「ヲ」右上接筆修正

將 `ヲ`（U+30F2）的右側主筆延伸到第一條橫筆右端，形成自然、連續的右上接點，避免在小尺寸看成 `ラ`；下方橫筆、主筆後半曲線與 960-unit advance 保留。[樣張](proofs/quanfangwei-katakana-wo-junction.png)、[QA 報告](reports/japanese/katakana-wo-junction.md)。

### 1.044 — 補齊倒驚嘆號

新增 `¡`（U+00A1，INVERTED EXCLAMATION MARK），將字型原有 `!` 旋轉 180° 製成，保留手寫輪廓、字高、字距及點與主筆間距；其餘字形與排版表保留。[樣張](proofs/quanfangwei-exclamdown.png)、[QA 報告](reports/ipa-latin/exclamdown.md)。

### 1.043 — 補齊 ɥ

新增 `ɥ`（U+0265，倒置 h），直接旋轉字型原有 `h` 製成，保留手寫筆觸與字距；支援既有組合符號定位，其餘字形保留。[樣張](proofs/quanfangwei-turned-h.png)、[QA 報告](reports/ipa-latin/turned-h.md)。

### 1.037 至 1.042 — 德語 IPA、引號與變音符號

| 版本 | 調整內容 | 校樣與驗證 |
| --- | --- | --- |
| 1.042 | 以原生 e 旋轉重製 ə，調整 ɐ 上方字腔與短尾。 | [母音](reports/ipa-latin/turned-a.md) |
| 1.041 | 以低引號 „ 的原始輪廓製作高引號 “ 和 ”。 | [引號](reports/ipa-latin/german-quotes.md) |
| 1.040 | 上移 Ü、ü 的雙點 30 個字型單位，並同步調整分解形式。 | [雙點間距](reports/ipa-latin/umlaut-clearance.md) |
| 1.039 | 將長音符號 ː 的寬、高分別縮至 48%、65%，保留字距。 | [長音校樣](german-ipa-proof.html) |
| 1.038 | 加粗 13 個音標，微調 7 個音標的傾斜。 | [筆畫](reports/ipa-latin/german-ipa.md) |
| 1.037 | 補上 19 個基礎德語 IPA 碼位，以 GPOS 定位 U+0329、U+032F。 | [原始清單](reports/ipa-latin/german-ipa-baseline.json) |

## 假名、數學與法語符號

- **1.036** 修整 マ、ス 的接筆與半濁點間距。[驗證紀錄](reports/japanese/kana-refinements.md)
- **1.035** 調整小片假名母音的左下位置。[驗證紀錄](reports/japanese/small-katakana-vowel-position.md)
- **1.034** 調整 ∑、∇、∏ 的筆畫粗細與帽號位置，設定分數軸線。[驗證紀錄](reports/math/math-refinement.md)

### 1.033 — 量子物理數學符號

P0–P3 全部 **45 個碼位**原生支援；10,467 個既有 glyph 的輪廓 bytes、字寬與垂直 metrics 完全不變。新增 cmap／coverage 稽核、原生字型校準頁與完整回歸比對。[45 字校準圖](proofs/quanfangwei-quantum-glyphs.png)、[公式混排](proofs/quanfangwei-quantum-context-40.png)、[版本／雜湊／驗證報告](reports/math/quantum-symbols.md)。

### 1.032 — 促音假名靠左下定位

`っ` 平移 **(-107,-138)**、`ッ` 平移 **(-155,-88)**，使 final ink anchor 與已審核的 `ゃゅょ／ャュョ` 同為 **(180,-32)**。保留既有尺寸、拓撲、筆壓與 **960-unit advance**；`つ／ツ`、其他所有小假名及全域 bottom alignment 不變。[可見字格校樣](proofs/quanfangwei-sokuon-cell-position.png)、[20／32／64／192 px 前後比較](proofs/quanfangwei-sokuon-before-after.png)、[量測與驗證報告](reports/japanese/sokuon-position.md)。

### 1.031 — 法文雙角引號

新增原生 `« »`，使 `et pleins d’ennuis, personne ne murmure « je t’aime »` 全句使用荃方位手寫字型。來源字型缺少 `« » ‹ ›`，因此僅由原始 `< >` 輪廓組成 compact 雙角引號；沒有使用外部字型 outline，既有 glyphs 全部不變。[16／20／32／64／192 px 校樣](proofs/quanfangwei-french-guillemets.png)、[來源與驗證報告](reports/ipa-latin/french-guillemets.md)。

### 1.030 — 縮小「と」並拉開「ど」的濁點間距

standalone `と` 繞水平中心與固定 `yMin=-14` 作 **0.98 等比縮小**；`ど` 內的無 Unicode mapping helper `uni3068.qfwDoBase` 再縮為新版 `と` 的 **0.92**，相對 1.029 原字身的有效比例為 **0.9016**。兩者皆保留 960 advance 與底線；共用 dakuten 設計、anchor 與 `(708,-160)` 位置不變。`ど` 的最短輪廓間距由 `54.800 → 78.800 units`（20 px 約 1.54 px），無 embolden。[量測與驗證報告](reports/japanese/do-base-clearance.md)、[20／32／64／192 px CURRENT／A／B／C／FINAL 校樣](proofs/quanfangwei-do-base-clearance.png)。

### 1.029 — 「ど」的濁點間距

獨立調整「ど」的字身，讓濁點與下方筆畫保有空隙。1.030 再微調字身比例。[間距校樣](proofs/quanfangwei-do-base-clearance.png)

### 1.028 — 漢字「踊」

將「踊」（U+8E0A）等比放大 1.208475 倍，高度 713，字底 −14，字寬 826。[量測報告](reports/japanese/kanji-odoru-optical-size.md)

### 1.027 — 假名與漢字的字底對齊

保留 Version 1.026 已驗收的大小與全部手寫結構，將假名系統整體向下平移 **56 units**。沿用同一組 59 個 Han 與各 46 個基本假名；Han median ink bottom 為 `−14`，合併假名為 `41.5`，實測差 `−55.5` 取整數 `−56`。比較 `−64／−56／−48` 後選定 `−56`；平假名字底中位數 `44.5 → −11.5`，片假名 `41 → −15`，Han 完全不動。

平假名 scale `0.894078195335`、片假名 scale `0.946843040146` 保持不變。最終 TrueType 座標只加 `(0,−56)`，不再縮放或重新取整；字寬、字高、筆壓、x 座標與 960-unit advance 均不變。小假名、iteration、長音與濁點／半濁點一起移動；六個 yōon 的左下 ink anchor 由 `(180,24)` 隨全體移至 `(180,−32)`，相對位置與兩格結構不變。GPOS 的 base／mark anchors 同步平移，再對 `て` 加入上述局部間距修正，預組合與分解組合位置一致。

[整體位移階段的 32 px 前後 proof](proofs/quanfangwei-kana-bottom-alignment.png)、[20 px](proofs/quanfangwei-kana-bottom-alignment-small.png)、[64 px](proofs/quanfangwei-kana-bottom-alignment-large.png)、[字底輔助線](proofs/quanfangwei-kana-bottom-alignment-guides.png)與[完整量測／驗證報告](reports/japanese/kana-bottom-alignment.md)記錄候選值、頂部位置、small kana、yōon 和 marks 檢查。所有 Han（含 `壁／堅`）、Latin／French／German、全域 ascent／descent／line metrics 不變；沒有 CSS／JS workaround、SQL／migration 或 production DB 修改。

Version 1.025 的[主要 41 字手寫稿](references/hiragana-maintainer-master-v2.png)及[補充 na-row 手寫稿](references/hiragana-maintainer-master-v2-na-row.png)仍是完整 Master v2 authority，全部 source points、topology、reference hashes 及逐字 optical transforms 不變。[1.026 大小比例報告](reports/japanese/kana-kanji-scale-balance.md)保留為已驗收的大小基準，[1.025 revision report](reports/japanese/hiragana-master-v2.md)與[absolute metric report](reports/japanese/hiragana-standard-metrics.md)保留為歷史紀錄。

Version **1.027** 同時包含局部 `て／で` 濁點間距修正：`て` 專用 anchor offset 由 `+17 → +82`，在既有 anchor scale 後相當於只把它的濁點上移 58 units。最短輪廓間距由 7.81 增至 51.225 units（20 px 約 1 px）；`て` 本體、共用濁點、其他濁音與整體 −56 位移完全不變。預組合 `で` 與分解 `で` 共用相同位置。[量測報告](reports/japanese/de-dakuten-clearance.md)與[20／32／64／192 px 專用校樣](proofs/quanfangwei-de-dakuten-clearance.png)。

### 1.026 — 假名與漢字的相對大小

以漢字的字面高度為基準，調整平假名和片假名在同一行的大小。[混排校樣](proofs/quanfangwei-kana-kanji-scale-balance.png) · [量測報告](reports/japanese/kana-kanji-scale-balance.md)

### 1.025 — 平假名手寫母稿第二版

整合主稿 41 字與な行 5 字，重建 46 個基本平假名及其衍生字形。[完整字表](proofs/quanfangwei-hiragana-master-v2-full-46.png) · [驗證報告](reports/japanese/hiragana-master-v2.md)

## 拉丁字母與組合符號

- `¡` U+00A1 / `exclamdown`：以原始 U+0021 `exclam` 繞 advance 與 ink 中心旋轉 180°；不縮放或修改控制點，保留 215-unit advance、402-unit ink height 與 120-unit 點距。
- `«` U+00AB / `guillemotleft`、`»` U+00BB / `guillemotright`：只由原始 `<` / `>` 手寫 components 組成，327-unit advance，無外部字型 outline。

- `¿` U+00BF INVERTED QUESTION MARK：以原始 U+003F `question` 旋轉 180°，再做 +3 x／-12 y 的位置修正及 8 units 的點距微調；來源問號輪廓與 advance 未改。
- `Ç` U+00C7 LATIN CAPITAL LETTER C WITH CEDILLA：由完全未改形的原始 U+0043 `C` 與新增的 U+00B8 `cedilla` 組成；原字型沒有 cedilla，精修版使用原始 U+003B `semicolon` 的下方手寫尾筆，經非等比縮放與 -7° 旋轉後置於 C 的光學中心。
- `ç` U+00E7 LATIN SMALL LETTER C WITH CEDILLA：由完全未改形的原始 U+0063 `c` 與同一精修 U+00B8 `cedilla` 組成；cedilla 位移 `+81 x / +10 y`，保持原始 c 的 advance 與 side bearings。
- `◌̧` U+0327 COMBINING CEDILLA（glyph name：`uni0327`）：identity component 共享 U+00B8 `cedilla` 的精修輪廓，advance width 為 0。保留原始 GPOS/GDEF，並在既有 `mark` feature 附加 MarkBasePos lookup；C/c base anchors 分別為 `<221 91>`／`<176 101>`，mark anchor `<95 91>`，重現預組合 `Ç`／`ç` 的位置與 26-unit gap。因此字型同時原生支援 `Ç`／`Ç` 及 `ç`／`ç`，不需全域 NFC normalization。
- `Œ` U+0152 LATIN CAPITAL LIGATURE OE（glyph name：`OE`）：Version 1.021 新增的衍生補寫字元，只以原始大寫 `O`／`E` identity components 建構。兩者保持原生 cap-height、baseline 與 stroke weight，`E` 依 `O` 實測 ink width 向左重疊 10%；`Œuvre`／`ŒUVRE` 不再依賴 serif/system fallback。
- `œ` U+0153 LATIN SMALL LIGATURE OE（glyph name：`oe`）：同版新增，只以原始小寫 `o`／`e` identity components 建構。兩個來源輪廓維持原生比例與 baseline，`e` 依 `o` 的實測 ink width 向左重疊 10%，advance 由 final ink bounds 與來源 side bearings 決定；針對 `cœur`、`sœur`、`œuvre`、`bœuf`、`vœu` 做光學間距驗收。兩個 OE 連字皆沒有使用外部字型 outline，也沒有 CSS fallback 或 JavaScript 文字替換。

第一版的 `¿` 是未做視覺校正的機械旋轉，第一版 cedilla 則只是將逗號向下移，因此分別有句首高度偏高、點距僵硬，以及 cedilla 偏小、像黏上的逗號等問題。現在的建置腳本把 optical correction 寫成固定 font-unit 參數，可從官方原始 TTF 重現；自動測試會檢查留白、中心、間距、碰撞與裁切，但筆勢是否自然仍需配合多尺寸 proof 人工判斷。

German coverage（Version 1.005）：`Ä Ö Ü`、`ä ö ü`、`ß ẞ`、U+00A8 DIAERESIS 與 U+0308 COMBINING DIAERESIS。官方原字型原本已有六個 Umlaut composite、`uni0308` 與對應 GPOS anchors，當時衍生版完整保留，1.040 後僅調整 Ü／ü 雙點的垂直間距；本版新增 spacing `dieresis`。依最新提供的字母表參考，ß 與 ẞ 改採原字型 U+03B2 `beta` 的連續手寫輪廓語言：小寫保留原生比例，大寫縮短 descender 並調至 capital zone。兩個德文字元仍有獨立 cmap，U+03B2 沒有被修改，也沒有使用外部字型輪廓。預組合與分解 Umlaut 均由字型原生支援，不使用全域 NFC normalization。

## 日文手寫字形與中日混排

### 初期假名設計及校準

同一組 `QuanFangweiSupplementScript-Regular.ttf`／`.woff2` 現在支援現代日文基本平假名、片假名、小假名、濁音、半濁音、U+3099／U+309A combining marks、U+309B／U+309C spacing marks、長音、middle dot、iteration marks 與指定的常用日文標點。預組合與分解序列（例如 `が`／`が`、`ぱ`／`ぱ`、`ガ`／`ガ`、`パ`／`パ`）共用同一 mark contour 與 GPOS anchor delta，不靠 JavaScript NFC normalization。

Version 1.007 針對第一版 proof 中辨識度不足的假名重新設計標準現代字形骨架：`の` 改為有清楚開口與內收尾筆的單筆旋線，`お`、`ぬ`、`ふ`、`み`、`む`、`め`、`も`、`ゆ`、`る`、`ろ`、`を` 重新整理 counter 與交叉關係，並加強 `シ／ツ`、`ソ／ン` 在小字尺寸的方向差異。輪廓仍由 repository 內原創中心線重建，沒有複製外部日本字型。

Version 1.008 以使用者提供的標準手寫五十音表作為字形結構、開口與比例模板，但不 trace 或嵌入圖片輪廓。實測原版本的平假名／片假名 median optical center 比中文字高約 145 font units；本版在 deterministic build 階段將所有假名下移 145 units、中央日文符號下移 120 units，並把 dakuten／handakuten 的 GPOS base anchor y 從 835 同步調為 690。中文、平假名與片假名現在使用同一 baseline 時不需 CSS offset，混排不再出現日文字往上飄。

Version 1.009 重新設計完整現代平假名的原創 center-line source，依使用者提供的手寫五十音表校對辨識骨架與字面比例，但不描摹 raster edge。`さ` 與 `ち` 改用明確分離的下段結構；`の` 改為斜入、左側回環、右側長收筆，不再像英文字母 O 或雙圈螺旋。新增 [quanfangwei-hiragana-redesign-proof.png](proofs/quanfangwei-hiragana-redesign-proof.png)，以 120 px 字格與 48 px 歌詞混排逐字驗收。

Version 1.010 以專案維護者本人提供的手寫稿作為實際 SVG 來源：來源圖中的 43 個基本平假名經分格、輪廓清理與固定座標正規化後保存為版本化 SVG。Version 1.011 再將完整 46 個現代基本平假名整理成 per-glyph center-line branches，由既有 variable-width handwriting renderer 產生最終輪廓。

假名輪廓是 repository 內原創、可版本控制的 center-line source，使用與辰宇落雁體約 51 font-unit 筆畫相符的 variable-width renderer 重建；端點、曲率、傾斜、重心與小假名 optical scale 均逐字調整。濁點參考原字型的 quotation-like short strokes、apostrophe、semicolon 與中文點筆；半濁點參考原字型 `。`、`口`、`日` 等手寫圈／框形筆勢。沒有載入、trace、skew 或複製 Noto、Yu Gothic、Meiryo、Hiragino 或任何其他外部日本字型輪廓。

日文漢字目前以 Unicode shared code point 沿用既有辰宇落雁中文字形；Phase 1 不新增大規模 `locl JAN`，以免破壞繁體中文。Japanese-specific glyph variants 是 future work。

Known limitations：Phase 1 不保證所有 Jōyō Kanji 的日本字形變體、vertical Japanese typesetting、ruby annotation typography、complete Ainu katakana extensions、historical kana、half-width katakana 或每一種 Japanese punctuation variant；但一般現代日文歌曲的假名部分應完整顯示。Phase 2 將依本機 TXT／LRC／JSON 歌詞 audit 的頻率補足實際缺少漢字，並評估 regional variants。

### 1.013 — 穩定版手稿

- `USER_HANDWRITING_REFINED` 保存完整 46 個已接受的現代平假名手寫結構。
- `懐`、`々`、`夕` 在 1.013 使用穩定來源字形；`気`／`付` 的既有混排對齊保留。

### 1.014 — 字面比例與日文特殊字形

- 全部 46 個平假名只做拓撲保持的 optical scale／translation；所有小平假名由 normalization 後的大字縮小。
- `懐` 使用原生 `懷` 上／左結構加原生 `衣` 下部；`々` 使用已連接缺口的專用中心線；`夕` 不變。

Version 1.014 以穩定版 1.013 的 `USER_HANDWRITING_REFINED` 為不可替換基準，只在外層逐字套用等比例 optical scale／translation；`を` 縮小、`る` 放大，並審查全部 46 字。所有小平假名均由 normalization 後的大字以 0.72 比例衍生，包含 `ゃ←や`，不另換回舊假名骨架。

U+61D0 `懐` 結合辰宇落雁體原生 `懷` 的上／左結構與原生 `衣` 的下部輪廓；`衣` 只作等比例縮放與定位。U+3005 `々` 使用 project-local center-lines 並將右側缺口連起；U+5915 `夕` 完全不改。主要驗收圖為 [quanfangwei-hiragana-optical-before-after-proof.png](proofs/archive/quanfangwei-hiragana-optical-before-after-proof.png)、[quanfangwei-small-kana-ya-proof.png](proofs/archive/quanfangwei-small-kana-ya-proof.png)、[quanfangwei-user-japanese-specials-proof.png](proofs/archive/quanfangwei-user-japanese-specials-proof.png) 與 [quanfangwei-user-japanese-mixed-proof.png](proofs/archive/quanfangwei-user-japanese-mixed-proof.png)。

### 1.015 — 日文字形對齊

- U+3059 `す` 只在既有 outer optical layer 增加水平字面寬度並重新置中；`USER_HANDWRITING_REFINED` 的筆畫與 point topology 不變。
- U+604B `恋`、U+54C0 `哀`、U+5967 `奧`、U+512A `優`、U+5BC4 `寄` 使用保留 source drawing 的 derived copies，逐字縮放與置中；原始 glyph 仍保留且 advance 不變。U+5965 `奥` 在 Version 1.015 尚未修改，Version 1.020 採用以瀏覽器 WOFF2 驗收的獨立 non-uniform optical derived copy。
- 目前沒有 `locl JAN`，上述 Han codepoint 在中文與日文共用 cmap；本版不擴張為大規模 regional-variant 系統。

### 1.016 — 微調「け」與「う」

- U+3051 `け` 只在 outer optical layer 調整為 `scale_x=1.06／scale_y=1.00` 並平移 `+28 x / -26 y`，權威手寫拓撲不變。
- U+3046 `う` 只以既有 optical center 調至 `scale_x=1.12／scale_y=1.08` 並向下平移 `20 units`，不重畫或替換 center-line。
- U+3053 `こ` 只在 outer optical layer 向右平移 `28 units`，尺寸與權威手寫拓撲不變。
- U+5909 `変` 沿用 shared-Han derived optical copy，保留原生 drawing 與 advance，等比縮小至 `0.80`、`dx +19.25`、`dy +35`，並在 derived outline 上以 `8 units` boundary embolden 補償縮小後的筆重。
- U+308F `わ` 依維護者本次提供的結構參考重寫為兩筆 project-local center-line，最終輪廓仍由現有 QuanFangwei variable-width handwriting engine 產生；不嵌入或描摹 raster 邊緣。小字 `ゎ` 由新版 `わ` 以 0.72 比例衍生後，再額外平移 `+14 x / -14 y`（視覺向右下）。
- 其餘 42 個大平假名與已驗收的 `す／恋／哀／奧／優／寄／懐／々` 均不修改。

### 1.017 — 調整日文筆畫粗細

- 使用 16／20／24／32／48／72／96 px、4× supersampling 與固定 alpha threshold 比對官方辰宇落雁 Han reference 的 horizontal／vertical effective stroke weight 與 ink density。
- 新增 pressure-only normalization layer，只比例調整 `width`、`start_width`、`end_width`；大平假名 ×1.10、小平假名繼承 ×1.10、片假名 ×1.14、dakuten ×1.10、handakuten ×1.20、長音 `ー` ×1.10。
- 46 個 `USER_HANDWRITING_REFINED` points、stroke count、topology hash，以及現有 per-glyph optical scale/dx/dy 全部保持不變。`ゝ ゞ ヽ ヾ`、`々`、`・`、`〆` 與 source-derived Han 不加粗。
- Deterministic audit／verifier：[`audit_japanese_weight.py`](metrics/audit_japanese_weight.py)、[`verify_japanese_weight.py`](checks/japanese/verify_japanese_weight.py)。人工 proof：[quanfangwei-japanese-weight-before-after-proof.png](proofs/archive/quanfangwei-japanese-weight-before-after-proof.png)。

### 1.018 — 漢字「容」

- U+5BB9 `容` 保留官方辰宇落雁來源 drawing，shared code point 只改映射到獨立 derived copy。
- Derived copy 使用 `scale_x=1.00`、`scale_y=1.00`、`dx=+19.45`、`dy=+35`；advance 872 不變。因 outline 平移，LSB／RSB 由來源的 85／126 改為 104／107。
- 不修改其他 Han，也不修改 `USER_HANDWRITING_REFINED` 46 平假名 topology。
- Proof：[quanfangwei-yong-alignment-proof.png](proofs/archive/quanfangwei-yong-alignment-proof.png)；verifier：`(cd tools/font && python -m checks.japanese.verify_yong_alignment)`。

### 1.020 — 漢字「奥」

- U+5965 `奥` 保留官方辰宇落雁 source drawing，shared code point 映射到獨立 derived optical copy；原始 `uni5965` drawing 與 glyph-order prefix 不變。
- U+5967 `奧` 是主要視覺 reference：bounds `(122,-53,668,761)`、ink `546×814`、center `(395,354)`、advance 790、LSB／RSB 122／122。其他 Han sample 只作 secondary context。
- Derived copy 使用 non-uniform `scale_x=0.921976`、`scale_y=0.855348`、`dx=+9`、`dy=+34.5`，再套用 4-unit boundary embolden；advance 790。Final bounds 約 `(122.75,-53,668,760.75)`、ink `545.25×813.75`、center `(395.375,353.875)`，LSB／RSB 122／122，與 authoritative `奧` 的 `546×814`、center `(395,354)`、LSB／RSB 122／122 僅剩 TrueType rounding 差異。
- 不修改其他 Han、平假名、片假名或 stroke-weight layer。瀏覽器正式 WOFF2 proof `tools/font/oku-browser-proof.html` 是視覺驗收依據；Pillow PNG 僅作診斷。Verifier：`(cd tools/font && python -m checks.japanese.verify_oku_optical_alignment)`。

### 1.021 至 1.022 — 手寫き與や

- `き` U+304D HIRAGANA LETTER KI：Version 1.021 依維護者新提供的手寫 PNG 作為 authoritative structural reference，明確替換舊 12-branch source topology，改為兩個 crossing crossbars、一個長下行斜筆與一個分離下方曲橫筆的 4-stroke center-line；混排 QA 後保留 0.96 scale 並光學右移 24 units。Raster 不直接安裝，final outline 仍由既有 variable-width renderer 產生；`ぎ` U+304E 自動繼承新版 `き` + 原有 dakuten，未使用外部日本字型 outline。
- `や` U+3084 HIRAGANA LETTER YA：Version 1.022 以維護者新提供的手寫 PNG 為 authoritative structural reference，將舊 7-branch topology 替換為 compact hooked cross-stroke、分離 upper mark 與長斜下行筆的 3-stroke center-line。`ゃ` U+3083 仍由 normalized `や` 以 0.72 scale 衍生，不維護獨立骨架；已驗證常見 yōon 組合。PNG 不直接安裝，未使用外部日文字型 outline。

### 1.023 — 拗音與中日混排

- `ゃゅょ`／`ャュョ` 保留原有 0.72 scale 與筆畫 topology，只在 scale 後套用六字專用 translation，將 ink 移向各自 960-unit cell 的左下光學位置。
- `やゆよ`／`ヤユヨ` 的來源輪廓不變；非 yōon 小假名 `ぁぃぅぇぉっゎゕゖ／ァィゥェォッヮヵヶ` 的大小、位置、metrics 與 outline 不變。
- 這是字型輪廓在自身 glyph cell 內的定位，不是 ligature、negative advance、pair-specific kerning 或 CSS／JavaScript workaround；未使用外部日文字型 outline。
- Proof：[quanfangwei-yoon-position-proof.png](proofs/archive/quanfangwei-yoon-position-proof.png)、[quanfangwei-yoon-cell-diagnostic.png](proofs/archive/quanfangwei-yoon-cell-diagnostic.png)、[quanfangwei-yoon-before-after-proof.png](proofs/archive/quanfangwei-yoon-before-after-proof.png)；[現行字組檢查](archive/japanese/README.md#平假名字組驗證)使用 `--case yoon_position`。
- 同版另有獨立授權的 `お` source-topology revision：維護者手寫 reference 取代舊 8-branch source，`ぉ` 由新 source 以普通小假名路徑重建，不進入 `YOON_SMALL_KANA_OFFSETS`。Proof：[quanfangwei-hiragana-o-proof.png](proofs/archive/quanfangwei-hiragana-o-proof.png)；[現行字組檢查](archive/japanese/README.md#平假名字組驗證)使用 `--case o`。
- `壁`、`堅` 另各自使用 scale 1.00、dx 0 的 source-preserving optical copy；Version 1.024 再把 dy 調至 +97／+55，只修正混合 CJK 行文字中過低的位置。source glyph 仍完整保留，未改輪廓 topology、advance、全域 baseline 或 line metrics。Proof：[quanfangwei-cjk-vertical-alignment-proof.png](proofs/archive/quanfangwei-cjk-vertical-alignment-proof.png)；verifier：`(cd tools/font && python -m checks.japanese.verify_cjk_vertical_alignment)`。

### 1.024 — 依手稿修整假名與漢字

直接量測維護者黑色手寫外框的比例、筆寬與 medial skeleton，再由既有 variable-width renderer 統一為辰宇落雁體筆壓／圓角／收筆。除重修 `お`、局部調和 `す`、新 `う` 外，同版以新 reference sheets 明確替換 `あ／い／さ／き／と／り`；新版 `き` 明確 supersede Version 1.021。`ぁ／ぃ／ぅ／ぉ` 走一般 0.72-scale 小假名路徑，`ざ／ぎ／ど／ず／ゔ` 繼承新版 base 與既有 dakuten；只有 `ゃゅょ／ャュョ` 使用 yōon lower-left offset。`壁／堅` 的 dy 分別由 `+45／+35 → +97／+55`，兩字 bottom 同為 `-15`。沒有全域平假名字重、CJK baseline 或外部日文字型 outline 變更。

- `お／あ／い／う／さ／き／と／り` 以 `maintainer_photo_sources.py` 保存原圖座標的人工筆畫採樣，單一等比例縮放到字格，保留原字比例、間距、交叉與彎折。八字均採 identity optical transform，最終 outline 經既有筆觸 renderer 生成。
- `ぉ` 從新版 normalized `お` 以 0.72 scale／shared `(0,-12)` 重建，仍不使用 yōon offset。
- `す` 保留既有兩筆 points 與 optical transform，只將 crossbar end `27 → 32`、main tail `22 → 33`，避免局部過細又不使全字過粗；大平假名共同 ×1.10 weight layer 未改。`ず` 共用新版 `す` 與原 dakuten component placement。
- `う` 採 `[4,15]` 兩筆 source，保留原圖窄長比例，取消舊 x/y 不同比例光學拉伸；`ぅ` 走一般 0.72 scale／shared `(0,-12)`；`ゔ` 共用新版 base 與原 `uni3099`，bounds-derived dakuten x=618、y=-125。
- `あ／い／さ／き／と／り` 直接以新維護者 reference sheets 的黑色外框作幾何依據，量測外框後建立乾淨 center-lines，再由 renderer 套用專案筆觸。`あ／い／さ／き／と／り` 分別為 3／2／3／4／2／2 strokes，皆使用 identity optical transform；新版 `き` 明確取代 Version 1.021。`ぁ／ぃ` 是普通小假名衍生，`ざ／ぎ／ど` 共用原 dakuten，`きゃ／きゅ／きょ`、`ぎゃ／ぎゅ／ぎょ`、`りゃ／りゅ／りょ` 保留兩個獨立 full-width Unicode cells。
- `壁／堅` 保留原 drawing、advance 與 x placement，只將 dy `+45／+35 → +97／+55`；final bounds `(90,-15,796,849)`／`(84,-15,742,764)`，bottom 對齊。沒有全域 CJK baseline／line metrics 變更。
- 原圖忠實度 proof：[quanfangwei-handwriting-fidelity-proof.png](proofs/archive/quanfangwei-handwriting-fidelity-proof.png) 並排原圖、前次 PR、新 TTF 與疊圖，僅使用等比例對齊。Ink overlap 是輪廓診斷而非主觀相似度；[`verify_handwriting_fidelity.py`](checks/japanese/verify_handwriting_fidelity.py) 比較八個 base／八個衍生字以外的所有 outlines 和 metrics。
- 其他 proof：[quanfangwei-hiragana-o-proof.png](proofs/archive/quanfangwei-hiragana-o-proof.png)、[quanfangwei-hiragana-su-proof.png](proofs/archive/quanfangwei-hiragana-su-proof.png)、[quanfangwei-hiragana-u-proof.png](proofs/archive/quanfangwei-hiragana-u-proof.png)、[quanfangwei-hiragana-maintainer-batch-proof.png](proofs/archive/quanfangwei-hiragana-maintainer-batch-proof.png)、[quanfangwei-cjk-vertical-alignment-proof.png](proofs/archive/quanfangwei-cjk-vertical-alignment-proof.png)，位於 `tools/font/proofs/`。

## 來源與校樣驗證

「荃方位補寫體」（`QuanFangwei Supplement Script`）由本專案獨立補寫，在網站中註冊為 `QuanFangwei Supplement Web`。原作的保留字型名稱「辰宇落雁」與「Chenyuluoyan」歸原作者所有。原作檔案、著作權與授權條款可在專案內查閱。[官方來源](https://github.com/Chenyu-otf/chenyuluoyan_thin) · [原作 TTF](../../assets/fonts/chenyuluoyan/ChenYuluoyan-2.0-Thin.ttf) · [原作授權](../../assets/fonts/chenyuluoyan/license.txt) · [補寫體授權](../../assets/fonts/quanfangwei-supplement/OFL.txt)

從專案根目錄執行建置與驗證，詳細依賴與其他工具請見[建置說明](README.md)。

```sh
python -m pip install -r tools/font/requirements.txt
python tools/font/build_supplement_font.py
python tools/font/verify_supplement_font.py
```

建置使用 fontTools 的 TrueType pen、composite glyph、OpenType layout builder 與 WOFF2 writer，不需 FontForge GUI。建置會核對官方來源 SHA-256、參考圖與 Unicode 身分，失敗時回傳非零狀態；verifier 會檢查兩種格式、cmap、輪廓／component、原始 cmap 與 glyph 順序、name table、OFL metadata、metrics、bounds、advance、GDEF mark class、GPOS anchors，以及補寫字形的 side bearings、光學中心近似值、點距、component identity、碰撞與 clipping；也會確認原始 GPOS lookups 未被覆蓋，並以 uharfbuzz 強制走分解序列，驗證 mark 最終 origin 為 `+126 x / 0 y`。官方字型的 TrueType hint program 超過 FreeType/Pillow function-definition 限制，因此衍生版移除 hint bytecode，但保留輪廓、cmap、glyph 順序與 metrics。

### 瀏覽器與多尺寸校樣

以本機伺服器開啟[瀏覽器校樣](browser-proof.html)，在開發者工具確認字型載入成功。使用網站時可從 [CSS](../../assets/style.css) 確認當前版本的 WOFF2、備用 TTF 與快取參數。檢查 `Personne ne fait battre mon cœur`、德文、法文下加符、平假名、片假名及預組合與分解濁音的實際顯示字型，再用[日文歌曲測試頁](japanese-song-fixture.html)觀察混排。

- [幾何量測](proofs/quanfangwei-glyph-analysis.json) · [字形分析](proofs/quanfangwei-glyph-analysis.png) · [輔助線](proofs/quanfangwei-optical-proof.png) · [自然文字](proofs/quanfangwei-natural-proof.png)
- [下加符校樣](proofs/quanfangwei-cedilla-proof.png) · [下加符量測](proofs/quanfangwei-cedilla-proof.txt) · [德文校樣](proofs/quanfangwei-german-proof.png) · [德文量測](proofs/quanfangwei-german-proof.txt) · [ß 與 ẞ](proofs/quanfangwei-sharp-s-proof.png) · [Œ 與 œ](proofs/quanfangwei-oe-proof.png)
- [き](proofs/archive/quanfangwei-ki-proof.png) · [假名總表](proofs/quanfangwei-kana-master-proof.png) · [平假名](proofs/quanfangwei-hiragana-proof.png) · [片假名](proofs/quanfangwei-katakana-proof.png) · [濁音](proofs/quanfangwei-dakuten-proof.png) · [歌詞](proofs/quanfangwei-japanese-lyrics-proof.png) · [中日對齊](proofs/quanfangwei-cjk-kana-alignment-proof.png)
- [日文覆蓋率](reports/japanese/japanese_coverage.md) · [漢字缺字清單](reports/japanese/japanese_kanji_missing.md)
