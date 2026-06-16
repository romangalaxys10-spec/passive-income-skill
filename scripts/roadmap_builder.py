#!/usr/bin/env python3
"""
Passive Income Skill — Roadmap Builder
=======================================

Builds a 90-day execution roadmap for a chosen idea.

Usage:
    python roadmap_builder.py --idea "Micro-SaaS"
    python roadmap_builder.py --idea-id 9 --output roadmap.md
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, Optional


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


# Phase templates per category
PHASE_TEMPLATES = {
    "digital": {
        "phase_1": {
            "title": "Validate & Research (Days 1-14)",
            "milestones": [
                "Identify target audience pain point",
                "Research 5 competing products and their pricing",
                "Survey 10 potential customers (DMs, Reddit, Twitter)",
                "Pre-sell to 3 buyers before building",
            ],
        },
        "phase_2": {
            "title": "Build MVP v1.0 (Days 15-45)",
            "milestones": [
                "Build the simplest version that solves the core pain",
                "Set up storefront on Gumroad/Lemonsqueezy",
                "Write sales page (focus on transformation, not features)",
                "Record demo video / write tutorial",
            ],
        },
        "phase_3": {
            "title": "Launch & Iterate (Days 46-90)",
            "milestones": [
                "Soft launch to waitlist / pre-sale buyers",
                "Gather feedback and ship 3 improvements",
                "Launch publicly on Product Hunt / Twitter / Reddit",
                "Set up email capture for follow-on products",
                "Reach out to 10 affiliates / partners",
            ],
        },
    },
    "content": {
        "phase_1": {
            "title": "Niche Selection & Setup (Days 1-14)",
            "milestones": [
                "Pick a narrow, monetizable niche",
                "Set up platform (blog / channel / podcast)",
                "Research 20 content ideas with demand",
                "Define monetization model (ads / affiliates / sponsorships)",
            ],
        },
        "phase_2": {
            "title": "Content Production Sprint (Days 15-45)",
            "milestones": [
                "Publish 10 pieces of pillar content",
                "Optimize for SEO / discoverability",
                "Set up analytics and conversion tracking",
                "Build an email list from day 1",
            ],
        },
        "phase_3": {
            "title": "Monetize & Scale (Days 46-90)",
            "milestones": [
                "Apply to ad network / affiliate programs",
                "Reach out to 5 potential sponsors",
                "Publish 10 more pieces based on what worked",
                "Hit first $100 in revenue",
                "Plan next 90 days based on data",
            ],
        },
    },
    "platform": {
        "phase_1": {
            "title": "User Research & Validation (Days 1-14)",
            "milestones": [
                "Interview 10 potential users about their workflow",
                "Identify the single most painful step",
                "Sketch the MVP in a wireframe",
                "Pre-sell lifetime or annual deals to 5 users",
            ],
        },
        "phase_2": {
            "title": "Build & Ship MVP (Days 15-45)",
            "milestones": [
                "Build the MVP in 2-3 weeks (no more)",
                "Set up Stripe / billing from day 1",
                "Onboard first 5 paying users manually",
                "Fix top 3 pain points they report",
            ],
        },
        "phase_3": {
            "title": "Grow to $1k MRR (Days 46-90)",
            "milestones": [
                "Ship weekly improvements based on user feedback",
                "Set up referral / affiliate program",
                "Launch on Product Hunt / Hacker News",
                "Reach $1k MRR (or 20 paying customers)",
                "Plan next 90 days for $5k MRR push",
            ],
        },
    },
    "investment": {
        "phase_1": {
            "title": "Education & Account Setup (Days 1-14)",
            "milestones": [
                "Open appropriate account (brokerage / crypto exchange / etc.)",
                "Read 3 books / resources on the asset class",
                "Define your allocation and rebalancing rules",
                "Set up automated deposits",
            ],
        },
        "phase_2": {
            "title": "First Deployment (Days 15-45)",
            "milestones": [
                "Deploy 30-50% of allocated capital",
                "Set up dividend / yield reinvestment",
                "Track basis and yield in a spreadsheet",
                "Resist the urge to tinker",
            ],
        },
        "phase_3": {
            "title": "Scale & Compound (Days 46-90)",
            "milestones": [
                "Deploy remaining capital per plan",
                "Add monthly contribution automation",
                "Reinvest all yields / dividends",
                "Review quarterly, not daily",
                "Plan to hold for 5+ years minimum",
            ],
        },
    },
    "ecommerce": {
        "phase_1": {
            "title": "Product & Market Research (Days 1-14)",
            "milestones": [
                "Identify 5 winning product candidates",
                "Validate demand on Etsy / Amazon / TikTok",
                "Check margins (sell price - COGS - shipping - platform fees)",
                "Pick the best 1-2 to start",
            ],
        },
        "phase_2": {
            "title": "Store Setup & First Listings (Days 15-45)",
            "milestones": [
                "Set up Shopify / Etsy storefront",
                "Create 20-50 product listings (with SEO)",
                "Source samples if physical product",
                "Set up shipping / fulfillment workflow",
            ],
        },
        "phase_3": {
            "title": "First Sales & Scale (Days 46-90)",
            "milestones": [
                "Run small ad tests ($5-10/day)",
                "Get first 10 sales via organic + paid",
                "Double down on winning products",
                "Build email/SMS list for repeat customers",
                "Reach $1k/month revenue",
            ],
        },
    },
    "real_estate": {
        "phase_1": {
            "title": "Market Research & Setup (Days 1-14)",
            "milestones": [
                "Identify target location / asset",
                "Research local regulations and permits",
                "Estimate all-in cost (acquisition + setup + working capital)",
                "Line up financing if needed",
            ],
        },
        "phase_2": {
            "title": "Acquire & Setup (Days 15-45)",
            "milestones": [
                "Acquire the asset (machine / property / vehicle)",
                "Set up listing on rental platform",
                "Take professional photos",
                "Define pricing and availability",
            ],
        },
        "phase_3": {
            "title": "Operations & First Revenue (Days 46-90)",
            "milestones": [
                "Get first customer / tenant",
                "Optimize pricing based on demand",
                "Set up maintenance / restocking schedule",
                "Evaluate scaling to second unit",
            ],
        },
    },
}


def build_roadmap(idea: Dict) -> str:
    """Build a markdown roadmap for the idea."""
    category = idea["category"]
    template = PHASE_TEMPLATES.get(category, PHASE_TEMPLATES["digital"])

    md = f"""# 90-Day Roadmap: {idea['emoji']} {idea['name']}

