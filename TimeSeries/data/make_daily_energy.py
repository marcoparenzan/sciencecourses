"""Writes daily_energy.csv: the simulated daily energy use (kWh) of a building, 104 weeks from a Monday.

usage: python make_daily_energy.py <destination-folder>

y_t = 500 + 0.08 t + w(weekday) + 60 cos(2 pi (t - 15) / 365.25) + x_t,  x_t = 0.6 x_{t-1} + e_t,  e_t ~ N(0, 12^2)
w = Mon..Sun: 40 45 45 40 30 -90 -110.  Seed 1. The values are invented: no real building was measured.
"""
import math
import random
import sys

WEEK = (40, 45, 45, 40, 30, -90, -110)
rng, x = random.Random(1), 0.0
lines = ["day,kwh"]
for t in range(728):
    x = 0.6 * x + rng.gauss(0, 12)
    y = 500 + 0.08 * t + WEEK[t % 7] + 60 * math.cos(2 * math.pi * (t - 15) / 365.25) + x
    lines.append(f"{t},{y:.1f}")
with open(f"{sys.argv[1]}/daily_energy.csv", "w", newline="\n") as out:
    out.write("\n".join(lines) + "\n")
