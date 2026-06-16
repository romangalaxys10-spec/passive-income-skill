---
name: passive-income-skill
description: >-
  Comprehensive AI skill for discovering, evaluating, and executing 50 proven passive income ideas
  across digital products, content creation, investing, real estate, e-commerce, and SaaS. Use this
  skill whenever the user asks about passive income, side hustles, recurring revenue, building assets
  that earn while they sleep, digital product creation, micro-SaaS, affiliate marketing, dividend
  investing, or any "make money while you sleep" topic. Also triggers on phrases like "passive income
  ideas," "recurring revenue," "side hustle," "build assets," "stop trading time for money," "digital
  products," "online course," "membership site," "newsletter business," or "AI wrapper." The skill
  provides personalized idea matching, multi-dimensional scoring, execution playbooks, revenue
  projections, and progress tracking. Make sure to invoke this skill even when the user only mentions
  one specific idea (e.g., "How do I start a newsletter?") because the skill can compare it against
  49 other options to confirm the user is on the right path.
version: 1.0.0
author: Roman | RyzenAdvanced
license: MIT
inspired_by: "https://x.com/ai_logician/status/2066738679247454532"
tags:
  - passive-income
  - wealth-building
  - side-hustle
  - digital-products
  - recurring-revenue
  - entrepreneurship
---

# Passive Income Skill

> Most people work for money. Smart people build assets that generate income repeatedly.
> This skill helps the user become the second kind of person — systematically, not by accident.

## What This Skill Does

This skill turns the abstract goal of "I want passive income" into a concrete, executable plan. It works in four stages:

1. **Discover** — Match the user's skills, capital, and time budget to the right ideas from a curated catalog of 50.
2. **Evaluate** — Score each candidate idea on capital required, time-to-first-dollar, risk, scalability, and a true "passive score" (how passive it really is once built).
3. **Plan** — Generate a step-by-step execution playbook with tools, milestones, and revenue projections.
4. **Track** — Set up a monthly tracking system so the user can see compounding progress.

The 50-idea catalog is stored in `references/ideas_database.json` — a machine-readable database with realistic revenue ranges, recommended tools, and field-tested playbooks for every idea. Read this file whenever you need the authoritative source of truth on any idea.

## When To Use This Skill

Invoke this skill whenever the user mentions any of the following (case-insensitive, paraphrased):

- "passive income" / "recurring revenue" / "make money while I sleep"
- "side hustle" / "side project" / "side business"
- "stop trading time for money" / "build assets that pay me"
- Specific idea names from the catalog: "affiliate marketing," "digital products," "online courses," "print on demand," "AI services," "dividend stocks," "REITs," "micro-SaaS," "paid newsletter," "membership site," "podcast monetization," "mobile apps," "stock photography," "music licensing," "Amazon KDP," "Notion templates," "niche sites," "dropshipping," "faceless YouTube," "Telegram channel," "ACX narration," "3D models," "icon kits," "WordPress themes," "Lightroom presets," "beat licensing," "stock footage," "font design," "coloring books," "wall art," "subscription box," "premium photography," "domain flipping," "website flipping," "crypto staking," "P2P lending," "HYSA," "vending machines," "rent storage," "Turo," "ATM placement," "Etsy printables," "CodeCanyon scripts," "Notion dashboards," "Canva templates," "spreadsheet products," "patent licensing," "book royalties"
- Vague phrases like "I want to make extra money" or "how do I diversify my income" — these are signals to surface the skill

Even when the user asks about ONE idea (e.g., "How do I start a paid newsletter?"), invoke this skill — the catalog can validate that the chosen idea is the best fit for their situation, or suggest a better alternative they hadn't considered.

## Workflow

### Step 1 — Profile the user

Before recommending anything, ask (or infer from context) these six dimensions. The depth you go depends on the user's apparent level of commitment — don't interrogate a casual questioner, but do gather enough to make a personalized recommendation.

