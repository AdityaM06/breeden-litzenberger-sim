import pandas as pd
import yfinance as yf
import datetime
import os
import warnings

from bl_trading.config import TradingConfig
from bl_trading.rnd import compute_rnd

warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.simplefilter(action='ignore', category=FutureWarning)

# --- Configuration ---
PROXIMITY_THRESHOLD = 0.015
STOP_LOSS_PCT = 0.05
RISK_FREE_RATE = TradingConfig.risk_free_rate_annual


def fetch_live_option_chain(ticker_symbol, expiration_index=0):
    """
    DATA FETCHING ONLY. Pulls the current live chain from yfinance.
    Returns (current_price, strikes, mid_prices, years_to_expiry) or four Nones.
    """
    stock = yf.Ticker(ticker_symbol)
    try:
        hist = stock.history(period="1d")
        if hist.empty:
            return None, None, None, None
        current_price = hist['Close'].iloc[-1]
        expirations = stock.options
        if not expirations:
            return None, None, None, None
        selected_date = expirations[min(expiration_index, len(expirations) - 1)]
    except Exception:
        return None, None, None, None

    try:
        opt_chain = stock.option_chain(selected_date)
        # A zero bid or ask means no live two-sided quote, so its midpoint is meaningless
        calls = opt_chain.calls
        calls = calls[(calls['bid'] > 0) & (calls['ask'] > 0)].copy()
        calls['mid_price'] = (calls['bid'] + calls['ask']) / 2
        calls = calls[(calls['volume'] > 0) | (calls['openInterest'] > 0)]
        calls = calls[calls['mid_price'] > 0.01]
        if len(calls) < 5:
            return None, None, None, None
        days = (datetime.date.fromisoformat(selected_date) - datetime.date.today()).days
        return current_price, calls['strike'].values, calls['mid_price'].values, max(days, 1) / 365
    except Exception:
        return None, None, None, None


def analyze_sentiment(ticker_symbol, expiration_index=0):
    current_price, strikes, mid_prices, years = fetch_live_option_chain(ticker_symbol, expiration_index)
    if current_price is None:
        return None, None, None
    _, _, consensus_price, confidence = compute_rnd(strikes, mid_prices, current_price, years, RISK_FREE_RATE)
    if consensus_price is None:
        return None, None, None
    return current_price, consensus_price, confidence


