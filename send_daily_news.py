# cspell:ignore dotenv
from dotenv import load_dotenv
from linebot.v3.messaging import MessagingApi, Configuration, PushMessageRequest, TextMessage
import os
import requests

def load_settings():
    load_dotenv()
    required_keys = [
        "LINE_CHANNEL_SECRET",
        "LINE_CHANNEL_ACCESS_TOKEN",
        "GEMINI_API_KEY",
        "GEMINI_MODEL",
        "LINE_TARGET_USER_ID"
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
    prompt = "請教我一句英文句子"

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

def send_line_message(settings, message):
    config = Configuration(access_token=settings["LINE_CHANNEL_ACCESS_TOKEN"])
    api = MessagingApi(configuration=config)
    target_user = settings["LINE_TARGET_USER_ID"]
    try:
        api.push_message(
            PushMessageRequest(
                to=target_user,
                message=[TextMessage(text=message)]
            )
        )
        print("LINE 推送成功")
    except Exception as e:
        print("LINE 推播失敗：", e)
        raise

if __name__ == "__main__":
    settings = load_settings()
    summary = fetch_gemini_summary(settings)
    message = format_message(summary)
    send_line_message(settings, message)