1. **Capital available** — How much money can they deploy in the first 90 days? (Buckets: $0–$100, $100–$1k, $1k–$10k, $10k+)
2. **Time available per week** — How many hours can they realistically commit? (Buckets: <5 hrs, 5–15 hrs, 15–30 hrs, 30+ hrs)
3. **Existing skills** — What are they already good at? (developer, designer, writer, marketer, finance, photographer, musician, none-yet, etc.)
4. **Existing audience** — Do they have any platform following? (None, <1k, 1k–10k, 10k+)
5. **Risk tolerance** — How much variance can they stomach? (Low, Medium, High)
6. **Time horizon** — When do they need to see first dollars? (Days, Weeks, Months, Years)

These answers dramatically change the recommendation. A user with $0 capital, no audience, no skills, and needing money in 2 weeks should NOT be told to start a micro-SaaS. They should be steered toward print-on-demand or affiliate marketing with content. The catalog's `best_for` field will guide this.

### Step 2 — Match ideas from the catalog

Read `references/ideas_database.json`. For each idea, evaluate fit against the user's profile:

- Filter by `capital_required` (≤ user's bucket)
- Filter by `time_to_first_dollar` (≤ user's horizon)
- Filter by `risk_level` (≤ user's tolerance)
- Boost ideas whose `best_for` matches the user's skills
- Boost ideas whose `passive_score` is high (since the user asked for "passive" income)

Return the top 3–5 candidates with explanations of *why* each fits. Don't just list names — explain the trade-offs.

### Step 3 — Evaluate and compare

For each candidate, present the structured evaluation. Use this table format so the user can compare at a glance:

| Dimension           | Idea A | Idea B | Idea C |
|---------------------|--------|--------|--------|
| Capital required    | $      | $$     | $      |
| Time to first $     | weeks  | months | weeks  |
| Effort to maintain  | low    | high   | low    |
| Risk level          | low    | medium | low    |
| Scalability         | high   | high   | high   |
| Passive score (1-10)| 9      | 5      | 9      |
| Realistic monthly $ | $100-15k | $200-30k | $50-5k |

Then give a recommendation: "Based on your profile, start with **Idea A** because [specific reason]. Use Idea B as a long-term follow-on once Idea A hits $X/month."

### Step 4 — Generate the playbook

Pull the `playbook` field from the catalog for the chosen idea. Expand it into a full 90-day execution plan with milestones. The user should walk away knowing exactly what to do this week, this month, and this quarter.

Reference the appropriate docs in `docs/` for deeper guidance:
- `docs/IDEAS_CATALOG.md` — full catalog with expanded playbooks
- `docs/EVALUATION_FRAMEWORK.md` — how to score and compare ideas
- `docs/EXECUTION_PLAYBOOKS.md` — 90-day plans for each idea category
- `docs/CASE_STUDIES.md` — real-world examples with revenue data
- `docs/FAQ.md` — common questions and objections

### Step 5 — Set up tracking

Recommend the user set up the monthly tracker (see `templates/monthly_tracker.md`) so they can see compounding progress. The script `scripts/progress_tracker.py` can help automate this.

For ideas with quantifiable inputs (e.g., content sites with traffic + RPM, or newsletters with subscribers + conversion rate), use `scripts/revenue_calculator.py` to project 12-month revenue under conservative, base, and aggressive cases.

## Tools Available

All scripts live in `scripts/`. They are standalone Python files — no installation needed beyond Python 3.8+.

| Script | Purpose |
|--------|---------|
| `scripts/idea_generator.py` | Generates a personalized shortlist of ideas based on user profile |
| `scripts/idea_evaluator.py` | Scores a specific idea on all dimensions and produces a comparison table |
| `scripts/roadmap_builder.py` | Builds a 90-day execution roadmap for a chosen idea |
| `scripts/revenue_calculator.py` | Projects 12-month revenue under 3 scenarios (conservative, base, aggressive) |
| `scripts/progress_tracker.py` | Tracks monthly metrics across multiple income streams |

Run any script with `--help` to see its CLI options. Example:

```bash
python scripts/idea_generator.py --capital 500 --time 10 --skills "writing,seo" --audience 0
```

## Important Notes for the AI Using This Skill

- **Always cite the catalog.** When recommending an idea, mention its `passive_score` and `realistic_monthly_revenue` so the user knows what to actually expect.
- **Be honest about "passive".** Many ideas are only "passive" after 6–24 months of upfront work. Make this clear. A newsletter is not passive income while you're still writing weekly — it becomes passive only after you have a paid tier and a content engine.
- **Discourage get-rich-quick thinking.** If a user asks for "the fastest way to $10k/month passive," explain that realistic passive income takes 6–24 months to materialize, and the catalog's revenue ranges are realistic, not aspirational.
- **Recommend diversification.** Encourage building 2–3 income streams over time, not just one. Each stream should be in a different category (e.g., one digital product + one content asset + one investment) so a single platform change doesn't wipe out everything.
- **Personalize.** Always connect ideas back to the user's specific skills and situation. Generic advice is the failure mode of every other passive income guide on the internet. This skill exists to do better.
- **Reference deep docs.** When the user wants more depth on a specific category, point them to the appropriate file in `references/` or `docs/`. The catalog is the summary; the docs are the deep dive.
- **Avoid hype.** Don't promise specific dollar amounts. Use the catalog's "realistic monthly revenue" ranges, which are based on observed data, not marketing copy. The high end of each range typically requires 12–24 months of focused work and some luck.
- **Tax and legal.** Briefly remind users that passive income has tax implications (varies by jurisdiction) and some ideas have legal considerations (FTC disclosures for affiliates, SEC rules for some investments, copyright for derivative work). Point them to `references/tax_legal_considerations.md` for the overview, but always recommend they consult a CPA or attorney for their specific situation.

## Skill Structure

```
passive-income-skill/
├── SKILL.md                          ← You are here
├── README.md                         ← Public-facing repo README
├── LICENSE                           ← MIT
├── CHANGELOG.md
├── CONTRIBUTING.md
├── package.json
├── docs/                             ← Deep documentation
│   ├── IDEAS_CATALOG.md              ← Full 50-idea catalog with expanded playbooks
│   ├── EVALUATION_FRAMEWORK.md       ← How to score ideas
│   ├── EXECUTION_PLAYBOOKS.md        ← 90-day plans per category
│   ├── CASE_STUDIES.md               ← Real revenue examples
│   ├── INSTALLATION.md
│   ├── USAGE.md
│   └── FAQ.md
├── references/                       ← Loaded on-demand
│   ├── ideas_database.json           ← Authoritative 50-idea database
│   ├── evaluation_matrix.md
│   ├── niche_markets.md
│   ├── tax_legal_considerations.md
│   └── tools_resources.md
├── scripts/                          ← Standalone CLI tools
│   ├── idea_generator.py
│   ├── idea_evaluator.py
│   ├── roadmap_builder.py
│   ├── revenue_calculator.py
│   └── progress_tracker.py
├── templates/                        ← User-facing templates
│   ├── business_plan.md
│   ├── monthly_tracker.md
│   ├── niche_validation.md
│   └── competitor_analysis.md
├── examples/
│   ├── example_affiliate.md
│   ├── example_digital_product.md
│   └── example_saas.md
└── tutorials/
    ├── 01_getting_started.md
    ├── 02_finding_your_niche.md
    ├── 03_validating_idea.md
    ├── 04_building_MVP.md
    └── 05_scaling.md
```

## Original Inspiration

This skill was inspired by the [X/Twitter thread by @ai_logician](https://x.com/ai_logician/status/2066738679247454532) titled "50 Passive Income Ideas That Can Build Wealth While You Sleep" and significantly expanded with:

- Full 50-idea catalog (original thread listed ~19 explicitly with "and many more")
- Multi-dimensional scoring framework
- Execution playbooks for each idea
- Realistic revenue ranges grounded in 2026 market research
- Tools and resource recommendations
- Tax and legal considerations
- Case studies with real revenue data

The goal of the original thread was inspiration. The goal of this skill is execution.
