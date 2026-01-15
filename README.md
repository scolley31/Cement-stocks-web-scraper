# 水泥股票週報 LINE Bot

每週自動爬取台灣水泥類股資訊，透過 LINE 發送給所有 Bot 好友。

## 功能

- 爬取水泥類股（台泥、亞泥、嘉泥、環泥、幸福、信大、東泥）
- 顯示：股價、EPS、月營收
- 透過 LINE Messaging API 廣播給所有好友
- 支援 crontab 定時執行

## 訊息範例

```
水泥類股週報 (2026/01/15)

商品   成交    EPS    月營收
──────────────
台泥    25.05   -0.78  142.2億
亞泥    36.85    3.54   61.7億
嘉泥    14.10    0.42    2.7億
...
```

## 安裝

```bash
# 安裝依賴
pip install -r requirements.txt

# 複製設定檔並填入你的 LINE Token
cp config.example.py config.py
```

## 設定 LINE Bot

1. 到 [LINE Developers Console](https://developers.line.biz/) 登入
2. 建立 LINE Official Account（官方帳號）
3. 啟用 Messaging API
4. 取得 Channel Access Token
5. 將 Token 填入 `config.py`

## 使用

```bash
# 手動執行
python main.py

# 設定每週一早上 8 點自動執行
crontab -e
# 加入：0 8 * * 1 /path/to/father/run.sh
```

## 資料來源

- 股價、EPS：[Yahoo Finance](https://finance.yahoo.com/) (via yfinance)
- 月營收：[FinMind](https://finmindtrade.com/)
