#!/usr/bin/env python3
"""
取得 LINE User ID 的工具

使用方式:
1. 先在 config.py 設定好 LINE_CHANNEL_ACCESS_TOKEN
2. 執行此程式: python get_user_id.py
3. 用手機掃描 Bot 的 QR Code 加好友
4. 傳任意訊息給 Bot
5. 程式會顯示你的 User ID，複製貼到 config.py
"""

from flask import Flask, request
from config import LINE_CHANNEL_ACCESS_TOKEN

app = Flask(__name__)


@app.route("/webhook", methods=["POST"])
def webhook():
    """接收 LINE 傳來的 webhook 事件"""
    data = request.json

    if "events" in data:
        for event in data["events"]:
            if event["type"] == "message":
                user_id = event["source"]["userId"]
                message_text = event["message"].get("text", "")

                print("\n" + "=" * 50)
                print("收到訊息!")
                print(f"User ID: {user_id}")
                print(f"訊息內容: {message_text}")
                print("=" * 50)
                print("\n請複製上面的 User ID 貼到 config.py 的 LINE_USER_ID")
                print("然後按 Ctrl+C 結束此程式\n")

    return "OK"


@app.route("/", methods=["GET"])
def index():
    return "LINE Bot Webhook Server is running!"


def main():
    if LINE_CHANNEL_ACCESS_TOKEN == "YOUR_CHANNEL_ACCESS_TOKEN_HERE":
        print("錯誤: 請先在 config.py 設定 LINE_CHANNEL_ACCESS_TOKEN!")
        return

    print("=" * 50)
    print("LINE User ID 取得工具")
    print("=" * 50)
    print("\n步驟:")
    print("1. 到 LINE Developers Console 設定 Webhook URL")
    print("   - 如果在本機測試，需要用 ngrok 建立公開 URL")
    print("   - 執行: ngrok http 5000")
    print("   - 複製 ngrok 給的 https URL，加上 /webhook")
    print("   - 例如: https://xxxx.ngrok.io/webhook")
    print("2. 在 LINE Developers Console 啟用 Webhook")
    print("3. 用手機掃描 Bot 的 QR Code 加好友")
    print("4. 傳任意訊息給 Bot")
    print("5. 這裡會顯示你的 User ID")
    print("\n啟動 webhook server...")
    print("Server 運行在 http://localhost:5000")
    print("-" * 50)

    app.run(host="0.0.0.0", port=5000, debug=False)


if __name__ == "__main__":
    main()
