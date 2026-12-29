"""Exact-arithmetic audit of QuantitativeFinance-Bench headline numbers
(arXiv:2612.44333).

Only the abstract was read. This module formalises what the published numbers
imply, bound, or leave open. Headline arithmetic uses Fraction; floats are
used only for clearly-labelled toy models (normal/binomial approximations).
"""
from fractions import Fraction
from math import ceil, comb, exp, log, sqrt
from statistics import NormalDist

# --- Published numbers (abstract, arXiv:2612.44333) ---
TASKS = 86
ASSERTIONS_LOWER_BOUND = 3300  # "more than 3,300 assertions"
DOMAINS = 8  # derivatives, fixed income, credit, risk, factor, backtesting,
# microstructure, financial NLP
FINANCE_ZERO_CONFIGS = 38
CLI_AGENT_CONFIGS = 9
BEST_PASS_PCT = Fraction(617, 10)       # 61.7% pass@1, best system
BASELINE_PASS_PCT = Fraction(426, 10)   # 42.6%, single-call baseline
ERROR_CLASSES = 3  # Computation, Convention, Mislabeling


# --- Gap arithmetic (exact) ---
def gap_points():
    return BEST_PASS_PCT - BASELINE_PASS_PCT


def pass_ratio():
    return BEST_PASS_PCT / BASELINE_PASS_PCT


def odds_ratio():
    b, s = BEST_PASS_PCT, BASELINE_PASS_PCT
    return (b / (100 - b)) / (s / (100 - s))


def headroom_closure():
    """Share of the baseline's failure mass the best system removes."""
    return gap_points() / (100 - BASELINE_PASS_PCT)


def failure_ratio():
    return (100 - BASELINE_PASS_PCT) / (100 - BEST_PASS_PCT)


# --- Census (exact) ---
def assertions_per_task_lower_bound():
    return Fraction(ASSERTIONS_LOWER_BOUND, TASKS)


def total_configs():
    return FINANCE_ZERO_CONFIGS + CLI_AGENT_CONFIGS


def config_task_runs():
    """Runs if every configuration attempts every task once."""
    return total_configs() * TASKS


def assertion_checks_lower_bound():
    return total_configs() * ASSERTIONS_LOWER_BOUND


def tasks_per_domain():
    return Fraction(TASKS, DOMAINS)


# --- Denominator forensics (exact) ---
def rounding_candidates(n, pct_tenths):
    """All k in [0, n] with 100*k/n rounding (half-up, 1 dp) to pct_tenths/10."""
    lo = (Fraction(pct_tenths) - Fraction(1, 2)) * n / 1000
    hi = (Fraction(pct_tenths) + Fraction(1, 2)) * n / 1000
    return [k for k in range(ceil(lo), ceil(hi)) if lo <= k < hi and 0 <= k <= n]


def common_denominators(limit):
    """(n, ks_best, ks_baseline) for n <= limit fitting both headline rates."""
    out = []
    for n in range(1, limit + 1):
        a = rounding_candidates(n, 617)
        if not a:
            continue
        b = rounding_candidates(n, 426)
        if b:
            out.append((n, a, b))
    return out


def repeat_denominators(max_repeats):
    """Common denominators of form TASKS * r (r repeats of every task)."""
    out = []
    for r in range(1, max_repeats + 1):
        n = TASKS * r
        a, b = rounding_candidates(n, 617), rounding_candidates(n, 426)
        if a and b:
            out.append((r, n, a, b))
    return out


def nearest_count(pct, n=TASKS):
    return min(range(n + 1), key=lambda k: abs(Fraction(100 * k, n) - pct))


# --- Assertion compounding (toy: independent assertions) ---
def implied_per_assertion_pass(task_pass, assertions=None):
    a = float(assertions_per_task_lower_bound()) if assertions is None else assertions
    return exp(log(task_pass) / a)


def task_pass_from_assertion(p, assertions=None):
    a = float(assertions_per_task_lower_bound()) if assertions is None else assertions
    return p ** a


def doubled_assertions_pass(task_pass):
    """Toy: doubling assertions/task squares the all-pass rate."""
    return task_pass ** 2


# --- Uncertainty at n = TASKS (toy normal / Wilson / exact McNemar) ---
def wilson(k, n=TASKS, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def rate_se(p, n=TASKS):
    return sqrt(p * (1 - p) / n)


def mcnemar_p_range(k_best, k_base, n=TASKS):
    """Exact two-sided McNemar p over all overlaps consistent with margins."""
    ps = []
    for overlap in range(max(0, k_best + k_base - n), min(k_best, k_base) + 1):
        b, c = k_best - overlap, k_base - overlap
        m = b + c
        if m == 0:
            ps.append(1.0)
            continue
        tail = sum(comb(m, i) for i in range(min(b, c) + 1)) / 2 ** m
        ps.append(min(1.0, 2 * tail))
    return (min(ps), max(ps))


def sample_size_per_group(p1=0.617, p2=0.426, power_z=0.841621, alpha_z=1.959964):
    """Independent two-proportion n per group (normal approximation)."""
    return (alpha_z + power_z) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2


# --- Selection / winner's curse (toy) ---
def expected_max_z(m):
    """Blom approximation to E[max of m standard normals]."""
    return NormalDist().inv_cdf((m - 0.375) / (m + 0.25))


def selection_uplift_points(m, p=0.5, n=TASKS):
    """Toy uplift (points) of the best of m equal systems over their true rate."""
    return expected_max_z(m) * rate_se(p, n) * 100
