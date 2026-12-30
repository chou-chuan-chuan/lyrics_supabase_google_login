# 歌曲歌詞 PDF 資料庫

使用者可以搜尋歌曲、上傳獲授權的歌詞 PDF，在閱讀頁播放 YouTube 影片並跟著同步歌詞閱讀。管理員負責審核投稿、編輯同步歌詞與管理標籤。網站以 GitHub Pages 部署，使用 Supabase 處理登入、資料與檔案儲存。

[開啟網站](https://chou-chuan-chuan.github.io/lyrics_supabase_google_login/) · [本機測試](#本機測試) · [安裝 Supabase](#新-supabase-project-安裝) · [管理員操作](README_ADMIN.md) · [字型](#荃方位補寫體) · [專案沿革](#專案沿革)

## 功能

- Google OAuth PKCE、session persistence、安全 callback 清理與首頁／管理頁／歌單頁登入回跳。
- `pending`、`approved`、`rejected` 審核流程與 RLS 權限邊界。
- 私有 `lyrics-pdfs` bucket、短效 signed URL PDF 預覽與下載。
- 共用 PDF.js 多頁閱讀器，提供頁碼、縮放、整頁／頁寬、旋轉與原檔列印控制。
- 歌曲名稱、歌手、專輯、年份、語言、曲風、備註與多標籤搜尋／篩選。
- 支援 YouTube watch、`youtu.be`、embed、shorts 連結，只儲存 11 字元的影片 ID。
- 透過 YouTube IFrame Player API 播放影片，單曲由使用者啟動，歌單模式會嘗試自動播放。
- 可按語言與標籤瀏覽自動歌單，也可登入管理私人歌單。[歌單說明](supabase/SMART_PLAYLISTS.md)
- 同步歌詞依 cue 原始時間高亮，支援 seek 與自動捲動。
- 管理員 LRC 匯入、逐行手動打點、metadata 與 tags 管理。
- 網站可直接提供靜態檔案，以 `npm test` 執行 Node.js 內建測試。

PDF 列印會從閱讀器已取得的原始 PDF bytes 建立暫時 Blob URL，交由瀏覽器的 PDF 列印功能處理全部頁面與原始品質；若瀏覽器阻擋 iframe 內列印，閱讀器會改以新分頁開啟同一份暫時 PDF，讓使用者使用瀏覽器列印。暫時 iframe 與 Object URL 會在重試、關閉閱讀器或延遲清理時釋放。

## 荃方位補寫體

網站採用 **荃方位補寫體 1.051**，這一版補上「吿」與「❖」。網頁優先載入 WOFF2，桌面應用程式可安裝 TTF。這套字型由本專案以辰宇落雁體為基礎獨立補寫，採用 SIL Open Font License 1.1 授權。[原作與作者資訊](https://github.com/Chenyu-otf/chenyuluoyan_thin)

- [下載 TTF](assets/fonts/quanfangwei-supplement/QuanFangweiSupplementScript-Regular.ttf) · [下載 WOFF2](assets/fonts/quanfangwei-supplement/QuanFangweiSupplementScript-Regular.woff2) · [授權全文](assets/fonts/quanfangwei-supplement/OFL.txt)
- [建置與驗證](tools/font/README.md) · [Python 工具索引](tools/font/TOOLS.md) · [版本沿革](tools/font/HISTORY.md) · [校樣索引](tools/font/proofs/README.md) · [日文歷史工具與指令對照](tools/font/archive/japanese/README.md) · [驗證報告](tools/font/reports/README.md) · [修改紀錄](assets/fonts/quanfangwei-supplement/MODIFICATIONS.md)

## 前端程式

五個頁面入口 `app.js`、`admin.js`、`song.js`、`playlist-page.js`、`playlists-page.js` 留在 `assets/`。共用模組依功能分類。

| 目錄 | 功能 |
| --- | --- |
| [account/](assets/account/) | 登入、OAuth 回呼與管理員帳號操作 |
| [library/](assets/library/) | 曲庫、歌單與上傳參考資料 |
| [lyrics/](assets/lyrics/) | LRC 匯入與歌詞時間同步 |
| [pdf/](assets/pdf/) | PDF 檢視、縮放及檔案替換 |
| [youtube/](assets/youtube/) | YouTube 網址與播放器控制 |

搬移模組時，請同步更新匯入路徑及受影響的 HTML 入口腳本版本參數。這次以 `?v=2` 讓瀏覽器更新入口腳本，字型與 CSS 沿用原有版本。

## 品牌圖像

頁首採用[透明背景的唱片標誌](assets/branding/logo-retro.png)，CSS 依螢幕寬度等比例縮放並裁切留白。瀏覽器分頁使用同圖案的 [256 × 256 圖示](assets/branding/favicon.png)。

## 專案沿革

本專案最初是考古題測試站，儲存庫原名為 `pastexam_supabase_google_login`。2026-08-02 透過 [PR #1](https://github.com/chou-chuan-chuan/lyrics_supabase_google_login/pull/1) 轉型為歌曲歌詞 PDF 資料庫，後來將儲存庫改名為 `lyrics_supabase_google_login`。

[考古題站原始碼快照](https://github.com/chou-chuan-chuan/lyrics_supabase_google_login/tree/2ff898061a7a254783ee2f77b7b0f196af9af81f)保留了新增歌曲資料表前的版本。舊站的 `public.exams` 與 `past-exams` 留作歷史紀錄。仍在使用考古題系統的其他站台可參考[升級步驟](#既有舊-project-migration)。

## Supabase 連線與歷史檢查

正式站使用 Supabase 專案「歌曲歌詞 PDF 資料庫」。更名後沿用原來的專案識別碼，`config.js` 的連線網址維持不變。

```text
https://hxzbuupsbawfeosnboie.supabase.co
```

[2026-08-02 的連線檢查紀錄](https://github.com/chou-chuan-chuan/lyrics_supabase_google_login/blob/3fde4985a273b4353ee80a21837e1a62777bf600/README.md#L25)記載了舊站升級前的狀態。部署前請依 [Supabase 安裝與升級指南](supabase/README.md)核對目標專案的 schema 與 migration 狀態，確認 URL 與 key 屬於同一個專案，再以真實帳號驗收 Google 登入、PDF 上傳、審核與公開讀取的 RLS 權限。

瀏覽器端只可使用 `sb_publishable_...` 或 legacy anon key。不要把 Database password、`service_role`、`sb_secret_...` 或 Google Client Secret 放進 repository 或對話。

## 資料庫 schema

### `songs`

儲存 `title`、`artist`、`album`、`release_year`、`language`、`genre`、`notes`、正規化後的 `youtube_video_id`、`pdf_path`、原始檔名、`uploader_id`、安全的 `uploader_display_name`、審核狀態及建立／更新／審核時間。display name 由 server-side trigger 從 Google/OAuth `auth.users` metadata 的名稱 claims 解析，沒有名稱時才使用 UUID，且不把 email、token 或其他敏感欄位複製到歌曲列。video ID 有格式 constraint，status 只有三種值，`updated_at` 由 trigger 維護。

### `lyric_cues`

每句歌詞一列，包含 `song_id`、`line_index`、`start_ms`、可選 `end_ms` 與純文字 `text`。歌曲刪除時 cascade；同一首歌的 line index 唯一，時間有非負與 end-after-start constraints。

### `tags` / `song_tags`

Tags 有唯一名稱與 slug；`song_tags` 使用 composite primary key。管理員可 CRUD，使用中的 tag 必須在確認影響歌曲數後透過 `delete_tag` RPC 原子移除關聯。

### Functions 與 RLS

- `is_admin()`：security-definer 管理員檢查，不向前端暴露名單。
- `set_song_tags()`：上傳者只能設定自己 pending song 的既有 tags；管理員可管理全部。
- `replace_song_lyric_cues()`：僅管理員可用；在單一 transaction 中 delete + insert，失敗時整批回滾，避免半套同步資料。
- `delete_tag()`：僅管理員可用；使用中的 tag 需要 `p_confirm_used=true`。
- 公開訪客只能讀 approved songs 及其 cues/tags/PDF。
- 登入者另可讀自己的 pending／rejected songs；只能新增自己的 pending song、修改／刪除自己的 pending song 與其 tag relations。
- 同步歌詞預設只由管理員維護；前端隱藏按鈕不是權限邊界。
- 管理員可管理所有 songs、cues、tags 與審核狀態。

## Storage

新 bucket：

```text
lyrics-pdfs
```

Bucket 是 private，限制 `application/pdf` 與 50 MB（必須和 `MAX_FILE_SIZE_BYTES` 一致）。檔案路徑是：

```text
user-id/unique-file-name.pdf
```

公開 approved PDF 透過 RLS 授權後建立短效 signed URL。使用者只能清理自己 pending song 的 PDF 或尚未建立 row 的 orphan upload；管理員可刪除全部。網站不會把 YouTube 音訊上傳到 Supabase。

## 新 Supabase project 安裝

1. 在 SQL Editor 執行 [setup.sql](supabase/setup.sql)，建立歌曲資料表、權限、函式與 `lyrics-pdfs` 儲存空間。
2. 執行 [song_display_order_migration.sql](supabase/song_display_order_migration.sql)，建立公開歌曲排序表、核准時的排序觸發器與管理員調序功能。重跑會保留已有的位置。
3. 更新 `config.js` 的專案網址與對應的 publishable 或 anon key，設定 Google 登入，讓預定管理員登入一次。
4. 將 [admin_setup.sql](supabase/admin_setup.sql) 的兩處電子郵件改成該帳號，執行後確認最後的查詢回傳正確帳號。
5. 合併或部署前完成本機測試與真實 OAuth、上傳、審核及排序驗收。

## 既有舊 project migration

只有尚未建立歌曲系統的考古題站需要以下步驟。已上線的歌詞站請直接查看[既有站台指南](supabase/README.md#既有站台)。

1. 執行 [lyrics_library_migration.sql](supabase/lyrics_library_migration.sql)。這會新增歌曲系統並保留舊資料表及儲存空間，舊 PDF 留在原處。
2. 執行 [song_display_order_migration.sql](supabase/song_display_order_migration.sql)，補齊公開歌曲排序功能。
3. 依[新建步驟](#新-supabase-project-安裝)設定登入、確認第一位管理員並驗收。

已使用歌曲系統的站台請查看 [Supabase 安裝與升級指南](supabase/README.md)。舊版標籤政策若仍用 `st.tag_id = id`，請套用[標籤讀取修補](supabase/tag_playlist_read_policy_migration.sql)。**一般安裝和升級請跳過 `default_language_song_order_migration.sql`**，它專門用於重設人工排序。

## Google OAuth 設定

在 Google Cloud Console 的 Web application OAuth client 設定 **Authorized JavaScript origins**。只填通訊協定、主機與連接埠，省略儲存庫路徑。

```text
http://localhost:8000
https://chou-chuan-chuan.github.io
```

**Authorized redirect URIs** 填入 Supabase 的 Google 回呼網址。正式站沿用以下網址，其他部署請換成該專案的回呼網址。

```text
https://hxzbuupsbawfeosnboie.supabase.co/auth/v1/callback
```

Google Client Secret 只貼到 Supabase Dashboard → Authentication → Providers → Google。External consent screen 若在 Testing，必須加入測試帳號。

## Supabase URL Configuration

在 Supabase Dashboard → Authentication → URL Configuration 將 **Site URL** 設為正式站首頁。

```text
https://chou-chuan-chuan.github.io/lyrics_supabase_google_login/
```

在 **Redirect URLs** 逐筆加入正式站的首頁、管理頁與歌單頁。前端僅接受這三種固定的同源登入回跳目的地。

```text
https://chou-chuan-chuan.github.io/lyrics_supabase_google_login/
https://chou-chuan-chuan.github.io/lyrics_supabase_google_login/admin.html
https://chou-chuan-chuan.github.io/lyrics_supabase_google_login/playlists.html
```

如需在本機測試登入，另加入對應的 localhost 網址。

```text
http://localhost:8000/
http://localhost:8000/admin.html
http://localhost:8000/playlists.html
```

## 上傳歌曲

登入後選擇「上傳歌詞」，填入歌曲名稱、歌手、專輯、年份、語言、曲風、YouTube URL、既有標籤、備註與 PDF。YouTube 欄位會即時顯示解析出的 video ID 與安全 thumbnail；不接受 iframe HTML、`javascript:` 或非 YouTube domain。

一般使用者不能建立 tags，也不能送出 `approved` status。上傳永遠建立 pending song。Storage 成功但 row/tag 建立失敗時，前端會嘗試回復 row 與 PDF；若清理失敗會顯示明確訊息。

## 播放與同步閱讀

`song.html?id=SONG_ID` 只為該歌曲建立一個官方 YouTube player。IFrame API 提供事件、目前播放時間與 `seekTo()`；同步輪詢每 250 ms 使用二分搜尋，以 cue 原始時間找出 active cue。點擊歌詞可跳到該時間，並可選擇是否自動捲動。

沒有 cues 時播放器與 PDF 仍正常，歌詞區顯示「此歌曲尚未建立同步歌詞」。若影片是私人、刪除或禁止嵌入，顯示錯誤並保留安全的 YouTube 新分頁連結。

## LRC 匯入

管理員在「編輯與同步」可上傳 `.lrc` 或貼上文字。Parser 支援：

```text
[mm:ss]
[mm:ss.xx]
[mm:ss.xxx]
[offset:500]
[ar:Artist]
[ti:Title]
[al:Album]
```

一行多 timestamp 會展開成多筆 cue；metadata 與空行不會成為歌詞；錯誤行會列出，不會讓編輯器崩潰。系統不會從網路抓 LRC、歌詞或 YouTube captions。

## 手動同步歌詞

1. 貼上逐行歌詞並建立未標記行，或逐行新增。
2. 播放 YouTube，點選一行後按「標記目前時間」。
3. 可直接修改秒數／文字、上移、下移、刪除或按「試聽」seek。
4. 非輸入欄位聚焦時可用 Enter 標記、↑/↓ 選行、Ctrl/Cmd+S 儲存。
5. 修正空文字／負時間；重複時間允許並穩定排序，逆序會提醒並在儲存時排序。
6. 按「儲存」會呼叫原子替換 transaction RPC；任何 constraint 或權限錯誤會整批回滾。

## Tags 管理

管理員可建立、搜尋、改名、修改 slug 及刪除 tags。名稱會產生 Unicode-safe slug 建議；database 以唯一 name、case-insensitive name index 與唯一 slug 防重複。每列顯示使用歌曲數，刪除使用中的 tag 會先要求確認影響數量。

## 本機測試

```bash
python -m http.server 8000
```

開啟：

```text
http://localhost:8000/
http://localhost:8000/song.html?id=VALID_SONG_UUID
http://localhost:8000/admin.html
http://localhost:8000/playlists.html
```

瀏覽器測試素材集中在 [tests/fixtures/](tests/fixtures/)。啟動上述伺服器後可直接檢查以下頁面。

- [12 頁 PDF 檢視器](http://localhost:8000/tests/fixtures/pdf-viewer-fixture.html)
- [PDF 手機版面](http://localhost:8000/tests/fixtures/pdf-viewer-responsive-fixture.html?width=390&height=844)，可調整 `width` 與 `height`。
- [歌單版面與長標題](http://localhost:8000/tests/fixtures/playlist-fixture.html)

安裝 Playwright 與 Chromium 後，可另執行 `node tests/upload-reference.browser.mjs`，以模擬後端測試上傳流程。

自動化與語法檢查：

```bash
npm test
node --check assets/account/auth.js
node --check assets/app.js
node --check assets/admin.js
node --check assets/song.js
node --check assets/youtube/youtube.js
node --check assets/youtube/youtube-player.js
node --check assets/lyrics/lyrics-sync.js
node --check assets/lyrics/lrc.js
node --check assets/library/catalog.js
git diff --check
```

PowerShell 若阻擋 `npm.ps1`，使用 `npm.cmd test`。

## GitHub Pages 部署

在有效 Supabase project 完成真實首頁／管理頁／歌單頁 OAuth、上傳、signed PDF、審核、RLS、YouTube 播放與同步測試後，才將 feature branch merge。然後在 GitHub Settings → Pages 選擇 `main` 與 `/(root)`。不要從未驗證的 feature branch 部署。

## 版權與內容限制

> 僅上傳你擁有權利、取得授權，或依法可使用的歌詞 PDF 與同步歌詞內容。

本網站不下載 YouTube 影片／音訊、不抓取 captions、不爬第三方歌詞網站、不規避地區／廣告／嵌入限制、不接受任意 iframe HTML，也不宣稱 YouTube 內容由本站託管。
