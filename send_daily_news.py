# cspell:ignore dotenv
from dotenv import load_dotenv
from linebot.v3.messaging import MessagingApi, Configuration, ApiClient, PushMessageRequest, TextMessage
import os
import requests
import json
from datetime import datetime

def load_settings():
    load_dotenv()
    required_keys = [
        "LINE_CHANNEL_SECRET",
        "LINE_CHANNEL_ACCESS_TOKEN",
        "GEMINI_API_KEY",
        "GEMINI_MODEL",
        "LINE_TARGET_USER_ID",
        "GEMINI_PROMPT"
    ]
    settings = {}
    for key in required_keys:
        value = os.getenv(key)
        if not value:
            raise RuntimeError(f"缺少環境變數：{key}")
        settings[key] = value
    return settings

def fetch_gemini_summary(settings):
    api_key = settings["GEMINI_API_KEY"]
    model = settings["GEMINI_MODEL"]
    prompt = settings.get("GEMINI_PROMPT", "請教我一句英文句子")

    url=f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"

    payload = {
        "contents": [{
            "parts": [{
                "text" : prompt
            }]
        }]
    }
    headers = { 'Content-Type' : "application/json"}

    response = requests.post(url, headers=headers, json=payload)
    if response.status_code != 200:
        raise RuntimeError(f"Gemini 呼叫失敗：{response.status_code} - {response.text}")
    
    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]

def format_message(summary_text: str) -> str:
    header = "【每日英文小短句】"
    body = summary_text.strip()
    footer = '\n— LINE Bot'
    return f"{header}\n{body}{footer}"

def send_line_message(settings, message, summary):
    configuration = Configuration(access_token=settings["LINE_CHANNEL_ACCESS_TOKEN"])
    api_client = ApiClient(configuration)
    api = MessagingApi(api_client)
    target_user = settings["LINE_TARGET_USER_ID"]
    try:
        api.push_message(
            PushMessageRequest(
                to=target_user,
                messages=[TextMessage(text=message)]
            )
        )
        print("LINE 推送成功")
        log_push_history(settings, summary, status="success")
    except Exception as e:
        print("LINE 推播失敗：", e)
        log_push_history(settings, summary, status="failed", error=e)
        raise

def log_push_history(settings, summary, status="success", error=None):
    try:
        with open('push_history.json', 'r', encoding='utf-8') as f:
            history = json.load(f)
    except FileNotFoundError:
        history = []

    new_record = {
        "timestamp" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "model" : settings.get("GEMINI_MODEL", "unknown"),
        "prompt" : settings.get("GEMINI_PROMPT"),
        "summary_preview" : summary[:50] + "..." if len(summary) > 50 else summary,
        "status" : status,
        "line_user_id" : settings.get("LINE_TARGET_USER_ID", "unknown")
    }

    if status == "failed" and error:
        new_record["error"] = str(error)

    history.append(new_record)

    with open('push_history.json', 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

    print(f"✅ 已記錄到 push_history.json（狀態：{status}）")

if __name__ == "__main__":
    settings = load_settings()
    summary = fetch_gemini_summary(settings)
    message = format_message(summary)
    send_line_message(settings, message, summary)