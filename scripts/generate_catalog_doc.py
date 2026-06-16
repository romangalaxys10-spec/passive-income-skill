#!/usr/bin/env python3
"""Generate docs/IDEAS_CATALOG.md from references/ideas_database.json."""
import json
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "references" / "ideas_database.json"
OUT_PATH = Path(__file__).parent.parent / "docs" / "IDEAS_CATALOG.md"

with open(DB_PATH) as f:
    db = json.load(f)

md = f"""# 50 Passive Income Ideas — Complete Catalog

> Last updated: {db['last_updated']}
> Source: Inspired by [@ai_logician's thread](https://x.com/ai_logician/status/2066738679247454532), expanded with deep research.

This is the complete catalog of 50 passive income ideas, organized by category. Each idea includes:
- **Capital required** — How much money you need to start ($ = under $100, $$ = $100–$1k, $$$ = $1k–$10k, $$$$ = $10k+)
- **Time to first dollar** — When you can realistically expect first revenue (days, weeks, months, years)
- **Effort to maintain** — How much ongoing work it takes once built (low, medium, high)
- **Risk level** — How likely you are to lose money (very_low, low, medium, high)
- **Scalability** — How big it can grow (low, medium, high)
- **Passive score** — How passive it really is once established (1–10, 10 = truly passive)
- **Realistic monthly revenue** — Grounded range based on 2026 market data
- **Best for** — Who this idea fits
- **Tools** — Recommended platforms and software
- **Playbook** — Step-by-step execution plan
- **Common mistakes** — What to avoid

## Categories

"""
for key, desc in db["categories"].items():
    md += f"- **{key}** — {desc}\n"

md += "\n---\n\n"

# Group ideas by category
by_category = {}
for idea in db["ideas"]:
    cat = idea["category"]
    if cat not in by_category:
        by_category[cat] = []
    by_category[cat].append(idea)

category_descriptions = db["categories"]

for cat_key in ["digital", "content", "platform", "ecommerce", "investment", "real_estate"]:
    if cat_key not in by_category:
        continue
    ideas = by_category[cat_key]
    md += f"\n## {cat_key.title()} Category\n\n"
    md += f"> {category_descriptions.get(cat_key, '')}\n\n"
    md += f"_{len(ideas)} ideas in this category._\n\n"

    for idea in ideas:
        md += f"### {idea['emoji']} {idea['id']}. {idea['name']}\n\n"
        md += f"**{idea['summary']}**\n\n"
        md += f"| Dimension | Value |\n|---|---|\n"
        md += f"| Capital required | `{idea['capital_required']}` |\n"
        md += f"| Time to first $ | `{idea['time_to_first_dollar']}` |\n"
        md += f"| Effort to maintain | `{idea['effort_to_maintain']}` |\n"
        md += f"| Risk level | `{idea['risk_level']}` |\n"
        md += f"| Scalability | `{idea['scalability']}` |\n"
        md += f"| Passive score | `{idea['passive_score']}/10` |\n"
        md += f"| Realistic monthly revenue | `{idea['realistic_monthly_revenue']}` |\n\n"
        md += f"**Best for:** {', '.join(idea['best_for'])}\n\n"
        md += f"**Recommended tools:** {', '.join(idea['tools'])}\n\n"
        md += f"**Playbook:**\n\n"
        md += f"> {idea['playbook']}\n\n"
        md += f"**Common mistakes to avoid:**\n\n"
        for mistake in idea['common_mistakes']:
            md += f"- ⚠️  {mistake}\n"
        md += "\n---\n\n"

    md += "\n"

OUT_PATH.write_text(md)
print(f"Generated {OUT_PATH} ({len(db['ideas'])} ideas)")
