import yfinance as  yf
import datetime
import json
import pytz
import os
import extract_config as ec

EST_TIMEZONE = pytz.timezone('America/New_York')
DOWNLOAD_DIRS = ec.DOWNLOAD_DIR

os.makedirs(DOWNLOAD_DIRS, exist_ok=True)

TICKERS = [
           'djt', # lol
           'googl', 'aapl', 'nvda', # tech stocks
           'voo', 'voog', 'spy', 'tqqq', 'sqqq',  # ETFs
           ]

def iso_to_mine(isoformatstr):
    date, time = isoformatstr.split('T')
    date = date.replace('-', '')
    time = time.replace(':', '.').replace('.', '')
    return '-'.join([date, time])

# ytickers = yf.Tickers(tickers)
def get_options_data(ticker, date):
    now = datetime.datetime.now(ec.EST_TIMEZONE)
    data = ticker.option_chain(date)
    return now, data

def main():
    for symbol in TICKERS:
        print(symbol)
        symbol = symbol.upper()
        ticker = yf.Ticker(symbol)
        options_exp_dates = ticker.options

        for exp_date in options_exp_dates:
            print(exp_date)
            try:
                print(f"Downloading {symbol}@{exp_date} option data.")
                now, data = get_options_data(ticker, exp_date)
                ts = now.timestamp()
                tzname = now.tzname()
                calls, puts, underlying = data

                prefix = f"{symbol}/{exp_date}/"
                file_prefix = DOWNLOAD_DIRS/prefix
                my_ts = iso_to_mine(now.isoformat())
                os.makedirs(file_prefix/"calls/", exist_ok=True)
                os.makedirs(file_prefix/"puts/", exist_ok=True)
                calls.to_csv(file_prefix/f"calls/{my_ts}.csv")
                puts.to_csv(file_prefix/f"puts/{my_ts}.csv")

            except Exception as e:
                print(e)

        try:
            """
            to_save should become:
            {**underlying, **{'ts': ts, 'tz': tzname}}

            Since 'symbol' is included and there are no exp_dates for stocks.
            """
            to_save = {**underlying, **{'ts': ts, 'tz': tzname, 'symbol': symbol}}
            """
            to_save = {'ts': ts, 'tz': tzname,
                       'symbol': symbol, 'exp_date': exp_date,
                        'underlying': underlying}
            """

            stock_prefix = file_prefix.parent/"stock/"
            os.makedirs(stock_prefix, exist_ok=True)
            print(stock_prefix/f"{my_ts}.json")
            with open(stock_prefix/f"{my_ts}.json", 'w') as wf:
                json.dump(to_save, wf, indent=2)

        except Exception as e:
            print(e)

if __name__ == "__main__":
    main()
