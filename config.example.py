# 水泥股票爬蟲設定檔
# 複製此檔案為 config.py，並填入你的設定

# ======================
# LINE Messaging API 設定
# ======================
# 取得方式:
# 1. 到 https://developers.line.biz/ 登入
# 2. 建立一個 Provider (如果還沒有)
# 3. 建立一個 Messaging API Channel
# 4. 在 Channel 設定頁取得 Channel Access Token
# 5. 把你爸加為好友 (掃描 Channel 的 QR Code)

# Channel Access Token (在 LINE Developers Console 的 Messaging API 頁籤取得)
LINE_CHANNEL_ACCESS_TOKEN = "YOUR_CHANNEL_ACCESS_TOKEN_HERE"

# ======================
# 股票設定
# ======================
# 水泥類股代碼
CEMENT_STOCKS = {
    "1101": "台泥",
    "1102": "亞泥",
    "1103": "嘉泥",
    "1104": "環泥",
    "1108": "幸福",
    "1109": "信大",
    "1110": "東泥",
}
