# 歌曲歌詞 PDF 資料庫 — 管理員操作

管理頁：

```text
http://localhost:8000/admin.html
https://chou-chuan-chuan.github.io/lyrics_supabase_google_login/admin.html
```

請先對照 [Supabase 安裝與升級指南](supabase/README.md)選擇適用的 SQL。設定登入時，請核對 [Google OAuth 回呼](README.md#google-oauth-設定)與 [Supabase 登入回跳網址](README.md#supabase-url-configuration)。資料表與 Storage 設定見[網站說明](README.md)。

## 建立管理員

1. 新建專案或從考古題系統升級時，依[安裝步驟](supabase/README.md#新建或從考古題系統升級)執行主腳本及 [song_display_order_migration.sql](supabase/song_display_order_migration.sql)。
2. 啟用 Google Provider，讓預定管理員登入一次。
3. 將 [admin_setup.sql](supabase/admin_setup.sql) 中的兩處電子郵件改成該帳號，再執行該檔案。
4. 確認最後查詢回傳該帳號。

非管理員完成 Google 登入後應看到 Access denied。驗收時也請確認一般帳號無法透過資料庫或 RPC 執行管理操作。

`admin_setup.sql` 只用於建立第一位管理員。現行主腳本已包含「使用者管理」功能。既有管理員可在管理頁查看安全的帳號欄位與投稿統計，並升級或移除其他管理員。該區只透過受保護的 RPC 操作。

舊站缺少管理功能時，依[既有站台指南](supabase/README.md#既有站台)補上使用者管理 RPC。若已部署舊版 RPC 且搜尋仍比對 UUID，只需更新查詢函式。管理功能尚未部署時，該區會顯示提示，不影響既有歌曲與標籤管理。

## 審核歌曲

歌曲卡可預覽 private PDF、開啟播放閱讀頁、編輯 metadata／同步歌詞，以及切換 pending、approved、rejected。只有 approved songs、cues、tags 與 PDF 對公開使用者可見。

永久刪除會先刪 `songs` row；FK cascade 在同一 database transaction 清除 `lyric_cues` 與 `song_tags`。接著前端刪除 Storage PDF。若第二步失敗，畫面會明確回報 orphan PDF，避免假稱全部成功。

## LRC 與手動同步

在歌曲卡選擇「編輯與同步」：

- 上傳 `.lrc` 或貼上 `[mm:ss]`、`[mm:ss.xx]`、`[mm:ss.xxx]` 內容。
- 可使用 `[offset:]`、`[ar:]`、`[ti:]`、`[al:]` metadata。
- 或貼上逐行歌詞，播放 YouTube 後逐行標記時間。
- 選取某行可編輯秒數與文字、調整順序、刪除或試聽 seek。
- Enter、↑/↓、Ctrl/Cmd+S 只在非輸入欄位聚焦時生效。
- 儲存呼叫 `replace_song_lyric_cues`，整批替換在單一 transaction 中完成。

## 標籤

標籤區可搜尋、建立、改名、修改 slug 及刪除。每列顯示使用歌曲數；刪除使用中的標籤必須再次確認，並由 `delete_tag` RPC 原子清除關聯。

## 內容責任

僅審核並發布已取得權利、授權或依法可使用的歌詞 PDF／同步歌詞。管理頁不提供從 YouTube 或第三方網站抓取、下載或規避限制的功能。

舊考古題測試站的原始碼快照與轉型紀錄見[專案沿革](README.md#專案沿革)。
