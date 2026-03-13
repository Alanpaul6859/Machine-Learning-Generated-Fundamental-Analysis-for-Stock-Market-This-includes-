import yfinance as yf
import pandas as pd

def get_financial_data(ticker):

stock = yf.Ticker(ticker)
info = stock.info

data = {
"revenue_growth": info.get("revenueGrowth", 0),
"profit_margin": info.get("profitMargins", 0),
"debt_to_equity": info.get("debtToEquity", 0),
"return_on_equity": info.get("returnOnEquity", 0)
}

return pd.DataFrame([data])