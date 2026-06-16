# Usage Guide

This guide walks through the typical workflows for using the Passive Income Skill.

## Workflow 1: "I have no idea where to start"

You're new to passive income and want a personalized recommendation.

### Step 1: Run the interactive profiler

```bash
python3 scripts/idea_generator.py --interactive
```

Answer the 6 questions about your capital, time, skills, audience, risk tolerance, and time horizon. The script outputs a ranked shortlist of 5 ideas that fit your profile.

### Step 2: Evaluate the top pick

```bash
python3 scripts/idea_evaluator.py --idea "Digital Products"
```

(Replace `"Digital Products"` with the actual top pick from step 1.)

This shows the 7-dimension score, recommended tools, playbook, and common mistakes.

### Step 3: Build a 90-day roadmap

```bash
python3 scripts/roadmap_builder.py --idea "Digital Products" --output my_roadmap.md
```

This generates a markdown file with week-by-week milestones tailored to the idea.

### Step 4: Project revenue

```bash
# For subscription models (newsletters, SaaS, memberships):
python3 scripts/revenue_calculator.py subscription \
    --subscribers 500 --conversion 5 --price 20 --churn 5 --growth 15

# For content/traffic models (blogs, YouTube):
python3 scripts/revenue_calculator.py traffic \
    --traffic 5000 --rpm 15 --growth 20

# For investment income:
python3 scripts/revenue_calculator.py investment \
    --capital 10000 --yield-rate 4 --contribution 500

# For digital product sales:
python3 scripts/revenue_calculator.py sales \
    --sales 20 --price 30 --growth 10
```

### Step 5: Set up tracking

```bash
python3 scripts/progress_tracker.py --init
python3 scripts/progress_tracker.py --add-stream --name "Digital Products" --category digital --target 1000
```

Each month, log your progress:

```bash
python3 scripts/progress_tracker.py --log \
    --stream "Digital Products" \
    --month 2026-06 \
    --revenue 250 \
    --hours 20 \
    --notes "Launched first template, 8 sales"
```

Review progress anytime:

```bash
python3 scripts/progress_tracker.py --report
```

## Workflow 2: "I already have an idea — is it the right one?"

You've been thinking about starting a paid newsletter, but want to validate it's the best fit.

### Step 1: Evaluate the idea

```bash
python3 scripts/idea_evaluator.py --idea "Paid Newsletters"
```

### Step 2: Compare with 2 alternatives

```bash
python3 scripts/idea_evaluator.py --idea "Paid Newsletters" --compare "Membership Sites"
python3 scripts/idea_evaluator.py --idea "Paid Newsletters" --compare "Micro-SaaS"
```

### Step 3: Read the deep playbook

Open `docs/EXECUTION_PLAYBOOKS.md` and read the "Content Assets" section. Also check `docs/CASE_STUDIES.md` for real revenue data.

### Step 4: Generate the shortlist under your constraints

```bash
python3 scripts/idea_generator.py \
    --capital 200 --time 8 --skills "writing" --audience 200 --risk low --horizon months --top 5
```

If your idea isn't in the top 5, ask yourself why. Maybe it's actually not the best fit for your situation.

## Workflow 3: Using the skill with an AI agent

If you've installed the skill in Claude Code, GLM Code, or another agent, just ask naturally:

> "I have $500, 10 hours a week, and writing skills. What passive income ideas fit me?"

The agent will:
1. Invoke the skill
2. Run `idea_generator.py` with your parameters
3. Present the top ideas with explanations
4. Offer to build a roadmap for the top pick

You can also ask follow-ups:

> "Tell me more about the Micro-SaaS option. What's the 90-day plan?"

> "Compare newsletters vs. membership sites for me."

> "Project what a paid newsletter could earn over 12 months if I have 500 free subscribers and convert 5% at $10/month."

The agent handles the tool calls automatically.

## Workflow 4: Using the catalog directly

Prefer to read rather than run scripts? The catalog is in `docs/IDEAS_CATALOG.md` — a 7,000+ word markdown doc covering all 50 ideas with dimensions, tools, playbooks, and common mistakes.

The machine-readable database is at `references/ideas_database.json` — useful if you want to build your own tools on top of it.

## Workflow 5: Customizing the skill

Want to add your own ideas or modify existing ones?

1. Edit `references/ideas_database.json` — add or modify entries in the `ideas` array.
2. Re-run the catalog generator:

   ```bash
   python3 scripts/generate_catalog_doc.py
   ```

3. The `docs/IDEAS_CATALOG.md` will be regenerated with your changes.

Each idea object has this schema:

```json
{
  "id": 51,
  "name": "Your New Idea",
  "category": "digital",        // digital, content, platform, ecommerce, investment, real_estate
  "emoji": "🚀",
  "summary": "Short one-line description.",
  "capital_required": "$",       // $, $$, $$$, $$$$
  "time_to_first_dollar": "weeks", // days, weeks, months, years
  "effort_to_maintain": "low",   // low, medium, high
  "risk_level": "low",           // very_low, low, medium, high
  "scalability": "high",         // low, medium, high
  "passive_score": 8,            // 1-10
  "realistic_monthly_revenue": "$100 - $5,000+",
  "best_for": ["creators", "experts"],
  "tools": ["Tool1", "Tool2"],
  "playbook": "Step 1 -> Step 2 -> Step 3",
  "common_mistakes": ["Mistake 1", "Mistake 2"]
}
```

## Common Commands Cheat Sheet

| Task | Command |
|------|---------|
| Get personalized ideas | `python3 scripts/idea_generator.py --capital 1000 --time 10 --skills "writing" --top 5` |
| Interactive profiler | `python3 scripts/idea_generator.py --interactive` |
| List all 50 ideas | `python3 scripts/idea_evaluator.py --list` |
| Evaluate one idea | `python3 scripts/idea_evaluator.py --idea "Micro-SaaS"` |
| Compare two ideas | `python3 scripts/idea_evaluator.py --idea "Newsletter" --compare "SaaS"` |
| Build 90-day roadmap | `python3 scripts/roadmap_builder.py --idea "Digital Products" --output roadmap.md` |
| Project subscription revenue | `python3 scripts/revenue_calculator.py subscription --subscribers 1000 --conversion 5 --price 10 --churn 5 --growth 10` |
| Project investment income | `python3 scripts/revenue_calculator.py investment --capital 50000 --yield-rate 4 --contribution 500` |
| Init progress tracker | `python3 scripts/progress_tracker.py --init` |
| Add income stream | `python3 scripts/progress_tracker.py --add-stream --name "Newsletter" --category content --target 5000` |
| Log monthly entry | `python3 scripts/progress_tracker.py --log --stream "Newsletter" --month 2026-06 --revenue 350 --hours 12` |
| Generate report | `python3 scripts/progress_tracker.py --report` |

All scripts support `--help` for full documentation.
