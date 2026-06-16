#!/usr/bin/env python3
"""
Passive Income Skill — Idea Generator
======================================

Generates a personalized shortlist of passive income ideas based on the user's profile.

Usage:
    python idea_generator.py --capital 500 --time 10 --skills "writing,seo" --audience 0
    python idea_generator.py --capital 5000 --time 20 --skills "developer" --audience 1000 --risk high
    python idea_generator.py --interactive

Reads the ideas database from ../references/ideas_database.json
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional


DATABASE_PATH = Path(__file__).parent.parent / "references" / "ideas_database.json"


# Buckets for normalization
CAPITAL_BUCKETS = {
    "$": 100,      # Under $100
    "$$": 1000,    # $100 - $1k
    "$$$": 10000,  # $1k - $10k
    "$$$$": 100000 # $10k+
}

TIME_BUCKETS = {
    "days": 7,
    "weeks": 30,
    "months": 180,
    "years": 365
}

RISK_LEVELS = {"very_low": 0, "low": 1, "medium": 2, "high": 3}
EFFORT_LEVELS = {"low": 1, "medium": 2, "high": 3}
SCALABILITY_LEVELS = {"low": 1, "medium": 2, "high": 3}


def load_database() -> Dict:
    """Load the ideas database."""
    if not DATABASE_PATH.exists():
        raise FileNotFoundError(f"Database not found at {DATABASE_PATH}")
    with open(DATABASE_PATH) as f:
        return json.load(f)


def capital_fits(idea_capital: str, user_capital: int) -> bool:
    """Check if idea's capital requirement fits user's budget."""
    idea_max = CAPITAL_BUCKETS.get(idea_capital, 0)
    return user_capital >= idea_max * 0.5  # Allow some flex — user can start smaller


def time_fits(idea_time: str, user_horizon_days: int) -> bool:
    """Check if idea's time-to-first-dollar fits user's horizon."""
    idea_max = TIME_BUCKETS.get(idea_time, 365)
    return user_horizon_days >= idea_max * 0.7  # Allow some flex


def risk_fits(idea_risk: str, user_risk: str) -> bool:
    """Check if idea's risk level fits user's tolerance."""
    idea_level = RISK_LEVELS.get(idea_risk, 1)
    user_level = RISK_LEVELS.get(user_risk, 1)
    return idea_level <= user_level


def skills_match(idea_best_for: List[str], user_skills: List[str]) -> int:
    """Return a score 0-10 for how well user skills match the idea's best_for."""
    if not user_skills:
        return 5  # Neutral if no skills specified

    user_skills_lower = [s.lower().strip() for s in user_skills]
    matches = 0
    for best_for in idea_best_for:
        best_for_lower = best_for.lower()
        for skill in user_skills_lower:
            if skill in best_for_lower or best_for_lower in skill:
                matches += 1
                break

    # Score: 10 if all best_for match, scaled down otherwise
    if not idea_best_for:
        return 5
    return min(10, int((matches / len(idea_best_for)) * 10) + (3 if matches > 0 else 0))