class DynamicTrader:
    def __init__(self, filename='dynamic_trades_2.0.csv'):
        self.filename = filename
        if not os.path.exists(self.filename):
            df = pd.DataFrame(columns=[
                'Date', 'Ticker', 'Type', 'Entry_Price', 'Initial_Target',
                'Status', 'Exit_Price', 'Exit_Date', 'PnL', 'Confidence'
            ])
            df.to_csv(self.filename, index=False)
            print(f"Initialized new trade log: {self.filename}")

    def place_trade(self, ticker, signal_threshold=0.02, min_confidence=0.15, allow_short=True):
        """Open a trade if there is a signal. Returns whether market data was usable (None if not needed)."""
        try:
            df = pd.read_csv(self.filename)
            if not df.empty:
                existing_trade = df[(df['Ticker'] == ticker) & (df['Status'] == 'OPEN')]
                if not existing_trade.empty:
                    print(f"  --- Skipping {ticker}: Position already OPEN")
                    return None
        except (FileNotFoundError, pd.errors.EmptyDataError):
            pass

        current, consensus, confidence = analyze_sentiment(ticker, expiration_index=2)
        if current is None:
            return False

        diff_pct = (consensus - current) / current
        trade_type = "NEUTRAL"
        if diff_pct > signal_threshold:
            trade_type = "LONG"
        elif diff_pct < -signal_threshold:
            trade_type = "SHORT"

        if trade_type == "SHORT" and not allow_short:
            print(f"  --- SHORT signal on {ticker} ignored (allow_short=False)")
            return True

        if trade_type != "NEUTRAL":
            print(f"Ticker: {ticker:<6} | Gap: {diff_pct:>6.2%} | Conf: {confidence:.2%}")
            if confidence < min_confidence:
                print(f"  --- REJECTED: Low Confidence ({confidence:.2%} < {min_confidence:.2%})")
                return True
            self._log_trade(ticker, trade_type, current, consensus, confidence)
            print(f"  >>> TRADE OPENED: {trade_type} {ticker} (High Conviction)")
        return True

    def _log_trade(self, ticker, trade_type, entry, target, confidence):
        new_row = pd.DataFrame([{
            'Date': datetime.date.today(),
            'Ticker': ticker,
            'Type': trade_type,
            'Entry_Price': entry,
            'Initial_Target': target,
            'Status': 'OPEN',
            'Exit_Price': 0.0,
            'Exit_Date': '',
            'PnL': 0.0,
            'Confidence': confidence
        }])
        # Match the file's own column order, which differs between log versions
        columns = pd.read_csv(self.filename, nrows=0).columns
        new_row.reindex(columns=columns).to_csv(self.filename, mode='a', header=False, index=False)

    def update_portfolio(self):
        try:
            df = pd.read_csv(self.filename)
            if df.empty:
                return
            # Blank or text date columns reject date values in pandas 3
            df['Exit_Date'] = df['Exit_Date'].astype(object)
        except Exception:
            return

        updates_made = False
        for i, row in df.iterrows():
            if row['Status'] == 'OPEN':
                ticker = row['Ticker']
                entry_price = row['Entry_Price']
                trade_type = row['Type']

                current_price, dynamic_target, _ = analyze_sentiment(ticker, expiration_index=2)
                if current_price is None:
                    print(f"Could not fetch update for {ticker}")
                    continue

                gap_to_target = abs(current_price - dynamic_target) / current_price
                close_trade = False
                exit_reason = ""

                if gap_to_target < PROXIMITY_THRESHOLD:
                    close_trade, exit_reason = True, "Target Hit"
                elif trade_type == 'LONG' and current_price < entry_price * (1 - STOP_LOSS_PCT):
                    close_trade, exit_reason = True, "Stop Loss"
                elif trade_type == 'SHORT' and current_price > entry_price * (1 + STOP_LOSS_PCT):
                    close_trade, exit_reason = True, "Stop Loss"

                if close_trade:
                    updates_made = True
                    df.at[i, 'Status'] = 'CLOSED'
                    df.at[i, 'Exit_Price'] = current_price
                    df.at[i, 'Exit_Date'] = datetime.date.today()
                    if trade_type == 'LONG':
                        pnl = (current_price - entry_price) / entry_price
                    else:
                        pnl = (entry_price - current_price) / entry_price
                    df.at[i, 'PnL'] = pnl
                    print(f"CLOSING {ticker} ({exit_reason}) | PnL: {pnl:.2%} | Target Was: ${dynamic_target:.2f}")

        if updates_made:
            df.to_csv(self.filename, index=False)


def scan(bot, watchlist):
    """Look for trades across the watchlist, failing if no market data arrived at all."""
    results = [bot.place_trade(ticker) for ticker in watchlist]
    print(f"\nUsable option data: {results.count(True)} of {len(results) - results.count(None)} tickers checked")
    if False in results and True not in results:
        raise SystemExit("No usable market data for any ticker (download blocked, or market closed?)")


if __name__ == '__main__':
    bot = DynamicTrader()
    print("\n--- Updating Open Positions ---")
    bot.update_portfolio()

    print("\n--- Scanning for New Trades ---")
    watchlist = [
        'AAPL', 'MSFT', 'GOOG', 'AMZN', 'NVDA', 'META', 'TSLA', 'NFLX', 'ORCL', 'ADBE', 'CRM', 'IBM',
        'AMD', 'AVGO', 'INTC', 'QCOM', 'MU', 'TSM', 'ARM', 'TXN', 'AMAT',
        'SPY', 'QQQ', 'IWM', 'DIA', 'TLT', 'HYG', 'GLD', 'SLV', 'GDX', 'XLE', 'XLF', 'XLK', 'XBI', 'ARKK', 'SMH',
        'JPM', 'BAC', 'C', 'WFC', 'GS', 'MS', 'V', 'MA', 'PYPL', 'XYZ', 'COIN',
        'WMT', 'TGT', 'COST', 'HD', 'LOW', 'NKE', 'SBUX', 'MCD', 'CMG', 'KO', 'PEP', 'PG', 'DIS', 'ROKU',
        'XOM', 'CVX', 'OXY', 'SLB', 'GE', 'CAT', 'BA', 'LMT', 'RTX', 'F', 'GM', 'UPS',
        'LLY', 'UNH', 'JNJ', 'PFE', 'MRK', 'ABBV',
        'PLTR', 'UBER', 'LYFT', 'SHOP', 'SNOW', 'DDOG', 'DKNG', 'SOFI', 'HOOD', 'MARA', 'RIOT', 'GME', 'AMC',
        'BABA', 'JD', 'PDD', 'NIO',
        'AC.TO', 'CIEN', 'AA', 'BE'
    ]
    print(f"Scanning {len(watchlist)} tickers for high-probability setups...")
    scan(bot, watchlist)
    print("\nScan Complete.")
