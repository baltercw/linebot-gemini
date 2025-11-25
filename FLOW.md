# LINE Bot + Gemini 小終點流程草稿

> 請依照下列章節撰寫文字版流程圖。我會依你的內容逐項檢查。

## 1. 流程概述
1. 整體目標：自動取得每日三大國際新聞摘要，並推送私人 LINE。
2. 觸發方式：目前手動執行 (run python file)，未來希望透過排程/雲端達成全自動推送。
3. 輸出結果：每天 LINE 會收到來自 BOT 的三大國際新聞摘要。

## 2. 詳細步驟
1. 載入設定
    - 呼叫 `load_dotenv()` 讀取 `.env`。
    - 驗證 Gemini/LINE 相關 key 是否存在；缺一就印出錯誤並結束程式。

2. 呼叫 Gemini
    - 根據預設 prompt 組成 request payload（模型、prompt、格式）。
    - 使用 `requests.post()` 對 Gemini API 發送請求。
    - 若 HTTP 狀態碼不是 200，印出錯誤並結束；成功時取得文字回應。

3. 組裝訊息
    - 將 Gemini response text 整理成 LINE 所需的文字格式（標題、條列）。
    - 確保內容長度與換行符號符合 LINE 規範。

4. 呼叫 LINE 推播
    - 使用 LINE channel access token 建立 LINE 客戶端。
    - 呼叫 push message 推送整理後的文字給指定 userId。
    - 如果 LINE API 回傳錯誤，印出錯誤並結束程式。
5. 結束/紀錄
    - 在終端輸出「完成推送」，並記錄本次推送時間與狀態。


## 3. 例外處理
- 說明哪些情況需要中斷或重試（例如 key 不存在、Gemini 回錯誤、LINE 推送失敗）。
1. LINE token 過期
    - 偵測：LINE API 回傳 401/403 等授權錯誤。
    - 行動：印出錯誤碼與提示，告知需到 LINE Console 重新產生 token，結束程式。

2. Gemini 配額或 4xx/5xx 錯誤
    - 偵測：呼叫 Gemini 後 HTTP 狀態碼不是 200。
    - 行動：紀錄狀態碼與回傳訊息，提示「配額不足或 API 異常」，結束程式。

3. 推送失敗（token 正常）
    - 偵測：LINE API 回傳錯誤但不是授權錯。
    - 行動：印出錯誤訊息並標註 userId/訊息內容，可視情況重試一次；仍失敗則記錄並結束。

4. Gemini response 空/過長/可疑
    - 偵測：回覆為空、超過 LINE 長度，或內容需人工確認。
    - 行動：紀錄 log，改用預設訊息「今日內容取得失敗，請稍後重試」推送，提示使用者稍後再試。

## 4. 後續延伸（可選）
1. 串接外部新聞資料來源（RSS 或 News API），先取得當日內容再餵給 Gemini 摘要。
2. 建立推送履歷 log（時間、模型、摘要），便於回溯與監控。
3. 若推播失敗，透過 LINE 傳預設錯誤訊息通知自己，避免只在終端顯示。

