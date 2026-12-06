import json
import math
import os


def upper_median(values):
    ordered = sorted(values)
    return ordered[len(ordered) // 2]


def pick_count(games):
    # The week-over-week trend of the established games decides how many ids to output.
    ratios = []
    for game in games:
        if game['days_since_release'] > 30:
            daily = game['daily_visits']
            ratios.append((sum(daily[-7:]) + 1) / (sum(daily[:7]) + 1))
    w = upper_median(ratios)
    if w > 1.1:
        return 10
    if w > 1:
        return 5
    if w > 0.91:
        return 2
    return 0


def score(game):
    age = game['days_since_release']
    daily = game['daily_visits']
    visits = game['visits']
    n = min(age, len(daily))
    window = daily[-n:]
    logs = [math.log(x + 1) for x in window]

    # Straight-line fit of the log visits against the day index.
    slope = 0.0
    r2 = 0.0
    if n >= 3:
        mean_i = (n - 1) / 2
        mean_l = sum(logs) / n
        sxx = sum((i - mean_i) ** 2 for i in range(n))
        sxy = sum((i - mean_i) * (l - mean_l) for i, l in enumerate(logs))
        slope = sxy / sxx
        sst = sum((l - mean_l) ** 2 for l in logs)
        sse = sum((l - mean_l - slope * (i - mean_i)) ** 2 for i, l in enumerate(logs))
        if sst > 0:
            r2 = 1 - sse / sst
    growth = min(max(slope, 0), 0.4) * max(r2, 0) if n >= 4 else 0.0

    # Projected visits over the next 30 days when the growth lasts `days` more days.
    level = 1 + upper_median(daily[-min(age, 3):])
    needed = 100000 - visits

    def projected(days):
        return level * sum(math.exp(growth * min(t, days)) for t in range(1, 31))

    gap = math.log(projected(8) / needed)
    d_star = 40
    for half in range(61):
        if projected(half / 2) >= needed:
            d_star = half / 2
            break

    # How long ago the peak was, and how far above the typical day it stood.
    peak = max(window)
    last_peak = n - 1 - window[::-1].index(peak)
    pk = (n - 1 - last_peak) / 13 * math.log((peak + 1) / (1 + upper_median(window)))

    # Momentum of the last three days against the three before.
    s3 = 0.0
    if age >= 6:
        s3 = math.log((sum(daily[-3:]) / 3 + 1) / (sum(daily[-6:-3]) / 3 + 1))

    fav = game['favorites'] / (visits + 1)
    session = game['avg_session_min']
    return (gap + 44 * fav + 0.15 * session + 2.3 * (age <= 3) - 0.21 * d_star
            - 1.7 * (age <= 14) - 1.2 * fav * session - 6.5 * pk - 2.1 * s3
            - 21 * slope ** 2)


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name) as f:
        games = json.load(f)['games']
    k = pick_count(games)
    candidates = [g for g in games
                  if g['visits'] < 25000 and g['days_since_release'] <= 60]
    # sorted() is stable, so equal scores keep their input order.
    ranked = sorted(candidates, key=lambda g: -score(g))
    with open('/output/' + name[:-2] + 'out', 'w') as f:
        json.dump([g['id'] for g in ranked[:k]], f)


main()
