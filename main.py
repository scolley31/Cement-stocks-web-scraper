#!/usr/bin/env python3
"""
水泥股票爬蟲 + LINE 通知系統
每週執行一次，發送水泥類股週報給所有 Bot 好友
"""

from config import LINE_CHANNEL_ACCESS_TOKEN, CEMENT_STOCKS
from scraper.stock_fetcher import fetch_all_stocks, format_stock_message
from notifier.line_notify import broadcast_message, validate_token


def main():
    print("=" * 40)
    print("水泥股票通知系統啟動")
    print("=" * 40)

    # 1. 檢查 LINE 設定
    if LINE_CHANNEL_ACCESS_TOKEN == "YOUR_CHANNEL_ACCESS_TOKEN_HERE":
        print("\n錯誤: 請先在 config.py 設定 LINE_CHANNEL_ACCESS_TOKEN!")
        return

    # 2. 驗證 token
    print("\n正在驗證 LINE Channel Access Token...")
    if not validate_token(LINE_CHANNEL_ACCESS_TOKEN):
        print("錯誤: Token 無效，請確認是否正確設定!")
        return
    print("Token 驗證成功!")

    # 3. 爬取股票資料
    print("\n正在爬取水泥類股資訊...")
    stocks_data = fetch_all_stocks(CEMENT_STOCKS)

    # 4. 格式化訊息
    message = format_stock_message(stocks_data)
    print("\n" + "=" * 40)
    print("將發送以下訊息:")
    print("=" * 40)
    print(message)

    # 5. 廣播給所有好友
    print("\n正在廣播 LINE 通知...")
    success = broadcast_message(LINE_CHANNEL_ACCESS_TOKEN, message)

    if success:
        print("\n完成! 訊息已發送給所有 Bot 好友")
    else:
        print("\n發送失敗，請檢查網路連線或設定")


if __name__ == "__main__":
    main()
