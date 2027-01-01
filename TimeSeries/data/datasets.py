"""The simulated data sets of the course. Every value is invented; every seed is fixed.

Each function returns (header, rows). The lessons name the sets they use; the builder writes <name>.csv next to the notebook.
usage: python datasets.py <name> <destination-folder>
"""
import math
import random
import sys


def table(header, *columns):
    return header, [[v if isinstance(v, str) else f"{v:.4f}" for v in row] for row in zip(*columns)]


def gauss(seed, n, sigma=1.0):
    rng = random.Random(seed)
    return [rng.gauss(0, sigma) for _ in range(n)]


def arma(seed, n, phi=(), theta=(), const=0.0, sigma=1.0, burn=200):
    rng, y, e = random.Random(seed), [], []
    for t in range(n + burn):
        e.append(rng.gauss(0, sigma))
        v = const + e[t]
        v += sum(p * y[t - i - 1] for i, p in enumerate(phi) if t > i)
        v += sum(q * e[t - j - 1] for j, q in enumerate(theta) if t > j)
        y.append(v)
    return y[burn:]


def cumulate(values, start=0.0):
    out, level = [], start
    for v in values:
        level += v
        out.append(level)
    return out


def index(n):
    return [str(t) for t in range(n)]


def noise():
    return table(["t", "value"], index(500), [20 + v for v in gauss(21, 500)])


def walk():
    return table(["t", "value"], index(500), cumulate(gauss(22, 500), 100))


def driftwalk():
    return table(["t", "value"], index(500), cumulate([0.3 + v for v in gauss(23, 500)], 50))


def energy():
    """The daily energy of lesson 2.7: see make_daily_energy.py."""
    week = (40, 45, 45, 40, 30, -90, -110)
    rng, x, values = random.Random(1), 0.0, []
    for t in range(728):
        x = 0.6 * x + rng.gauss(0, 12)
        values.append(f"{500 + 0.08 * t + week[t % 7] + 60 * math.cos(2 * math.pi * (t - 15) / 365.25) + x:.1f}")
    return table(["day", "kwh"], index(728), values)


def demand():
    """Spare parts sold per day: small counts, many zeros."""
    rng, out = random.Random(25), []
    for t in range(200):
        limit, k, p = math.exp(-1.6), 0, rng.random()
        while p > limit:
            p *= rng.random()
            k += 1
        out.append(float(k))
    return table(["day", "units"], index(200), out)


def curve():
    """A smooth rise with noise, 60 points."""
    e = gauss(26, 60, 3)
    return table(["t", "value"], index(60), [20 + 0.9 * t - 0.006 * t * t + e[t] for t in range(60)])


def ar1():
    return table(["t", "value"], index(800), arma(27, 800, phi=(0.85,), const=1.5))


def ar2():
    return table(["t", "value"], index(600), arma(31, 600, phi=(1.2, -0.5), const=3.0))


def ma1():
    return table(["t", "value"], index(600), arma(32, 600, theta=(0.8,), const=10.0))


def level():
    """A hidden level that drifts (sd 1) seen through noise (sd 3). Columns: observed, true level."""
    truth = cumulate(gauss(41, 300, 1.0), 50)
    noise = gauss(42, 300, 3.0)
    return table(["t", "value", "truth"], index(300), [a + b for a, b in zip(truth, noise)], truth)


def trend():
    """A level with a slope that changes twice."""
    e, out, value = gauss(43, 200, 2.0), [], 100.0
    for t in range(200):
        value += 0.8 if t < 70 else (-0.3 if t < 130 else 0.5)
        out.append(value + e[t])
    return table(["t", "value"], index(200), out)


def saturating():
    """Adoption that slows down."""
    e = gauss(44, 120, 1.5)
    return table(["t", "value"], index(120), [100 - 80 * math.exp(-t / 35) + e[t] for t in range(120)])


def season():
    """Twelve years of monthly values: trend plus an additive season."""
    e = gauss(45, 144, 3.0)
    shape = (-20, -16, -6, 2, 10, 18, 24, 20, 8, -6, -14, -20)
    return table(["month", "value"], index(144), [200 + 0.6 * t + shape[t % 12] + e[t] for t in range(144)])


def monthly():
    """The multiplicative series of lesson 1.3: see make_intro.py."""
    rng = random.Random(13)
    return table(["month", "value"], index(120),
                 [100 * 1.01 ** t * (1 + 0.25 * math.sin(2 * math.pi * t / 12)) * math.exp(rng.gauss(0, 0.03)) for t in range(120)])


