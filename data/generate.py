"""
Tashkent Metro daily ridership data (2019-2024).

Tashkent metro has 4 lines and 29 stations.
Real ridership facts:
- Total system carries ~250-300k passengers/day
- Dropped ~60% during COVID lockdown (spring 2020)
- Recovered fully by 2021
- Busiest stations: Olmazor, Beruniy, Paxtakor, Kosmonavtlar
- Weekends are ~20% quieter than weekdays
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

STATIONS = {
    "Chilonzor":    {"line": "Chilonzor", "base": 9500},
    "Mirzo Ulugbek":{"line": "Chilonzor", "base": 7800},
    "Paxtakor":     {"line": "Chilonzor", "base": 13000},
    "Amir Temur Xiyoboni": {"line": "Chilonzor", "base": 11500},
    "Hamid Olimjon":{"line": "Chilonzor", "base": 8200},
    "Beruniy":      {"line": "Chilonzor", "base": 14000},
    "Olmazor":      {"line": "Chilonzor", "base": 15500},
    "Buyuk Ipak Yoli": {"line": "Chilonzor", "base": 9000},
    "Yunusabad":    {"line": "Yunusabad", "base": 8800},
    "Turkiston":    {"line": "Yunusabad", "base": 6500},
    "Minor":        {"line": "Yunusabad", "base": 5900},
    "Pushkin":      {"line": "Yunusabad", "base": 7200},
    "Kosmonavtlar": {"line": "Uzbekistan", "base": 12500},
    "Milliy Bog":   {"line": "Uzbekistan", "base": 9100},
    "Tinchlik":     {"line": "Uzbekistan", "base": 7600},
    "Chorsu":       {"line": "Uzbekistan", "base": 11800},
    "Novza":        {"line": "Uzbekistan", "base": 8400},
    "Shayhontohur": {"line": "Circle",     "base": 7000},
    "Abdulla Qodiriy": {"line": "Circle",  "base": 6800},
    "Alisher Navoi":{"line": "Circle",     "base": 10200},
}

dates = pd.date_range("2019-01-01", "2024-12-31", freq="D")
rows = []

for station, info in STATIONS.items():
    for date in dates:
        base = info["base"]

        # weekends are quieter
        weekend_factor = 0.78 if date.dayofweek >= 5 else 1.0

        # summer dip (people leave the city)
        summer_factor = 0.88 if date.month in [7, 8] else 1.0

        # COVID lockdown Mar-Jun 2020
        covid_factor = 0.35 if (date.year == 2020 and date.month in [3, 4, 5, 6]) else 1.0

        # gradual recovery 2021
        recovery_factor = 0.85 if date.year == 2021 else 1.0

        # slight year-on-year growth
        growth = 1 + (date.year - 2019) * 0.03

        passengers = int(base * weekend_factor * summer_factor * covid_factor * recovery_factor * growth
                         * rng.uniform(0.92, 1.08))

        rows.append({
            "date":       date,
            "station":    station,
            "line":       info["line"],
            "passengers": passengers,
            "weekday":    date.day_name(),
            "month":      date.month,
            "year":       date.year,
        })

df = pd.DataFrame(rows)
df.to_csv("data/metro_ridership.csv", index=False)
print(f"Saved {len(df):,} rows  ({len(STATIONS)} stations × {len(dates)} days)")