def audience_boost(idea_category: str, audience_size: int) -> int:
    """Boost ideas that benefit from an existing audience."""
    if audience_size == 0:
        return 0
    if idea_category in ("content", "platform"):
        return min(3, audience_size // 1000)
    if idea_category == "digital":
        return min(2, audience_size // 2000)
    return 0


def score_idea(idea: Dict, profile: Dict) -> Dict:
    """Score an idea against the user profile. Returns score and breakdown."""
    score = 0
    breakdown = {}

    # Passive score (the whole point of this skill)
    passive_bonus = idea.get("passive_score", 5) * 2  # 0-20 points
    score += passive_bonus
    breakdown["passive_bonus"] = passive_bonus

    # Skills match (0-13 points)
    skill_score = skills_match(idea.get("best_for", []), profile.get("skills", []))
    score += skill_score + 3  # Floor of 3
    breakdown["skill_match"] = skill_score + 3

    # Audience boost (0-3 points)
    audience = audience_boost(idea.get("category", ""), profile.get("audience", 0))
    score += audience
    breakdown["audience_boost"] = audience

    # Hard filters
    if not capital_fits(idea.get("capital_required", "$"), profile.get("capital", 100)):
        return {"score": -1, "breakdown": breakdown, "filtered": "capital"}

    if not time_fits(idea.get("time_to_first_dollar", "months"), profile.get("horizon_days", 180)):
        return {"score": -1, "breakdown": breakdown, "filtered": "time"}

    if not risk_fits(idea.get("risk_level", "low"), profile.get("risk", "medium")):
        return {"score": -1, "breakdown": breakdown, "filtered": "risk"}

    # Scalability bonus
    scalability = idea.get("scalability", "medium")
    score += SCALABILITY_LEVELS.get(scalability, 2) * 2  # 2-6 points
    breakdown["scalability"] = SCALABILITY_LEVELS.get(scalability, 2) * 2

    return {"score": score, "breakdown": breakdown, "filtered": None}


def generate_shortlist(profile: Dict, top_n: int = 5) -> List[Dict]:
    """Generate a ranked shortlist of ideas for the user."""
    db = load_database()
    scored = []

    for idea in db["ideas"]:
        result = score_idea(idea, profile)
        if result["filtered"]:
            continue
        scored.append({
            "id": idea["id"],
            "name": idea["name"],
            "emoji": idea["emoji"],
            "category": idea["category"],
            "score": result["score"],
            "breakdown": result["breakdown"],
            "passive_score": idea["passive_score"],
            "capital_required": idea["capital_required"],
            "time_to_first_dollar": idea["time_to_first_dollar"],
            "realistic_monthly_revenue": idea["realistic_monthly_revenue"],
            "summary": idea["summary"],
            "playbook": idea["playbook"],
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_n]


def interactive_prompt() -> Dict:
    """Interactive profile builder."""
    print("\n" + "=" * 60)
    print("  Passive Income Idea Generator — Interactive Profiler")
    print("=" * 60 + "\n")

    capital = int(input("1. How much capital can you deploy in 90 days? ($): ") or "500")
    time_str = input("2. How many hours per week can you commit? (e.g. 10): ")
    time_per_week = int(time_str or "10")
    skills_str = input("3. What are your skills? (comma-separated, e.g. writing,seo,design): ")
    skills = [s.strip() for s in skills_str.split(",") if s.strip()] if skills_str else []
    audience_str = input("4. Existing audience size (followers/subscribers, 0 if none): ")
    audience = int(audience_str or "0")
    risk = input("5. Risk tolerance (low/medium/high) [medium]: ").strip().lower() or "medium"
    horizon_str = input("6. When do you need first dollars? (days/weeks/months/years) [months]: ").strip().lower() or "months"
    horizon_days = TIME_BUCKETS.get(horizon_str, 180)

    return {
        "capital": capital,
        "time_per_week": time_per_week,
        "skills": skills,
        "audience": audience,
        "risk": risk,
        "horizon_days": horizon_days,
    }


def print_shortlist(shortlist: List[Dict]) -> None:
    """Pretty-print the shortlist."""
    print("\n" + "=" * 60)
    print(f"  Your Top {len(shortlist)} Passive Income Ideas")
    print("=" * 60 + "\n")

    for i, idea in enumerate(shortlist, 1):
        print(f"#{i}  {idea['emoji']}  {idea['name']}  (score: {idea['score']}/40)")
        print(f"    Category:           {idea['category']}")
        print(f"    Capital required:   {idea['capital_required']}")
        print(f"    Time to first $:    {idea['time_to_first_dollar']}")
        print(f"    Passive score:      {idea['passive_score']}/10")
        print(f"    Realistic monthly:  {idea['realistic_monthly_revenue']}")
        print(f"    Summary:            {idea['summary']}")
        print(f"    Playbook:           {idea['playbook']}")
        print()

    print("=" * 60)
    print("Next step: run idea_evaluator.py on your top pick for a deeper analysis.")
    print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Generate personalized passive income ideas.")
    parser.add_argument("--capital", type=int, default=500, help="Capital available in dollars")
    parser.add_argument("--time", type=int, default=10, help="Hours per week available")
    parser.add_argument("--skills", type=str, default="", help="Comma-separated skills")
    parser.add_argument("--audience", type=int, default=0, help="Existing audience size")
    parser.add_argument("--risk", choices=["low", "medium", "high"], default="medium", help="Risk tolerance")
    parser.add_argument("--horizon", choices=["days", "weeks", "months", "years"], default="months",
                        help="Time to first dollar")
    parser.add_argument("--top", type=int, default=5, help="Number of ideas to return")
    parser.add_argument("--interactive", action="store_true", help="Run interactive profiler")
    parser.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    if args.interactive:
        profile = interactive_prompt()
    else:
        skills = [s.strip() for s in args.skills.split(",") if s.strip()]
        profile = {
            "capital": args.capital,
            "time_per_week": args.time,
            "skills": skills,
            "audience": args.audience,
            "risk": args.risk,
            "horizon_days": TIME_BUCKETS[args.horizon],
        }

    shortlist = generate_shortlist(profile, top_n=args.top)

    if not shortlist:
        print("No ideas matched your profile. Try relaxing your constraints.")
        sys.exit(1)

    if args.json:
        print(json.dumps(shortlist, indent=2))
    else:
        print_shortlist(shortlist)


if __name__ == "__main__":
    main()
