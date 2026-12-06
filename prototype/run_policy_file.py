"""Load a policy text file and run its flow rules against readings."""
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Make the grammar folder importable (it holds policy.py and the generated parser).
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src" / "agent" / "grammar"))

from policy import load_policy
from evaluator import build_asset_registry, run_flow_rule


def demo_rows(value, n=8, step=900):
    start = datetime(2020, 6, 30, 0, 0)
    return [((start + timedelta(seconds=i * step)).isoformat(), value) for i in range(n)]


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else ROOT / "rules" / "flow_policy.txt"
    program = load_policy(path)
    registry = build_asset_registry(program.assets)

    flow, power = demo_rows(1000.0), demo_rows(100.0)
    reference = flow[-1][0]

    for rule in program.rules:
        print(f"{rule.name}: below={rule.below}, consecutive={rule.consecutive}")
        print(run_flow_rule(rule, flow, power, reference, registry))