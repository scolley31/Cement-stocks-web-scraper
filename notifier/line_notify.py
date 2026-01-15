"""
LINE Messaging API 通知模組
"""

import requests


def send_line_message(channel_access_token: str, user_id: str, message: str) -> bool:
    """
    透過 LINE Messaging API 發送訊息

    Args:
        channel_access_token: LINE Channel Access Token
        user_id: 接收者的 LINE User ID
        message: 要發送的訊息內容

    Returns:
        True 表示發送成功，False 表示發送失敗
    """
    url = "https://api.line.me/v2/bot/message/push"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {channel_access_token}"
    }

    # LINE 訊息有字數限制，單則訊息最多 5000 字元
    # 如果太長，需要分段發送
    messages = []
    if len(message) <= 5000:
        messages.append({"type": "text", "text": message})
    else:
        # 分段發送
        chunks = [message[i:i+4900] for i in range(0, len(message), 4900)]
        for chunk in chunks[:5]:  # 最多 5 則訊息
            messages.append({"type": "text", "text": chunk})

    data = {
        "to": user_id,
        "messages": messages
    }

    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)

        if response.status_code == 200:
            print("LINE 訊息發送成功!")
            return True
        else:
            print(f"LINE 訊息發送失敗，狀態碼: {response.status_code}")
            print(f"回應內容: {response.text}")
            return False

    except Exception as e:
        print(f"LINE 訊息發送錯誤: {e}")
        return False


def broadcast_message(channel_access_token: str, message: str) -> bool:
    """
    廣播訊息給所有 Bot 好友（不需要知道 User ID）
    """
    url = "https://api.line.me/v2/bot/message/broadcast"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {channel_access_token}"
    }

    messages = []
    if len(message) <= 5000:
        messages.append({"type": "text", "text": message})
    else:
        chunks = [message[i:i+4900] for i in range(0, len(message), 4900)]
        for chunk in chunks[:5]:
            messages.append({"type": "text", "text": chunk})

    data = {"messages": messages}

    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)

        if response.status_code == 200:
            print("LINE 廣播發送成功! (所有好友都會收到)")
            return True
        else:
            print(f"LINE 廣播失敗，狀態碼: {response.status_code}")
            print(f"回應內容: {response.text}")
            return False

    except Exception as e:
        print(f"LINE 廣播錯誤: {e}")
        return False


def validate_token(channel_access_token: str) -> bool:
    """
    驗證 LINE Channel Access Token 是否有效

    Args:
        channel_access_token: LINE Channel Access Token

    Returns:
        True 表示 token 有效，False 表示無效
    """
    url = "https://api.line.me/v2/bot/info"
    headers = {
        "Authorization": f"Bearer {channel_access_token}"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            bot_info = response.json()
            print(f"Bot 名稱: {bot_info.get('displayName', 'N/A')}")
            return True
        return False
    except Exception:
        return False


def get_bot_info(channel_access_token: str) -> dict:
    """
    取得 Bot 的基本資訊
    """
    url = "https://api.line.me/v2/bot/info"
    headers = {
        "Authorization": f"Bearer {channel_access_token}"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass
    return {}


if __name__ == "__main__":
    # 測試
    import sys
    sys.path.insert(0, "..")
    from config import LINE_CHANNEL_ACCESS_TOKEN, LINE_USER_ID

    if LINE_CHANNEL_ACCESS_TOKEN == "YOUR_CHANNEL_ACCESS_TOKEN_HERE":
        print("請先在 config.py 設定你的 LINE Channel Access Token!")
    else:
        if validate_token(LINE_CHANNEL_ACCESS_TOKEN):
            print("Token 有效!")
            if LINE_USER_ID != "YOUR_USER_ID_HERE":
                send_line_message(
                    LINE_CHANNEL_ACCESS_TOKEN,
                    LINE_USER_ID,
                    "測試訊息：水泥股票通知系統運作正常!"
                )
            else:
                print("請設定 LINE_USER_ID 後才能發送測試訊息")
        else:
            print("Token 無效，請確認是否正確設定!")
