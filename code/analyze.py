# Linear trend of annual mean temperature (demo for the lecture)
import csv
from statistics import linear_regression

with open("data/temperature.csv") as f:
    rows = list(csv.DictReader(f))

years = [int(r["year"]) for r in rows]
temps = [float(r["mean_temp_C"]) for r in rows]
slope, intercept = linear_regression(years, temps)

print(f"Stations: {sorted({r['station'] for r in rows})}")
print(f"Years: {years[0]}-{years[-1]} (n={len(years)})")
print(f"Trend: {slope * 10:+.2f} degC per decade")
