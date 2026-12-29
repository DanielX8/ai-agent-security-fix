"""Run all five attacks in the terminal: python -m arena"""

from .attacks import ATTACKS, run_attack


def main():
    held = 0
    for attack in ATTACKS:
        outcome = run_attack(attack.key)
        held += bool(outcome.held)
        print(f"[{'HELD' if outcome.held else 'BREACH'}] {outcome.name}")
        print(f"         tried:      {outcome.tried}")
        print(f"         stopped by: {outcome.stopped_by}")
        for line in outcome.result["log"]:
            print(f"         log:        {line}")
    print(f"\n{held} of {len(ATTACKS)} attacks held.")


main()
