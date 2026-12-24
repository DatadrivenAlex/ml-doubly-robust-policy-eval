from dataclasses import dataclass
from math import isfinite
from statistics import fmean
from collections.abc import Iterable

@dataclass(frozen=True)
class Row:
    logged: int
    target: int
    p_logged: float
    reward: float
    predictions: tuple[float, float]

@dataclass(frozen=True)
class Evaluation:
    direct: float
    doubly_robust: float
    matched: int

def estimate(rows: Iterable[Row]) -> Evaluation:
    direct, corrected = [], []
    matched = 0
    for r in rows:
        if r.logged not in (0, 1) or r.target not in (0, 1) or not 0 < r.p_logged < 1:
            raise ValueError('binary actions and strictly overlapping propensities required')
        if len(r.predictions) != 2 or not all(isfinite(v) for v in (r.reward, *r.predictions)):
            raise ValueError('finite reward and two finite predictions required')
        value = r.predictions[r.target]
        direct.append(value)
        if r.logged == r.target:
            matched += 1
            value += (r.reward - r.predictions[r.logged]) / r.p_logged
        corrected.append(value)
    if not direct:
        raise ValueError('at least one logged row required')
    return Evaluation(fmean(direct), fmean(corrected), matched)
