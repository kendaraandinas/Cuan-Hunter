import pathlib, sys
import yfinance as yf

out = pathlib.Path('data'); out.mkdir(exist_ok=True)
tickers = [t.strip().upper() for t in open('tickers.txt') if t.strip()]
failed = []
for t in tickers + ['IHSG']:
    symbol = '^JKSE' if t == 'IHSG' else t + '.JK'
    try:
        d = yf.Ticker(symbol).history(period='18mo', auto_adjust=False)
        d = d.dropna(subset=['Open', 'High', 'Low', 'Close'])
        if len(d) < 62:
            raise ValueError('data terlalu pendek')
        cols = [c for c in ['Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume'] if c in d]
        d.index = d.index.strftime('%Y-%m-%d')
        d[cols].to_csv(out / f'{t}.csv', index_label='Date')
    except Exception as e:
        failed.append(f'{t}: {e}')
print('gagal:', failed)
if len(failed) > len(tickers) / 2:
    sys.exit(1)
