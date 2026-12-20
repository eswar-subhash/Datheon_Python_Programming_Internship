"""Stock Portfolio Performance Tracker.

Enter ticker symbols, buy prices and share quantities. The program looks up
current prices, computes the total portfolio value and the percentage
gain/loss per holding, prints a formatted table and saves it to
'portfolio_summary.csv'.

Price lookup order for each ticker:
  1. Live price via yfinance (only if the library is installed and online)
  2. 'prices.csv' (columns: Symbol,Price) - a sample file you can edit
  3. Ask the user to type the current price
Tickers are checked against the S&P 500 dataset 'sp500.csv' if it is present.
"""

import csv
import os
from datetime import datetime

SP500_FILE = "sp500.csv"
PRICES_FILE = "prices.csv"
OUTPUT_FILE = "portfolio_summary.csv"


def load_sp500(path=SP500_FILE):
    """Return {symbol: company name} from the S&P 500 dataset, or {} if missing."""
    companies = {}
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                companies[row["Symbol"].upper()] = row["Security"]
    return companies


def load_prices(path=PRICES_FILE):
    """Return {symbol: price} from the sample prices file, or {} if missing."""
    prices = {}
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                try:
                    prices[row["Symbol"].upper()] = float(row["Price"])
                except (ValueError, KeyError):
                    continue
    return prices


def live_price(ticker):
    """Try to fetch a live price with yfinance. Return None if unavailable."""
    try:
        import yfinance as yf
        price = yf.Ticker(ticker).fast_info["last_price"]
        return float(price) if price else None
    except Exception:
        return None


def get_current_price(ticker, sample_prices):
    price = live_price(ticker)
    if price is not None:
        return price, "live"
    if ticker in sample_prices:
        return sample_prices[ticker], "prices.csv"
    return ask_float(f"  Current price for {ticker} not found. Enter it: $"), "manual"


def ask_float(prompt, minimum=0.0):
    """Keep asking until the user types a number greater than `minimum`."""
    while True:
        try:
            value = float(input(prompt))
            if value > minimum:
                return value
            print("  Please enter a number greater than 0.")
        except ValueError:
            print("  Invalid number, try again.")


def collect_positions(companies):
    """Ask the user for holdings. Positions: {ticker: {buy_price, quantity}}."""
    positions = {}
    print("Enter your holdings. Type 'done' as the ticker when finished.\n")
    while True:
        ticker = input("Ticker symbol: ").strip().upper()
        if ticker == "DONE":
            break
        if not ticker:
            continue
        if companies and ticker not in companies:
            print(f"  '{ticker}' is not in the S&P 500 dataset, check the spelling.")
            continue
        buy_price = ask_float("  Buy price per share: $")
        quantity = ask_float("  Number of shares: ")
        if ticker in positions:  # merge repeat buys using weighted average cost
            old = positions[ticker]
            total_qty = old["quantity"] + quantity
            old["buy_price"] = (
                old["buy_price"] * old["quantity"] + buy_price * quantity
            ) / total_qty
            old["quantity"] = total_qty
        else:
            positions[ticker] = {"buy_price": buy_price, "quantity": quantity}
    return positions


def analyse(positions, sample_prices, companies):
    """Return one result row per holding."""
    rows = []
    for ticker, pos in positions.items():
        current, source = get_current_price(ticker, sample_prices)
        invested = pos["buy_price"] * pos["quantity"]
        value = current * pos["quantity"]
        rows.append({
            "Ticker": ticker,
            "Company": companies.get(ticker, ""),
            "Shares": pos["quantity"],
            "Buy Price": pos["buy_price"],
            "Current Price": current,
            "Invested": invested,
            "Market Value": value,
            "Gain/Loss ($)": value - invested,
            "Gain/Loss (%)": (value - invested) / invested * 100,
            "Price Source": source,
        })
    return rows


def print_report(rows):
    header = f"{'Ticker':<8}{'Shares':>9}{'Buy':>11}{'Now':>11}{'Invested':>13}{'Value':>13}{'Gain/Loss':>13}{'%':>9}"
    print("\n" + "=" * len(header))
    print("PORTFOLIO PERFORMANCE")
    print("=" * len(header))
    print(header)
    print("-" * len(header))
    for r in rows:
        print(
            f"{r['Ticker']:<8}{r['Shares']:>9.2f}{r['Buy Price']:>11.2f}"
            f"{r['Current Price']:>11.2f}{r['Invested']:>13,.2f}"
            f"{r['Market Value']:>13,.2f}{r['Gain/Loss ($)']:>+13,.2f}"
            f"{r['Gain/Loss (%)']:>+8.2f}%"
        )
    invested = sum(r["Invested"] for r in rows)
    value = sum(r["Market Value"] for r in rows)
    gain = value - invested
    pct = gain / invested * 100 if invested else 0
    print("-" * len(header))
    print(f"{'TOTAL':<8}{'':>9}{'':>11}{'':>11}{invested:>13,.2f}{value:>13,.2f}{gain:>+13,.2f}{pct:>+8.2f}%")
    if rows:
        best = max(rows, key=lambda r: r["Gain/Loss (%)"])
        worst = min(rows, key=lambda r: r["Gain/Loss (%)"])
        print(f"\nBest performer : {best['Ticker']} ({best['Gain/Loss (%)']:+.2f}%)")
        print(f"Worst performer: {worst['Ticker']} ({worst['Gain/Loss (%)']:+.2f}%)")
    return invested, value, gain, pct


def save_summary(rows, totals, path=OUTPUT_FILE):
    invested, value, gain, pct = totals
    fields = ["Ticker", "Company", "Shares", "Buy Price", "Current Price",
              "Invested", "Market Value", "Gain/Loss ($)", "Gain/Loss (%)", "Price Source"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})
        writer.writerow({
            "Ticker": "TOTAL", "Invested": round(invested, 2),
            "Market Value": round(value, 2), "Gain/Loss ($)": round(gain, 2),
            "Gain/Loss (%)": round(pct, 2),
        })
    print(f"\nSummary saved to {path} ({datetime.now():%Y-%m-%d %H:%M})")


def main():
    companies = load_sp500()
    sample_prices = load_prices()
    positions = collect_positions(companies)
    if not positions:
        print("No holdings entered. Nothing to track.")
        return
    rows = analyse(positions, sample_prices, companies)
    totals = print_report(rows)
    save_summary(rows, totals)


if __name__ == "__main__":
    main()