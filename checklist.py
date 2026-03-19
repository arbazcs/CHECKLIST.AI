#!/usr/bin/env python3
"""Generate a structured, actionable checklist from a goal."""

from __future__ import annotations

import argparse

def generate_checklist(goal: str) -> str:
    """Return a formatted checklist for the provided goal."""
    goal = goal.strip()
    if not goal:
        raise ValueError("Goal must not be empty.")

    steps = [
        ("Clarify the desired outcome and success criteria", "High", "10-15 min"),
        ("List constraints, dependencies, and resources needed", "High", "15-20 min"),
        ("Break the goal into milestones and sequence them", "High", "20-30 min"),
        ("Execute the highest-impact milestone first", "High", "30-90 min"),
        ("Complete supporting milestones in priority order", "Medium", "60-180 min"),
        ("Review results, adjust plan, and finalize deliverables", "Medium", "15-30 min"),
        ("Document lessons learned and next improvements", "Low", "10-15 min"),
    ]

    lines = [f"Goal: {goal}", "", "Checklist:"]
    for i, (step, priority, estimate) in enumerate(steps, start=1):
        lines.append(f"{i}. {step} (Priority: {priority}, Est: {estimate})")

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert a goal into a clear, structured checklist."
    )
    parser.add_argument("goal", nargs="+", help="Goal to convert into a checklist")
    args = parser.parse_args()

    goal = " ".join(args.goal)
    print(generate_checklist(goal))


if __name__ == "__main__":
    main()
