# Sovereign Debt Monitor: 10-Year Government Bond Yields

**Interactive page:** https://leepinpin1225-hub.github.io/#p3

Monthly 10-year yields for the UK, US, Japan and France since 2000, with the latest level, 12-month change and historical context.

## Findings (October 2026, monthly averages)

| Country | 10y yield | Change in 12 months | Last time this high | Low since 2000 |
|---|---|---|---|---|
| UK | 5.34% | +77bp | 2007 | 0.21% (2020-07) |
| US | 5.13% | +107bp | 2002 | 0.62% (2020-07) |
| France | 4.89% | +145bp | 2002 | -0.34% (2019-08) |
| Japan | 2.76% | +110bp | Sep 2026 peak 3.05% | -0.28% (2019-08) |

UK, 2022: 2.33% in August, 3.5% in September and 4.11% in October, after the mini-budget, then 3.42% in November. Monthly averages smooth the intraday peaks.

## Repository

```
data/fred_raw.txt               four series in basis points, Jan 2000 to Oct 2026
src/yields.py                   latest, 12-month change, lows, last time this high
sql/lab_sovereign_yields.sql    SSMS lab: LAG, self-join spreads, PIVOT, rolling averages
```

## Source

OECD long-term government bond yields (10-year), monthly, via FRED, Federal Reserve Bank of St. Louis: IRLTLT01GBM156N, IRLTLT01USM156N, IRLTLT01JPM156N, IRLTLT01FRM156N.

Built with Python and T-SQL, with Claude as a coding assistant. Every figure was checked against its source file.

Pin-Hsuan (Jane) Lee, University of Warwick
