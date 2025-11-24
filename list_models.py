# list_models.py
# cspell:ignore generativeai
import os
import google.generativeai as genai
from dotenv import load_dotenv

def main():
    # 讀取 .env 中的 GOOGLE_API_KEY
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("找不到環境變數 GOOGLE_API_KEY")

    genai.configure(api_key=api_key)

    # 列出支援 generateContent 的模型
    for model in genai.list_models():
        if "generateContent" not in model.supported_generation_methods:
            continue
        print(f"{model.name} | input_token_limit = {model.input_token_limit}")

if __name__ == "__main__":
    main()