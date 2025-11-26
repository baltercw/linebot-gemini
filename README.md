# LINE Bot + Gemini 專案

每日自動取得 Gemini 摘要並推送到 LINE 的私人助手。

## 🚀 快速開始

### 1. 環境設置

```bash
# 建立虛擬環境
python -m venv .venv

# 啟用虛擬環境
.venv\Scripts\activate  # Windows

# 安裝套件
pip install -r requirements.txt
```

### 2. 設定環境變數

在專案根目錄建立 `.env` 檔案：

```env
# Gemini API
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
GEMINI_PROMPT=請教我一句英文句子

# LINE Bot
LINE_CHANNEL_SECRET=your_channel_secret
LINE_CHANNEL_ACCESS_TOKEN=your_access_token
LINE_TARGET_USER_ID=your_user_id
```

### 3. 執行

```bash
python send_daily_news.py
```

## 📁 專案結構

- `send_daily_news.py` - 主程式（Gemini + LINE 推播）
- `test_gemini.py` - Gemini API 測試腳本
- `list_models.py` - 列出可用 Gemini 模型
- `push_history.json` - 推播歷史記錄
- `FLOW.md` - 流程設計文件
- `PROGRESS.md` - 專案進度報告

## 🔧 功能說明

### 主要功能
1. **載入設定**：從 `.env` 讀取所有 API keys
2. **呼叫 Gemini**：根據 prompt 取得 AI 回應
3. **格式化訊息**：整理成 LINE 推播格式
4. **LINE 推播**：發送到指定 userId
5. **歷史記錄**：自動記錄到 `push_history.json`

### 自訂 Prompt

修改 `.env` 中的 `GEMINI_PROMPT` 即可改變 AI 回應內容。

## 📝 注意事項

- `.env` 檔案不會被提交到 Git（已在 `.gitignore`）
- `push_history.json` 會自動建立，記錄所有推播歷史
- 需要 LINE userId 才能推播（可透過 webhook 取得）

## 🎯 下一步

- [ ] 設定自動化排程（Windows Task Scheduler）
- [ ] 優化 prompt 內容
- [ ] 考慮雲端部署

