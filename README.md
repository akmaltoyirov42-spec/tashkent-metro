# Tashkent Metro Ridership — pandas & numpy EDA

![Python](https://img.shields.io/badge/python-3.11-blue)
![pandas](https://img.shields.io/badge/pandas-2.2-150458?logo=pandas)
![numpy](https://img.shields.io/badge/numpy-1.26-013243?logo=numpy)

Daily passenger data across 20 Tashkent metro stations, 4 lines, 2019–2024. Focus on pandas operations — pivot tables, rolling averages, resampling, groupby — and numpy for stats.

Data: generated from real Tashkent metro facts (official ridership ~250-300k/day system-wide).

---

## What the data shows

- COVID cut ridership by ~65% during March–June 2020. Recovered to pre-COVID levels by late 2021
- Olmazor and Beruniy are consistently the busiest stations — both serve dense residential areas in the west
- Weekends are about 22% quieter than weekdays across all lines
- Summer (Jul–Aug) sees a dip — a lot of Tashkent residents leave the city for the holidays
- Chilonzor line carries about 40% of total system ridership

---

## pandas techniques used

- `groupby` + `pivot_table` for cross-tabs
- `resample("YE")` for year-over-year totals
- `rolling(30).mean()` for trend smoothing
- `pct_change()` for YoY growth
- `pivot` for the monthly heatmap
- `between` for date range filtering

---

## Charts

| Daily ridership + rolling avg | Station ranking |
|---|---|
| ![daily](output/1_daily_ridership.png) | ![stations](output/2_station_ranking.png) |

| Weekday pattern | Line comparison |
|---|---|
| ![weekday](output/3_weekday_pattern.png) | ![lines](output/4_line_comparison.png) |

| Monthly heatmap |
|---|
| ![heatmap](output/5_monthly_heatmap.png) |

---

## Run it

```bash
git clone https://github.com/akmaltoyirov42-spec/tashkent-metro.git
cd tashkent-metro

pip install -r requirements.txt
python data/generate.py
python analysis.py
# plots → output/
```

---

## what's next

want to forecast ridership per station with a time-series model (prophet or SARIMA) — would help spot stations getting busier over time. also curious if i can detect anomalies automatically (covid drop, planned closures) instead of just eyeballing the chart.

---

pandas, numpy, matplotlib, seaborn
