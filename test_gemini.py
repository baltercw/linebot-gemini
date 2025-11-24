# test_gemini.py - 測試 Gemini API 連線
# cspell:ignore dotenv
from dotenv import load_dotenv
import os
import requests

# 1. 載入 .env 檔案
load_dotenv()

# 2. 取得環境變數
api_key = os.getenv('GEMINI_API_KEY')
model = os.getenv('GEMINI_MODEL')

print(f"API Key 前 10 個字元: {api_key[:10]}...")  # 只顯示前 10 個字元，安全
print(f"使用的模型: {model}")

# 3. 呼叫 Gemini API
url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"

headers = {
    'Content-Type': 'application/json'
}

data = {
    "contents": [{
        "parts": [{
            "text": "用一句話告訴我今天是什麼日子"
        }]
    }]
}

# 4. 發送請求
response = requests.post(url, headers=headers, json=data)

# 5. 檢查回應
if response.status_code == 200:
    result = response.json()
    answer = result['candidates'][0]['content']['parts'][0]['text']
    print(f"\n✅ Gemini 回應：{answer}")
else:
    print(f"\n❌ 錯誤：{response.status_code}")
    print(response.text)