"""Latest level, 12-month change and lows for 10-year government bond yields (OECD via FRED)."""
from pathlib import Path
raw = (Path(__file__).resolve().parent.parent / 'data' / 'fred_raw.txt').read_text().strip()
ys = {k: [int(x) / 100 for x in v.split(',')] for k, v in (p.split('=') for p in raw.split('|'))}
months = [f'{2000 + i // 12}-{i % 12 + 1:02d}' for i in range(len(ys['GB']))]
for c, a in ys.items():
    last_high = max((i for i in range(len(a) - 1) if a[i] >= a[-1]), default=None)
    print(c, months[-1], a[-1], 'chg 12m bp', round((a[-1] - a[-13]) * 100), 'low', min(a), months[a.index(min(a))],
          'last this high', months[last_high] if last_high is not None else 'never since 2000')
