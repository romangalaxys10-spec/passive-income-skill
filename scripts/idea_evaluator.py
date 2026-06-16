#!/usr/bin/env python3
"""
Passive Income Skill — Idea Evaluator
======================================

Scores a specific idea on multiple dimensions and produces a detailed evaluation report.

Usage:
    python idea_evaluator.py --idea "Affiliate Marketing"
    python idea_evaluator.py --idea-id 9
    python idea_evaluator.py --idea "Paid Newsletters" --compare "Micro-SaaS"
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional


DATABASE_PATH = Path(__file__).parent.parent / "references" / "ideas_database.json"


def load_database() -> Dict:
    with open(DATABASE_PATH) as f:
        return json.load(f)


def find_idea(db: Dict, name: Optional[str] = None, idea_id: Optional[int] = None) -> Optional[Dict]:
    for idea in db["ideas"]:
        if idea_id is not None and idea["id"] == idea_id:
            return idea
        if name is not None and name.lower() in idea["name"].lower():
            return idea
    return None


def evaluate_idea(idea: Dict) -> Dict:
    """Produce a detailed evaluation of a single idea."""
    evaluation = {
        "name": idea["name"],
        "emoji": idea["emoji"],
        "category": idea["category"],
        "summary": idea["summary"],
        "scores": {
            "passive_score": idea["passive_score"],          # /10
            "capital_efficiency": _capital_efficiency(idea),  # /10
            "speed_to_revenue": _speed_to_revenue(idea),      # /10
            "scalability": _scalability(idea),                # /10
            "risk_adjusted": _risk_adjusted(idea),             # /10
            "low_maintenance": _low_maintenance(idea),         # /10
            "skill_leverage": _skill_leverage(idea),           # /10
        },
        "details": {
            "capital_required": idea["capital_required"],
            "time_to_first_dollar": idea["time_to_first_dollar"],
            "effort_to_maintain": idea["effort_to_maintain"],
            "risk_level": idea["risk_level"],
            "scalability": idea["scalability"],
            "realistic_monthly_revenue": idea["realistic_monthly_revenue"],
            "best_for": idea["best_for"],
            "tools": idea["tools"],
            "playbook": idea["playbook"],
            "common_mistakes": idea["common_mistakes"],
        },
    }
    # Overall score = weighted average
    weights = {
        "passive_score": 0.25,
        "capital_efficiency": 0.10,
        "speed_to_revenue": 0.15,
        "scalability": 0.15,
        "risk_adjusted": 0.10,
        "low_maintenance": 0.15,
        "skill_leverage": 0.10,
    }
    overall = sum(evaluation["scores"][k] * weights[k] for k in weights)
    evaluation["overall_score"] = round(overall, 2)
    evaluation["grade"] = _grade(overall)
    return evaluation


def _capital_efficiency(idea: Dict) -> int:
    """Higher score = lower capital required."""
    return {"$": 10, "$$": 7, "$$$": 4, "$$$$": 1}.get(idea["capital_required"], 5)


def _speed_to_revenue(idea: Dict) -> int:
    """Higher score = faster to first dollar."""
    return {"days": 10, "weeks": 8, "months": 5, "years": 2}.get(idea["time_to_first_dollar"], 5)


def _scalability(idea: Dict) -> int:
    return {"low": 3, "medium": 6, "high": 10}.get(idea["scalability"], 5)


def _risk_adjusted(idea: Dict) -> int:
    """Higher score = lower risk."""
    return {"very_low": 10, "low": 8, "medium": 5, "high": 2}.get(idea["risk_level"], 5)


def _low_maintenance(idea: Dict) -> int:
    """Higher score = less ongoing effort."""
    return {"low": 10, "medium": 6, "high": 2}.get(idea["effort_to_maintain"], 5)


def _skill_leverage(idea: Dict) -> int:
    """Higher score = leverages specific skills (which is good if you have them)."""
    # Ideas with specific best_for benefit more from skill leverage
    return min(10, len(idea.get("best_for", [])) * 2 + 4)


def _grade(score: float) -> str:
    if score >= 8.5:
        return "A+"
    if score >= 7.5:
        return "A"
    if score >= 6.5:
        return "B+"
    if score >= 5.5:
        return "B"
    if score >= 4.5:
        return "C+"
    if score >= 3.5:
        return "C"
    return "D"


def print_evaluation(eval_result: Dict) -> None:
    """Pretty-print the evaluation."""
    print("\n" + "=" * 60)
    print(f"  {eval_result['emoji']}  {eval_result['name']}")
    print(f"  Overall Score: {eval_result['overall_score']}/10  (Grade: {eval_result['grade']})")
    print("=" * 60 + "\n")

    print(f"Summary: {eval_result['summary']}\n")

    print("SCORES:")
    for k, v in eval_result["scores"].items():
        bar = "█" * v + "░" * (10 - v)
        label = k.replace("_", " ").title()
        print(f"  {label:<20} {bar} {v}/10")
    print()

    print("DETAILS:")
    d = eval_result["details"]
    print(f"  Capital required:    {d['capital_required']}")
    print(f"  Time to first $:     {d['time_to_first_dollar']}")
    print(f"  Effort to maintain:  {d['effort_to_maintain']}")
    print(f"  Risk level:          {d['risk_level']}")
    print(f"  Scalability:         {d['scalability']}")
    print(f"  Realistic monthly:   {d['realistic_monthly_revenue']}")
    print()

    print("BEST FOR:")
    for bf in d["best_for"]:
        print(f"  - {bf}")
    print()

    print("RECOMMENDED TOOLS:")
    for tool in d["tools"]:
        print(f"  - {tool}")
    print()

    print("PLAYBOOK:")
    print(f"  {d['playbook']}")
    print()

    print("COMMON MISTAKES TO AVOID:")
    for m in d["common_mistakes"]:
        print(f"  ⚠️  {m}")
    print()


def compare_ideas(idea1: Dict, idea2: Dict) -> None:
    """Print a side-by-side comparison."""
    e1 = evaluate_idea(idea1)
    e2 = evaluate_idea(idea2)

    print("\n" + "=" * 70)
    print(f"  COMPARISON: {e1['name']}  vs  {e2['name']}")
    print("=" * 70 + "\n")

    headers = ["Dimension", e1["name"], e2["name"]]
    rows = [
        ("Overall score", f"{e1['overall_score']}/10 ({e1['grade']})", f"{e2['overall_score']}/10 ({e2['grade']})"),
        ("Passive score", f"{e1['scores']['passive_score']}/10", f"{e2['scores']['passive_score']}/10"),
        ("Capital efficiency", f"{e1['scores']['capital_efficiency']}/10", f"{e2['scores']['capital_efficiency']}/10"),
        ("Speed to revenue", f"{e1['scores']['speed_to_revenue']}/10", f"{e2['scores']['speed_to_revenue']}/10"),
        ("Scalability", f"{e1['scores']['scalability']}/10", f"{e2['scores']['scalability']}/10"),
        ("Risk-adjusted", f"{e1['scores']['risk_adjusted']}/10", f"{e2['scores']['risk_adjusted']}/10"),
        ("Low maintenance", f"{e1['scores']['low_maintenance']}/10", f"{e2['scores']['low_maintenance']}/10"),
        ("Capital required", e1["details"]["capital_required"], e2["details"]["capital_required"]),
        ("Time to first $", e1["details"]["time_to_first_dollar"], e2["details"]["time_to_first_dollar"]),
        ("Risk level", e1["details"]["risk_level"], e2["details"]["risk_level"]),
        ("Realistic monthly $", e1["details"]["realistic_monthly_revenue"], e2["details"]["realistic_monthly_revenue"]),
    ]

    # Calculate column widths
    w1 = max(len(headers[0]), max(len(r[0]) for r in rows))
    w2 = max(len(headers[1]), max(len(r[1]) for r in rows))
    w3 = max(len(headers[2]), max(len(r[2]) for r in rows))

    print(f"  {headers[0]:<{w1}}  {headers[1]:<{w2}}  {headers[2]:<{w3}}")
    print(f"  {'-' * w1}  {'-' * w2}  {'-' * w3}")
    for row in rows:
        print(f"  {row[0]:<{w1}}  {row[1]:<{w2}}  {row[2]:<{w3}}")
    print()

    winner = e1 if e1["overall_score"] > e2["overall_score"] else e2
    loser = e2 if winner is e1 else e1
    delta = abs(e1["overall_score"] - e2["overall_score"])
    print(f"  → {winner['name']} wins by {delta:.2f} points")
    print(f"  → Pick {winner['name']} if your priority matches its strengths.")
    print(f"  → Pick {loser['name']} if you value what it does better (see scores above).")
    print()


def main():
    parser = argparse.ArgumentParser(description="Evaluate a specific passive income idea.")
    parser.add_argument("--idea", type=str, help="Idea name (partial match)")
    parser.add_argument("--idea-id", type=int, help="Idea ID from database")
    parser.add_argument("--compare", type=str, help="Compare with another idea (partial match)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--list", action="store_true", help="List all ideas")

    args = parser.parse_args()

    db = load_database()

    if args.list:
        print("\nAll 50 ideas:\n")
        for idea in db["ideas"]:
            print(f"  {idea['id']:2d}. {idea['emoji']}  {idea['name']}")
        return

    if not args.idea and args.idea_id is None:
        parser.error("Either --idea or --idea-id is required (or use --list)")

    idea1 = find_idea(db, name=args.idea, idea_id=args.idea_id)
    if not idea1:
        print(f"Idea not found: {args.idea or args.idea_id}")
        sys.exit(1)

    if args.compare:
        idea2 = find_idea(db, name=args.compare)
        if not idea2:
            print(f"Comparison idea not found: {args.compare}")
            sys.exit(1)
        if args.json:
            print(json.dumps({
                "idea1": evaluate_idea(idea1),
                "idea2": evaluate_idea(idea2),
            }, indent=2))
        else:
            compare_ideas(idea1, idea2)
    else:
        result = evaluate_idea(idea1)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print_evaluation(result)


if __name__ == "__main__":
    main()
