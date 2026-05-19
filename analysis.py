import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path

OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", font_scale=1.1)
plt.rcParams["figure.dpi"] = 130

df = pd.read_csv("data/metro_ridership.csv", parse_dates=["date"])
print(f"Shape: {df.shape}")
print(f"Stations: {df['station'].nunique()}  |  Date range: {df['date'].min().date()} – {df['date'].max().date()}")


# total daily ridership across all stations
daily_total = df.groupby("date")["passengers"].sum().reset_index()
daily_total.columns = ["date", "total"]

fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(daily_total["date"], daily_total["total"] / 1000, linewidth=0.8, color="#2980b9", alpha=0.7)

# 30-day rolling average
rolling = daily_total["total"].rolling(30).mean()
ax.plot(daily_total["date"], rolling / 1000, color="#e74c3c", linewidth=2, label="30-day avg")

ax.axvspan(pd.Timestamp("2020-03-01"), pd.Timestamp("2020-07-01"),
           alpha=0.15, color="red", label="COVID lockdown")
ax.set_title("Total Daily Ridership — Tashkent Metro 2019–2024", fontweight="bold")
ax.set_ylabel("Passengers (thousands)")
ax.legend()
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}k"))
plt.tight_layout()
plt.savefig(OUTPUT / "1_daily_ridership.png")
plt.close()
print("Saved 1_daily_ridership.png")


# busiest stations
station_avg = df.groupby("station")["passengers"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(11, 7))
bars = ax.barh(station_avg.index, station_avg.values,
               color=sns.color_palette("Blues_r", len(station_avg)))
ax.bar_label(bars, fmt="%.0f", padding=4, fontsize=9)
ax.set_title("Average Daily Passengers by Station", fontweight="bold")
ax.set_xlabel("Avg daily passengers")
plt.tight_layout()
plt.savefig(OUTPUT / "2_station_ranking.png")
plt.close()
print("Saved 2_station_ranking.png")


# weekday pattern
DAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
weekday_avg = df.groupby("weekday")["passengers"].mean().reindex(DAY_ORDER)

fig, ax = plt.subplots(figsize=(10, 5))
colors = ["#e74c3c" if d in ["Saturday", "Sunday"] else "#3498db" for d in DAY_ORDER]
ax.bar(weekday_avg.index, weekday_avg.values, color=colors)
ax.set_title("Average Ridership by Day of Week", fontweight="bold")
ax.set_ylabel("Avg passengers per station")
plt.tight_layout()
plt.savefig(OUTPUT / "3_weekday_pattern.png")
plt.close()
print("Saved 3_weekday_pattern.png")


# line comparison over years using pivot table
line_year = df.groupby(["year", "line"])["passengers"].sum().reset_index()
pivot = line_year.pivot(index="year", columns="line", values="passengers") / 1_000_000

fig, ax = plt.subplots(figsize=(11, 5))
pivot.plot(ax=ax, marker="o", linewidth=2)
ax.axvline(2020, color="gray", linestyle="--", linewidth=1, alpha=0.6, label="COVID")
ax.set_title("Annual Ridership by Line (millions)", fontweight="bold")
ax.set_ylabel("Passengers (millions)")
ax.legend(title="Line")
plt.tight_layout()
plt.savefig(OUTPUT / "4_line_comparison.png")
plt.close()
print("Saved 4_line_comparison.png")


# monthly seasonality heatmap — pivot with pandas
monthly = df.groupby(["year", "month"])["passengers"].sum().reset_index()
monthly_pivot = monthly.pivot(index="year", columns="month", values="passengers")
monthly_pivot.columns = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

fig, ax = plt.subplots(figsize=(13, 5))
sns.heatmap(monthly_pivot / 1_000_000, annot=True, fmt=".1f", cmap="YlOrRd",
            linewidths=0.4, ax=ax, cbar_kws={"label": "Passengers (M)"})
ax.set_title("Monthly Ridership Heatmap (millions) — all stations combined", fontweight="bold")
plt.tight_layout()
plt.savefig(OUTPUT / "5_monthly_heatmap.png")
plt.close()
print("Saved 5_monthly_heatmap.png")


# numpy stats
passengers = df["passengers"].values
print("\nSystem stats:")
print(f"  Mean daily per station:    {np.mean(passengers):,.0f}")
print(f"  Median:                    {np.median(passengers):,.0f}")
print(f"  Std:                       {np.std(passengers):,.0f}")
print(f"  90th percentile:           {np.percentile(passengers, 90):,.0f}")

covid_avg = df[df["date"].between("2020-03-01","2020-06-30")]["passengers"].mean()
normal_avg = df[df["year"] == 2019]["passengers"].mean()
print(f"\n  COVID drop:                {(1 - covid_avg/normal_avg)*100:.0f}% below 2019 baseline")
print(f"  Weekend vs weekday:        {df[df['weekday'].isin(['Saturday','Sunday'])]['passengers'].mean() / df[~df['weekday'].isin(['Saturday','Sunday'])]['passengers'].mean():.2f}x")

# year-over-year growth using pandas pct_change
yoy = daily_total.set_index("date").resample("YE")["total"].sum()
yoy_growth = yoy.pct_change() * 100
print("\nYear-over-year ridership change:")
for yr, pct in yoy_growth.dropna().items():
    print(f"  {yr.year}: {pct:+.1f}%")

print("\nDone — plots in output/")
