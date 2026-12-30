# Supabase 安裝與升級

在目標專案的 SQL Editor 依下列情境選用腳本。已經在使用歌曲系統的站台，請直接查看[既有站台](#既有站台)。**請勿批次執行整個目錄**，其中有一支腳本會重設人工排序。

## 新建或從考古題系統升級

1. 選一支主腳本。全新專案執行 [setup.sql](setup.sql)。已有考古題系統的專案執行 [lyrics_library_migration.sql](lyrics_library_migration.sql)，保留 `public.exams` 與 `past-exams`。
2. 執行 [song_display_order_migration.sql](song_display_order_migration.sql)，建立 `public.song_display_order`、歌曲核准時的排序觸發器及管理員調序功能。腳本依語言為缺少位置的已核准歌曲補入排序，保留既有位置。
3. 依[網站說明](../README.md)設定連線與 Google 登入。讓第一位管理員登入一次，再把 [admin_setup.sql](admin_setup.sql) 的兩處電子郵件改為該帳號。執行後確認最後一筆查詢回傳該帳號。

兩支主腳本都已包含標籤讀取修正、私人歌單與使用者管理功能。完成上述步驟即可進行[驗收](#驗收)。

## 既有站台

先核對資料庫目前的表、函式與政策，再依需要選用下列項目。

| 情境 | 腳本與影響 |
| --- | --- |
| 缺少公開歌曲排序表或管理員調序功能 | [song_display_order_migration.sql](song_display_order_migration.sql) 保留既有手動排序。 |
| 訪客讀不到公開歌曲的標籤，舊政策仍使用 `st.tag_id = id` | [tag_playlist_read_policy_migration.sql](tag_playlist_read_policy_migration.sql) 將條件改為 `st.tag_id = tags.id`。詳見[標籤自動歌單](SMART_PLAYLISTS.md)。 |
| 缺少私人歌單 | [user_playlists_migration.sql](user_playlists_migration.sql) 建立歌單、項目與相關權限及操作函式。 |
| 缺少使用者管理功能 | [admin_user_management_migration.sql](admin_user_management_migration.sql) 建立使用者查詢及角色管理函式，保留原有管理員名單。 |
| 舊版使用者搜尋仍比對 UUID | [admin_user_management_remove_uuid_search_migration.sql](admin_user_management_remove_uuid_search_migration.sql) 只更新查詢函式。 |
| 舊的 PDF 上傳上限低於 50 MiB | [set_50mb_file_limit.sql](set_50mb_file_limit.sql) 將 `lyrics-pdfs` 上限設為 52,428,800 bytes。另確認 Storage 全域上限足夠。 |

### 重設公開歌曲排序（選用）

**重設會覆蓋現有人工排序。** 新建、一般升級與補建排序表請略過此步驟。

[default_language_song_order_migration.sql](default_language_song_order_migration.sql) 要求已有 `public.song_display_order`。表內已有資料時，預設的 `confirm_reset constant boolean := false` 會讓腳本在異動前中止。

若確定要依語言重排所有已核准歌曲，先匯出並妥善保存 `public.song_display_order` 的全部資料。只在本次 SQL Editor 的副本中將 `confirm_reset` 改為 `true`，核對目標專案後再執行，保留儲存庫中的預設保護。

## 驗收

- 在測試環境以管理員登入首頁，移動一首已核准歌曲，重新整理並確認順序保留。再以訪客瀏覽，確認公開順序一致。
- 用未登入的瀏覽器開啟歌單，確認含公開歌曲的標籤有名稱，且只用於待審或退回歌曲的標籤不會出現。
- 若有更新帳號或私人歌單功能，分別以管理員及一般帳號驗證[使用者管理](../README_ADMIN.md)與各自的私人歌單。
