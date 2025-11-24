# Line Bot + Gemini 專案進度報告

## 📋 專案目標

建立一個每日自動向 Gemini API 提問國際時事，並透過 LINE Bot 推送到自己的私人資訊助手。

**核心功能：**
- 每日自動取得國際時事摘要
- 透過 LINE Bot 推送到自己的 LINE
- 未來可擴展：支援互動式問答（webhook）

---

## ✅ 已完成項目

### 1. 專案環境設置
- ✅ 專案獨立：已將 `linebot_gemini` 移出 `Python` 資料夾，成為獨立專案
- ✅ 虛擬環境：已建立 `.venv` 並安裝必要套件
- ✅ Git 設定：已初始化獨立 Git repository，設定 `.gitignore`

### 2. API 帳號申請
- ✅ LINE Messaging API：已建立 Channel，取得 Channel Secret 和 Access Token
- ✅ Google Gemini API：已取得 API Key
- ✅ 環境變數：已設定 `.env` 檔案（包含所有 API keys）

### 3. 套件安裝
- ✅ `line-bot-sdk`：LINE Bot SDK
- ✅ `flask`：Web 框架（用於 webhook）
- ✅ `requests`：HTTP 請求庫
- ✅ `python-dotenv`：讀取環境變數

### 4. Gemini API 測試
- ✅ 已建立 `test_gemini.py` 測試腳本
- ✅ 可以成功讀取 `.env` 並呼叫 Gemini API
- ⚠️ 遇到配額問題：`gemini-3-pro-preview` 在免費層級配額為 0
- 💡 解決方案：改用 `gemini-1.5-flash` 或 `gemini-1.5-pro`

---

## 🚧 待完成項目

### 1. LINE API 整合
- [ ] 建立測試腳本呼叫 LINE API
- [ ] 測試推送訊息功能
- [ ] 確認可以成功收到 LINE 訊息

### 2. 功能串接
- [ ] 將 Gemini API 回應整合到 LINE 推送
- [ ] 設計每日新聞的 prompt（清晰、有結構）
- [ ] 處理訊息格式（長度限制、換行等）

### 3. 自動化排程
- [ ] 建立每日執行腳本
- [ ] 設定 Windows Task Scheduler（本機測試）
- [ ] 或準備雲端部署（Render/Railway 等）

### 4. 進階功能（選做）
- [ ] 建立 webhook 伺服器（Flask）
- [ ] 設定 ngrok 讓 LINE 可以回呼
- [ ] 實作互動式問答功能

---

## 🎯 希望 AI 幫助的事情

### 學習導向
1. **解釋原理，不要直接寫完整程式**
   - 希望理解每個步驟的原理和為什麼這樣做
   - 遇到新概念時，先解釋再實作

2. **逐步教學**
   - 一次教一個功能，不要一次給太多
   - 每個步驟都要能理解後再進行下一步

3. **問題解答**
   - 遇到錯誤時，解釋原因和解決方法
   - 解釋技術名詞和概念（如 webhook、API、虛擬環境等）

### 實作協助
1. **程式碼審查**
   - 檢查程式碼是否有問題
   - 建議改進方向

2. **錯誤排除**
   - 協助診斷錯誤原因
   - 提供解決方案

3. **最佳實踐**
   - 建議程式碼結構
   - 安全性建議（如環境變數管理）

---

## 📝 目前遇到的問題

1. **Gemini API 配額**
   - 問題：`gemini-3-pro-preview` 免費層級配額為 0
   - 狀態：待解決（改用其他模型）

2. **VS Code 解釋器選擇**
   - 問題：工作區根目錄不同時，需要手動選擇 Python 解釋器
   - 狀態：已解決（專案已獨立）

---

## 🗺️ 下一步計劃

### 短期（1-2 小時）
1. 修改 `.env` 中的模型為 `gemini-1.5-flash`
2. 重新測試 Gemini API 連線
3. 建立 LINE API 測試腳本

### 中期（3-4 小時）
1. 完成 Gemini + LINE 串接
2. 設計每日新聞 prompt
3. 測試完整流程

### 長期（5-6 小時）
1. 設定自動化排程
2. 測試穩定性
3. 考慮部署到雲端

---

## 📚 學習重點

### 已學會
- ✅ 虛擬環境的概念和使用
- ✅ 環境變數管理（`.env` + `python-dotenv`）
- ✅ HTTP API 呼叫（`requests`）
- ✅ Git 專案結構規劃

### 正在學習
- 🔄 LINE Messaging API 使用
- 🔄 Flask webhook 架構
- 🔄 自動化排程設定

### 待學習
- ⏳ 雲端部署流程
- ⏳ ngrok 使用
- ⏳ 錯誤處理和日誌記錄

---

**最後更新：** 2025-11-24

