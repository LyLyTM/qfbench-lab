"""Print the seven audit tables for qfbench-lab (stdlib only)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from qfbench_lab import core as c  # noqa: E402


def main():
    print("== 1. Gap arithmetic (exact) ==")
    print(f"gap {float(c.gap_points()):.1f} pts, ratio {c.pass_ratio()} "
          f"= {float(c.pass_ratio()):.3f}, OR {float(c.odds_ratio()):.3f}, "
          f"headroom closure {float(c.headroom_closure()) * 100:.1f}%, "
          f"failure ratio {float(c.failure_ratio()):.3f}")

    print("\n== 2. Census ==")
    print(f"tasks {c.TASKS}, assertions/task > {float(c.assertions_per_task_lower_bound()):.2f}, "
          f"configs {c.FINANCE_ZERO_CONFIGS}+{c.CLI_AGENT_CONFIGS}={c.total_configs()}, "
          f"config-task runs {c.config_task_runs()}, "
          f"assertion checks > {c.assertion_checks_lower_bound()}, "
          f"tasks/domain {float(c.tasks_per_domain()):.2f}")

    print("\n== 3. Denominator forensics ==")
    print(f"k/86 candidates: best {c.rounding_candidates(86, 617)}, "
          f"baseline {c.rounding_candidates(86, 426)}")
    print(f"smallest common denominators: {c.common_denominators(200)[:5]}")
    print(f"repeat denominators 86*r (r<=12): {c.repeat_denominators(12)}")
    print(f"nearest counts at n=86: {c.nearest_count(c.BEST_PASS_PCT)} "
          f"({100 * 53 / 86:.2f}%), {c.nearest_count(c.BASELINE_PASS_PCT)} "
          f"({100 * 37 / 86:.2f}%)")

    print("\n== 4. Assertion compounding (toy, independent) ==")
    for p in (0.995, 0.99, 0.98, 0.97, 0.95):
        print(f"per-assertion {p:.3f} -> task pass {c.task_pass_from_assertion(p) * 100:.1f}%")
    print(f"implied per-assertion: best {c.implied_per_assertion_pass(0.617):.4f}, "
          f"baseline {c.implied_per_assertion_pass(0.426):.4f}")
    print(f"doubling assertions: 61.7% -> {c.doubled_assertions_pass(0.617) * 100:.1f}%, "
          f"42.6% -> {c.doubled_assertions_pass(0.426) * 100:.1f}%")

    print("\n== 5. Uncertainty at n=86 (toy) ==")
    for k in (53, 37):
        lo, hi = c.wilson(k)
        print(f"{k}/86 Wilson 95% [{lo * 100:.1f}, {hi * 100:.1f}]%")
    print(f"SE best {c.rate_se(0.617) * 100:.2f} pts, baseline {c.rate_se(0.426) * 100:.2f} pts")
    lo, hi = c.mcnemar_p_range(53, 37)
    print(f"McNemar p over all overlaps (53 vs 37): [{lo:.2e}, {hi:.4f}]")
    print(f"independent n/group for 80% power: {c.sample_size_per_group():.1f}")

    print("\n== 6. Selection / winner's curse (toy) ==")
    for m in (9, 38, 47):
        print(f"best of {m}: E[max z] {c.expected_max_z(m):.2f}, "
              f"uplift at p=0.5 {c.selection_uplift_points(m):.1f} pts")

    print("\n== 7. Per-domain resolution ==")
    print(f"one task in an average domain = {100 / float(c.tasks_per_domain()):.1f} pts; "
          f"one task overall = {100 / c.TASKS:.2f} pts")


if __name__ == "__main__":
    main()