> **Realistic monthly revenue:** {idea['realistic_monthly_revenue']}
> **Capital required:** {idea['capital_required']}
> **Time to first dollar:** {idea['time_to_first_dollar']}
> **Passive score:** {idea['passive_score']}/10

## Core Playbook

{idea['playbook']}

## Recommended Tools

"""
    for tool in idea["tools"]:
        md += f"- {tool}\n"

    md += "\n## 90-Day Execution Plan\n\n"

    for phase_key in ["phase_1", "phase_2", "phase_3"]:
        phase = template[phase_key]
        md += f"### {phase['title']}\n\n"
        md += "**Milestones:**\n"
        for i, milestone in enumerate(phase["milestones"], 1):
            md += f"- [ ] {milestone}\n"
        md += "\n"

    md += """## Weekly Tracking

Track these metrics weekly to spot problems early:

| Metric                | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 |
|-----------------------|--------|--------|--------|--------|---------|
| Hours invested        |        |        |        |        |         |
| $ spent               |        |        |        |        |         |
| $ earned              |        |        |        |        |         |
| Key output (e.g. content, customers) |  |     |        |        |         |
| Lessons learned       |        |        |        |        |         |

## Common Mistakes to Avoid

"""
    for mistake in idea["common_mistakes"]:
        md += f"- ⚠️  {mistake}\n"

    md += f"""
## After Day 90

By the end of 90 days, you should have:
- First paying customers (or first revenue event)
- A clear sense of whether this idea has legs
- A list of the next 3 things to fix / scale

If revenue is below the low end of the realistic range, **do not give up immediately** — diagnose:
- Is the problem traffic (not enough eyeballs)?
- Is the problem conversion (eyeballs but no buyers)?
- Is the problem pricing?
- Is the problem product-market fit?

Fix the bottleneck, then give it another 90 days. Most passive income ideas take 6-12 months to truly compound.

## Resources

- Deep playbook: `docs/EXECUTION_PLAYBOOKS.md`
- Case studies: `docs/CASE_STUDIES.md`
- Templates: `templates/business_plan.md`, `templates/monthly_tracker.md`
- Use `scripts/revenue_calculator.py` to project 12-month revenue
- Use `scripts/progress_tracker.py` to track monthly metrics
"""
    return md


def main():
    parser = argparse.ArgumentParser(description="Build a 90-day roadmap for an idea.")
    parser.add_argument("--idea", type=str, help="Idea name (partial match)")
    parser.add_argument("--idea-id", type=int, help="Idea ID")
    parser.add_argument("--output", type=str, help="Output file path (default: stdout)")
    args = parser.parse_args()

    db = load_database()
    idea = find_idea(db, name=args.idea, idea_id=args.idea_id)
    if not idea:
        print(f"Idea not found: {args.idea or args.idea_id}")
        sys.exit(1)

    roadmap = build_roadmap(idea)

    if args.output:
        Path(args.output).write_text(roadmap)
        print(f"Roadmap written to {args.output}")
    else:
        print(roadmap)


if __name__ == "__main__":
    main()
