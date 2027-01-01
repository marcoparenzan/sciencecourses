"""Writes the simulated data of the lessons 1.1 to 1.7. All values are invented; the seeds are fixed.

usage: python make_intro.py <Lectures/01-ideas-and-tools folder>
"""
import math
import random
import sys

root = sys.argv[1]


def write(folder, name, header, rows):
    with open(f"{root}/{folder}/{name}", "w", newline="\n") as out:
        out.write(",".join(header) + "\n")
        for row in rows:
            out.write(",".join(row) + "\n")


# 1.1: 200 days of a temperature, AR(1) with phi = 0.9 around 20, and the same values shuffled.
rng, x, values = random.Random(11), 0.0, []
for t in range(200):
    x = 0.9 * x + rng.gauss(0, 1)
    values.append(f"{20 + x:.2f}")
shuffled = values[:]
rng.shuffle(shuffled)
write("01-what-is-a-time-series", "temperature.csv", ["day", "value", "shuffled"],
      [[str(t), values[t], shuffled[t]] for t in range(200)])

# 1.2: 20 weeks of daily sales with a weekly pattern, a slow rise and one unusual day (day 100).
rng = random.Random(12)
week = (0, -5, -3, 2, 15, 30, -39)
write("02-four-questions", "sales.csv", ["day", "units"],
      [[str(t), f"{200 + 0.4 * t + week[t % 7] + rng.gauss(0, 4) + (60 if t == 100 else 0):.1f}"] for t in range(140)])

# 1.3: ten years of monthly values, trend x season x noise.
rng = random.Random(13)
write("03-trend-season-noise", "monthly.csv", ["month", "value"],
      [[str(t), f"{100 * 1.01 ** t * (1 + 0.25 * math.sin(2 * math.pi * t / 12)) * math.exp(rng.gauss(0, 0.03)):.3f}"]
       for t in range(120)])

# 1.4: 100 series of 200 independent shocks N(0, 1), one series per column.
rng = random.Random(14)
shocks = [[f"{rng.gauss(0, 1):.4f}" for _ in range(200)] for _ in range(100)]
write("04-white-noise-and-random-walk", "shocks.csv", [f"s{i}" for i in range(100)],
      [[shocks[i][t] for i in range(100)] for t in range(200)])

# 1.5: x, y following x five steps later; and 100 independent random walks of 300 steps.
rng = random.Random(5)
xs, rows = [], []
for t in range(300):
    xs.append(rng.gauss(0, 1))
    y = (0.9 * xs[t - 5] if t >= 5 else 0.0) + rng.gauss(0, 0.5)
    rows.append([str(t), f"{xs[t]:.4f}", f"{y:.4f}"])
write("05-correlation", "pairs.csv", ["t", "x", "y"], rows)
walks = []
for _ in range(100):
    level, path = 0.0, []
    for _ in range(300):
        level += rng.gauss(0, 1)
        path.append(f"{level:.4f}")
    walks.append(path)
write("05-correlation", "walks.csv", [f"w{i}" for i in range(100)], [[w[t] for w in walks] for t in range(300)])

# 1.6: a sensor with two spikes (samples 150 and 152) and a burst at samples 300-319; the truth is a column.
rng = random.Random(16)
rows = []
for t in range(500):
    odd = t in (150, 152) or 300 <= t < 320
    extra = (9 if t == 150 else 8 if t == 152 else 5 if 300 <= t < 320 else 0)
    rows.append([str(t), f"{50 + rng.gauss(0, 1) + extra:.3f}", "1" if odd else "0"])
write("06-what-is-an-outlier", "sensor.csv", ["t", "value", "truth"], rows)

# 1.7: 1000 waiting times with a long tail (log-normal).
rng = random.Random(17)
write("07-what-is-a-forecast", "waits.csv", ["i", "minutes"],
      [[str(i), f"{math.exp(rng.gauss(1.5, 0.8)):.3f}"] for i in range(1000)])