def spiked():
    """The monthly series of season() with three wild months."""
    header, rows = season()
    for month, extra in ((40, 60.0), (41, 45.0), (95, -55.0)):
        rows[month][1] = f"{float(rows[month][1]) + extra:.4f}"
    return header, rows


def hourly():
    """Eight weeks of hourly load: a daily shape, a weekly shape and noise."""
    e = gauss(51, 1344, 2.0)
    daily = [20 * math.sin(2 * math.pi * (h - 9) / 24) + 6 * math.sin(4 * math.pi * h / 24) for h in range(24)]
    return table(["hour", "load"], index(1344),
                 [100 + daily[t % 24] + (-15 if (t // 24) % 7 >= 5 else 6) + e[t] for t in range(1344)])


def arma11():
    return table(["t", "value"], index(600), arma(61, 600, phi=(0.7,), theta=(0.5,), const=3.0))


def integrated():
    """An ARMA(1,1) with a small mean, summed once: an ARIMA(1,1,1)."""
    return table(["t", "value"], index(400), cumulate(arma(62, 400, phi=(0.6,), theta=(0.3,), const=0.2), 100))


def airline():
    """Twelve years of monthly values from (1-B)(1-B^12) y = (1-0.4B)(1-0.6B^12) e: a season that slowly changes."""
    e = gauss(63, 144, 2.0)
    shape = (-20, -16, -6, 2, 10, 18, 24, 20, 8, -6, -14, -20)
    y = [200 + 0.8 * t + shape[t % 12] for t in range(13)]
    for t in range(13, 144):
        y.append(y[t - 1] + y[t - 12] - y[t - 13] + e[t] - 0.4 * e[t - 1] - 0.6 * e[t - 12] + 0.24 * e[t - 13])
    return table(["month", "value"], index(144), y)


def garch_shocks(seed, n, omega, alpha, beta, burn=300):
    rng, out = random.Random(seed), []
    variance, shock = omega / (1 - alpha - beta), 0.0
    for t in range(n + burn):
        variance = omega + alpha * shock * shock + beta * variance
        shock = math.sqrt(variance) * rng.gauss(0, 1)
        out.append(shock)
    return out[burn:]


def returns():
    """Daily percentage changes with volatility that clusters: GARCH(1,1), omega 0.05, alpha 0.10, beta 0.85."""
    return table(["day", "change"], index(1500), garch_shocks(71, 1500, 0.05, 0.10, 0.85))


def arch():
    """ARCH(1): omega 0.5, alpha 0.5."""
    return table(["day", "change"], index(1500), garch_shocks(72, 1500, 0.5, 0.5, 0.0))


def leadlag():
    """x is an AR(1); y follows x four steps later, plus noise."""
    x = arma(73, 404, phi=(0.8,))
    e = gauss(74, 400, 1.0)
    return table(["t", "x", "y"], index(400), x[4:], [0.8 * x[t] + e[t] for t in range(400)])


def walks():
    """a and b are independent random walks; c is tied to a: c = 2 + 0.5 a + noise."""
    a = cumulate(gauss(75, 300), 50)
    b = cumulate(gauss(76, 300), 50)
    e = gauss(77, 300)
    return table(["t", "a", "b", "c"], index(300), a, b, [2 + 0.5 * a[t] + e[t] for t in range(300)])


def var2():
    """A VAR(1) in which x drives y and y does not drive x."""
    rng, x, y, rows_x, rows_y = random.Random(78), 0.0, 0.0, [], []
    for t in range(700):
        x, y = 1.0 + 0.6 * x + rng.gauss(0, 1), 0.5 + 0.4 * x + 0.5 * y + rng.gauss(0, 1)
        rows_x.append(x)
        rows_y.append(y)
    return table(["t", "x", "y"], index(500), rows_x[200:], rows_y[200:])


def sales():
    """Daily sales that depend on temperature and weekends, with errors that remember."""
    e = arma(79, 730, phi=(0.7,), sigma=6.0)
    noise = arma(80, 730, phi=(0.8,), sigma=2.0)
    temp = [15 - 10 * math.cos(2 * math.pi * (t - 20) / 365.25) + noise[t] for t in range(730)]
    weekend = [1.0 if t % 7 >= 5 else 0.0 for t in range(730)]
    return table(["day", "sales", "temperature", "weekend"], index(730),
                 [50 + 2.0 * temp[t] + 15 * weekend[t] + e[t] for t in range(730)], temp, weekend)


def sensor():
    """A slowly moving reading with isolated spikes and one long plateau. fault: 1 spike, 2 plateau."""
    e = gauss(81, 600, 0.5)
    value = [20 + 3 * math.sin(2 * math.pi * t / 400) + e[t] for t in range(600)]
    fault = [0.0] * 600
    for t, extra in ((80, 4.0), (170, -3.5), (171, -3.0), (300, 5.0), (520, 3.0)):
        value[t] += extra
        fault[t] = 1.0
    for t in range(400, 450):
        value[t] += 4.0
        fault[t] = 2.0
    return table(["t", "value", "fault"], index(600), value, fault)


def pv():
    """A photovoltaic plant, three days from 6:00 to 18:00, one sample a minute.
    fault: 1 arcing at a connector (day 2), 2 one string of four lost (day 3)."""
    rng = random.Random(82)
    irradiance, current, fault = [], [], []
    cloud = 1.0
    for t in range(2160):
        minute, day = t % 720, t // 720
        cloud += 0.03 * (1.0 - cloud) + rng.gauss(0, 0.03 if day else 0.01)
        if rng.random() < 0.004:
            cloud -= 0.4
        factor = min(1.0, max(0.25, cloud))
        g = 1000 * math.sin(math.pi * (minute + 0.5) / 720) ** 1.2 * factor
        i = 0.04 * g * 0.97 + rng.gauss(0, 0.12)
        kind = 0.0
        if day == 1 and 300 <= minute < 345:
            kind = 1.0
            i += rng.gauss(0, 0.5)
            if rng.random() < 0.35:
                i -= rng.uniform(3, 9)
        if day == 2 and 380 <= minute < 470:
            kind = 2.0
            i *= 0.75
        irradiance.append(g + rng.gauss(0, 1.5))
        current.append(i)
        fault.append(kind)
    return table(["minute", "irradiance", "current", "fault"], index(2160), irradiance, current, fault)


def line():
    """One hour of a production line, one sample a second.
    fault: 1 jam (a current peak, then a stop), 2 a bearing that wears, 3 overheating."""
    rng = random.Random(83)
    rows = {k: [] for k in ("current", "vibration", "temperature", "running", "pieces", "good", "fault")}
    for t in range(3600):
        jam = 900 <= t < 915 or 2400 <= t < 2415
        stopped = 915 <= t < 1095 or 2415 <= t < 2535
        bearing = 1400 <= t < 2100
        heat = 2750 <= t < 3250
        kind = 1.0 if jam else 2.0 if bearing else 3.0 if heat else 0.0
        current = 0.0 if stopped else 12 + rng.gauss(0, 0.2) + (4.5 if jam else 0.0)
        vibration = 2.0 + rng.gauss(0, 0.12) + (0.45 * min(1.0, (t - 1400) / 400) if bearing else 0.0)
        over = 0.0
        if heat:
            # Up to the alarm limit, a long hover around it, higher, and back.
            points = ((2750, 0.0), (2900, 22.0), (3020, 23.6), (3070, 28.0), (3150, 28.0), (3250, 0.0))
            for (a, va), (b, vb) in zip(points, points[1:]):
                if a <= t < b:
                    over = va + (vb - va) * (t - a) / (b - a)
        temperature = 52 + rng.gauss(0, 0.6) + over
        speed = 0.0 if stopped or jam else 0.9 if bearing else 1.0
        pieces = speed
        bad = 0.08 if heat and temperature > 70 else 0.01
        rows["current"].append(current)
        rows["vibration"].append(0.0 if stopped else vibration)
        rows["temperature"].append(temperature)
        rows["running"].append(0.0 if stopped else 1.0)
        rows["pieces"].append(pieces)
        rows["good"].append(pieces * (1 - bad))
        rows["fault"].append(kind)
    return table(["t", *rows], index(3600), *rows.values())


def building():
    """Seven days of a building, one sample every 15 minutes. fault: 1 something left on at night, 2 a plant stopped at midday."""
    e = gauss(84, 672, 1.0)
    load, fault = [], []
    for t in range(672):
        hour, day = (t % 96) / 4, t // 96
        v = 40 + 60 / (1 + math.exp(-(hour - 7.5) * 2.5)) / (1 + math.exp((hour - 18) * 2)) + e[t]
        kind = 0.0
        if day == 4 and 1 <= hour < 4:
            kind, v = 1.0, v + 25
        if day == 5 and 11 <= hour < 14:
            kind, v = 2.0, v - 30
        load.append(v)
        fault.append(kind)
    return table(["t", "load", "fault"], index(672), load, fault)


def skewed():
    """An AR(1) whose shocks are exponential, shifted to mean zero: large surprises upwards, small ones downwards."""
    rng, y, value = random.Random(91), [], 10.0
    for t in range(800):
        value = 4 + 0.6 * value + 1.5 * (rng.expovariate(1.0) - 1)
        y.append(value)
    return table(["t", "value"], index(600), y[200:])


def stamps():
    """Five days of an hourly meter: three hours lost, one message delivered twice."""
    e = gauss(92, 120, 1.0)
    rows = [[f"2026-10-{23 + h // 24:02d}T{h % 24:02d}:00:00Z", f"{50 + 10 * math.sin(2 * math.pi * (h - 8) / 24) + e[h]:.4f}"] for h in range(120)]
    del rows[71:73]
    del rows[30]
    rows.insert(50, list(rows[49]))
    return ["time", "kw"], rows


def waves():
    """Two waves hidden in noise: period 24 (amplitude 3) and period 6 (amplitude 1.5), noise sd 2."""
    e = gauss(101, 240, 2.0)
    return table(["t", "value"], index(240),
                 [10 + 3 * math.cos(2 * math.pi * t / 24 - 1.0) + 1.5 * math.cos(2 * math.pi * t / 6 + 0.5) + e[t] for t in range(240)])


def faint():
    """A wave of period 10 and amplitude 0.7 inside noise of sd 1.5: too weak to see by eye."""
    e = gauss(102, 300, 1.5)
    return table(["t", "value"], index(300), [0.7 * math.cos(2 * math.pi * t / 10) + e[t] for t in range(300)])


def cycle():
    """An AR(2) with a rough cycle and no exact period: phi 1.5, -0.75."""
    return table(["t", "value"], index(512), arma(103, 512, phi=(1.5, -0.75)))


def campaign():
    """Daily orders. From day 120 a new price raises the level by 12; on day 200 an advertisement adds 30, fading by 0.7 a day."""
    e = arma(104, 300, phi=(0.6,), sigma=3.0)
    out, extra = [], 0.0
    for t in range(300):
        extra = 30.0 if t == 200 else 0.7 * extra
        out.append(100 + (12 if t >= 120 else 0) + extra + e[t])
    return table(["day", "orders"], index(300), out)


def disturbed():
    """An AR(1), phi 0.7, with four disturbances: a wrong reading at 60, an abnormal shock at 140,
    a change of level at 220 and a jump at 310 that fades by 0.9 a sample. kind: 1 additive, 2 innovational, 3 level, 4 temporary."""
    rng, y, value, kind = random.Random(105), [], 0.0, [0.0] * 400
    for t in range(600):
        value = 0.7 * value + rng.gauss(0, 1) + (8.0 if t == 340 else 0.0)
        y.append(50 + value)
    y = y[200:]
    y[60] += 9.0
    for t in range(220, 400):
        y[t] += 7.0
    for t in range(310, 400):
        y[t] += 9.0 * 0.9 ** (t - 310)
    kind[60], kind[140], kind[220], kind[310] = 1.0, 2.0, 3.0, 4.0
    return table(["t", "value", "kind"], index(400), y, kind)


def heating():
    """Boiler power x (an AR(1)) and room temperature y: y reacts after 3 samples and keeps 0.7 of the previous effect,
    y_t = 5 + 2 x_{t-3} / (1 - 0.7 B) + noise."""
    x = arma(106, 500, phi=(0.6,))
    noise = arma(107, 500, phi=(0.5,), sigma=0.8)
    effect, y = 0.0, []
    for t in range(500):
        effect = 0.7 * effect + (2.0 * x[t - 3] if t >= 3 else 0.0)
        y.append(5 + effect + noise[t])
    return table(["t", "x", "y"], index(400), x[100:], y[100:])


def pair():
    """Two prices that share one random walk: y = 5 + 0.8 x + an AR(1) gap with phi 0.8. z is a walk of its own."""
    x = cumulate(gauss(108, 500), 100)
    gap = arma(109, 500, phi=(0.8,), sigma=1.0)
    z = cumulate(gauss(110, 500), 100)
    return table(["t", "x", "y", "z"], index(500), x, [5 + 0.8 * x[t] + gap[t] for t in range(500)], z)


def filling():
    """Weights of filled packs, target 500 g, sd 2 g. From pack 150 the machine drifts up by 1.2 g, less than one sd.
    shifted: 1 after the change."""
    e = gauss(111, 300, 2.0)
    return table(["pack", "grams", "shifted"], index(300),
                 [500 + (1.2 if t >= 150 else 0.0) + e[t] for t in range(300)], [1.0 if t >= 150 else 0.0 for t in range(300)])


if __name__ == "__main__":
    header, rows = globals()[sys.argv[1]]()
    with open(f"{sys.argv[2]}/{sys.argv[1]}.csv", "w", newline="\n") as out:
        out.write("\n".join(",".join(r) for r in [header, *rows]) + "\n")
