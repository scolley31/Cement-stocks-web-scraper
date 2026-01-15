"""
股票資料爬取模組
使用 yfinance 取得股價和財務資料
"""

import yfinance as yf
import requests
from datetime import datetime
from typing import Dict, List, Optional


def fetch_stock_info(stock_id: str, stock_name: str) -> Dict:
    """
    使用 yfinance 取得股票完整資訊
    """
    result = {
        "stock_id": stock_id,
        "name": stock_name,
        "price": None,
        "eps": None,
        "monthly_revenue": None,
        "revenue_month": None,
    }

    try:
        symbol = f"{stock_id}.TW"
        stock = yf.Ticker(symbol)
        info = stock.info

        # 股價
        result["price"] = info.get("currentPrice") or info.get("regularMarketPrice")

        # EPS
        result["eps"] = info.get("trailingEps")

    except Exception as e:
        print(f"取得 {stock_id} 資訊失敗: {e}")

    # 取得月營收
    revenue_data = fetch_monthly_revenue(stock_id)
    if revenue_data:
        result["monthly_revenue"] = revenue_data["revenue"]
        result["revenue_month"] = f"{revenue_data['year']}/{revenue_data['month']}"

    return result


def fetch_monthly_revenue(stock_id: str) -> Optional[Dict]:
    """
    從 FinMind API 取得最新月營收
    """
    url = "https://api.finmindtrade.com/api/v4/data"
    params = {
        "dataset": "TaiwanStockMonthRevenue",
        "data_id": stock_id,
        "start_date": "2024-01-01"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if data.get("data"):
            latest = data["data"][-1]  # 最新一筆
            return {
                "revenue": latest["revenue"],
                "year": latest["revenue_year"],
                "month": latest["revenue_month"]
            }
    except Exception as e:
        print(f"取得 {stock_id} 月營收失敗: {e}")

    return None


def fetch_all_stocks(stocks: Dict[str, str]) -> List[Dict]:
    """
    取得所有股票的資訊
    """
    results = []

    for stock_id, stock_name in stocks.items():
        print(f"正在取得 {stock_id} {stock_name} 的資訊...")
        stock_info = fetch_stock_info(stock_id, stock_name)
        results.append(stock_info)

    return results


def format_stock_message(stocks_data: List[Dict]) -> str:
    """
    將股票資料格式化為 LINE 訊息（表格格式）
    """
    today = datetime.now().strftime("%Y/%m/%d")

    lines = [f"水泥類股週報 ({today})"]
    lines.append("")
    lines.append("商品   成交    EPS    月營收")
    lines.append("─" * 14)

    for stock in stocks_data:
        name = stock["name"][:2]  # 取前2字

        # 股價
        if stock["price"]:
            price_str = f"{stock['price']:.2f}"
        else:
            price_str = "-"

        # EPS
        if stock["eps"] is not None:
            eps_str = f"{stock['eps']:.2f}"
        else:
            eps_str = "-"

        # 月營收（億元）
        if stock.get("monthly_revenue"):
            rev = stock["monthly_revenue"] / 100000000
            if rev >= 1:
                rev_str = f"{rev:.1f}億"
            else:
                rev_str = f"{stock['monthly_revenue'] / 10000:.0f}萬"
        else:
            rev_str = "-"

        lines.append(f"{name}   {price_str:>6}  {eps_str:>6}  {rev_str:>6}")

    return "\n".join(lines)


if __name__ == "__main__":
    from config import CEMENT_STOCKS

    stocks_data = fetch_all_stocks(CEMENT_STOCKS)
    message = format_stock_message(stocks_data)
    print(message)
