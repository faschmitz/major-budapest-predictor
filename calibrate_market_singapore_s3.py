#!/usr/bin/env python3
"""
Fits `market_strength` for PGL Major Singapore 2026 Stage 3.

Two market inputs:
- `r1_market`: Round 1 series price in cents (every Stage 3 match is a BO3).
  The margin is removed, the series probability is converted to a single-map
  probability (inverting p^2 * (3 - 2p)) and the strength gap inside each
  Round 1 pair is solved exactly (inverting the predictor's logistic + shrink).
- `adv_market`: bookmaker-implied chance of reaching the playoffs. It sets the
  LEVEL of each Round 1 pair: the pair's mean strength is moved until the
  simulated advance probabilities of its two teams match the targets as
  closely as possible (the gap inside the pair stays fixed).

Run again whenever the market fields change:  python3 calibrate_market_singapore_s3.py
"""

import math
import re

from prediction_algorithm_singapore_s3 import (
    SingaporeS3Predictor, LOGISTIC_SCALE, VOLATILITY_SHRINK,
)
from team_data_singapore_s3 import (
    TEAMS_DATA_SINGAPORE_S3, ALL_TEAMS_SINGAPORE_S3, ROUND_1_MATCHUPS_SINGAPORE_S3,
    POLYMARKET_ADVANCE_SINGAPORE_S3,
)

DATA_FILE = "team_data_singapore_s3.py"


def map_prob_from_series(p_series):
    """Single-map probability whose BO3 series probability is p_series."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if mid * mid * (3 - 2 * mid) < p_series:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def strength_gap(p_map, shrink):
    """Strength difference that yields single-map probability p_map."""
    raw = 0.5 + (p_map - 0.5) / (1 - shrink)
    raw = min(max(raw, 0.02), 0.98)
    return LOGISTIC_SCALE * math.log10(raw / (1 - raw))


def logit(p):
    p = min(max(p, 0.002), 0.998)
    return math.log(p / (1 - p))


def fit(iterations=40, simulations=20000):
    predictor = SingaporeS3Predictor(market_weight=0)
    model = predictor.model_strength
    T = TEAMS_DATA_SINGAPORE_S3
    total = sum(T[t]['adv_market'] for t in ALL_TEAMS_SINGAPORE_S3)
    adv_target = {t: min(0.97, T[t]['adv_market'] * 8 / total) for t in ALL_TEAMS_SINGAPORE_S3}
    gaps, targets, mids = {}, {}, {}
    for a, b in ROUND_1_MATCHUPS_SINGAPORE_S3:
        p = T[a]['r1_market'] / (T[a]['r1_market'] + T[b]['r1_market'])
        shrink = (VOLATILITY_SHRINK[T[a]['volatility']] + VOLATILITY_SHRINK[T[b]['volatility']]) / 2
        gaps[(a, b)] = strength_gap(map_prob_from_series(p), shrink)
        mids[(a, b)] = (model[a] + model[b]) / 2
        targets[a], targets[b] = p, 1 - p
    for _ in range(iterations):
        strengths = {}
        for (a, b), mid in mids.items():
            strengths[a], strengths[b] = mid + gaps[(a, b)] / 2, mid - gaps[(a, b)] / 2
        predictor.set_strengths(strengths)
        res = predictor.simulate_swiss_stage(simulations, ROUND_1_MATCHUPS_SINGAPORE_S3)
        adv = {t: (res[t]['3-0'] + res[t]['3-1'] + res[t]['3-2']) / 100 for t in ALL_TEAMS_SINGAPORE_S3}
        step = {k: (logit(adv_target[k[0]]) - logit(adv[k[0]]) + logit(adv_target[k[1]]) - logit(adv[k[1]])) / 2
                for k in mids}
        if max(abs(v) for v in step.values()) < 0.03:
            break
        for k in mids:
            mids[k] += 6 * step[k]
    # anchor: same average as the model strengths, so the blend is not shifted
    shift = (sum(model.values()) - sum(strengths.values())) / len(strengths)
    strengths = {t: round(v + shift, 2) for t, v in strengths.items()}
    return strengths, targets, model, adv_target, adv


def main():
    strengths, targets, model, adv_target, adv = fit()

    check = SingaporeS3Predictor(market_weight=0)
    check.set_strengths(strengths)
    print(f"{'Team':<20}{'R1 mkt':>8}{'target':>9}{'fitted':>9}{'market_str':>12}{'model_str':>11}")
    for a, b in ROUND_1_MATCHUPS_SINGAPORE_S3:
        for t, o in ((a, b), (b, a)):
            fitted = check.win_probability(t, o, 3)
            print(f"{t:<20}{TEAMS_DATA_SINGAPORE_S3[t]['r1_market']:>7}c{targets[t]*100:>8.1f}%"
                  f"{fitted*100:>8.1f}%{strengths[t]:>12.2f}{model[t]:>11.2f}"
                  f"   adv target {adv_target[t]*100:5.1f}%  fitted {adv[t]*100:5.1f}%")

    # Sanity check against the few "reach the playoffs" prices that exist
    res = check.simulate_swiss_stage(20000, ROUND_1_MATCHUPS_SINGAPORE_S3)
    print("\nMarket-only simulation vs Polymarket 'reach the playoffs':")
    for t, p in POLYMARKET_ADVANCE_SINGAPORE_S3.items():
        adv = res[t]['3-0'] + res[t]['3-1'] + res[t]['3-2']
        print(f"  {t:<18} sim {adv:5.1f}%   Polymarket {p*100:.0f}%")

    src = open(DATA_FILE, encoding="utf-8").read()
    for t, s in strengths.items():
        pat = re.compile(r'("%s": \{\n.*?"market_strength": )[^,\n]+' % re.escape(t), re.S)
        src, n = pat.subn(lambda m: m.group(1) + str(s), src, count=1)
        assert n == 1, t
    open(DATA_FILE, "w", encoding="utf-8").write(src)
    print(f"\nmarket_strength written to {DATA_FILE}")


if __name__ == "__main__":
    main()
