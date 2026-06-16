# Tutorial 1: Getting Started with the Passive Income Skill

> Welcome. This tutorial walks you through your first session with the skill. By the end, you'll have a personalized shortlist of ideas and a 90-day roadmap.

**Time to complete**: 30 minutes
**Prerequisites**: Python 3.8+ installed, this skill cloned to your computer

## Step 1: Verify the skill is working

Open a terminal in the skill directory and run:

```bash
python3 scripts/idea_evaluator.py --list
```

You should see all 50 ideas listed with their emojis. If you see an error, check the [Installation guide](../docs/INSTALLATION.md).

## Step 2: Run the interactive profiler

Run:

```bash
python3 scripts/idea_generator.py --interactive
```

Answer the 6 questions honestly:

1. **Capital**: How much money can you realistically deploy in the next 90 days? Don't include emergency fund money.
2. **Time per week**: How many hours can you commit *consistently* for 6+ months? Be honest — 5 hrs/week sustained beats 20 hrs/week for 2 weeks.
3. **Skills**: What are you good at? (developer, designer, writer, marketer, photographer, etc.)
4. **Audience**: How many followers/subscribers do you have? (0 is fine — most people start here)
5. **Risk tolerance**: How would you feel if you lost 50% of your invested capital in the first year?
6. **Time horizon**: When do you need to see first dollars?

The script outputs your top 5 ideas ranked by fit.

**Example output**:
```
#1  📚  Digital Products  (score: 31/40)
    Category:           digital
    Capital required:   $
    Time to first $:    weeks
    Passive score:      9/10
    Realistic monthly:  $100 - $50,000+
    Summary:            Create once, sell infinitely...
```

## Step 3: Deep-dive into your top pick

Pick the idea that resonates most (not necessarily #1 — your gut matters). Evaluate it:

```bash
python3 scripts/idea_evaluator.py --idea "Digital Products"
```

This shows:
- 7-dimension score (passive, capital efficiency, speed, scalability, risk, maintenance, skill leverage)
- Overall score and grade (A+, A, B+, etc.)
- Recommended tools
- Step-by-step playbook
- Common mistakes to avoid

## Step 4: Compare with alternatives

Before committing, compare your top pick with 2 alternatives:

```bash
python3 scripts/idea_evaluator.py --idea "Digital Products" --compare "Online Courses"
python3 scripts/idea_evaluator.py --idea "Digital Products" --compare "Notion Templates"
```

The side-by-side comparison helps you see trade-offs clearly.

## Step 5: Build your 90-day roadmap

Once you've picked an idea, generate a roadmap:

```bash
python3 scripts/roadmap_builder.py --idea "Digital Products" --output my_roadmap.md
```

Open `my_roadmap.md` in your editor. You'll see:
- Realistic revenue range for this idea
- Recommended tools
- 3-phase execution plan (Days 1-14, 15-45, 46-90)
- Weekly tracking template
- Common mistakes to avoid
- Resources for deeper learning

## Step 6: Project your revenue

Use the revenue calculator to set realistic expectations:

```bash
# For digital product sales:
python3 scripts/revenue_calculator.py sales --sales 10 --price 30 --growth 15

# For content (if you picked content):
python3 scripts/revenue_calculator.py traffic --traffic 2000 --rpm 15 --growth 20

# For subscription (SaaS/newsletter):
python3 scripts/revenue_calculator.py subscription --subscribers 500 --conversion 5 --price 15 --churn 5 --growth 10
```

The output shows Conservative, Base, and Aggressive scenarios over 12 months.

## Step 7: Set up tracking

Initialize the progress tracker:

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

Review anytime:

```bash
python3 scripts/progress_tracker.py --report
```

## Step 8: Write your business plan

Open `templates/business_plan.md` and fill it in. This forces you to think through:
- Target audience
- Competitive analysis
- Go-to-market plan
- Revenue model
- 90-day milestones
- Risk assessment

Don't skip this step. Most failures happen because people skip planning.

## Step 9: Read the relevant deep docs

Based on your chosen idea category, read:

- **Digital products**: `docs/EXECUTION_PLAYBOOKS.md` → "Digital Products Playbook"
- **Content**: `docs/EXECUTION_PLAYBOOKS.md` → "Content Assets Playbook"
- **SaaS**: `docs/EXECUTION_PLAYBOOKS.md` → "Platform/SaaS Playbook"
- **Investment**: `docs/EXECUTION_PLAYBOOKS.md` → "Investment Income Playbook"
- **E-commerce**: `docs/EXECUTION_PLAYBOOKS.md` → "E-commerce/POD Playbook"

Also read:
- `docs/CASE_STUDIES.md` — Real revenue examples
- `docs/FAQ.md` — Common questions

## Step 10: Start building

By now you should have:
- ✅ A validated idea that fits your profile
- ✅ A 90-day roadmap
- ✅ Realistic revenue projections
- ✅ A tracking system set up
- ✅ A written business plan
- ✅ Knowledge of common mistakes to avoid

**Now stop planning and start building.** The #1 cause of failure in passive income is over-planning and under-executing. Pick the smallest first step from your roadmap and do it today.

## Common Beginner Mistakes

1. **Picking an idea that doesn't fit your profile** — Use the profiler honestly. Don't pick SaaS if you can't code.
2. **Skipping the business plan** — It feels tedious. Do it anyway. 90 minutes of planning saves 90 days of wasted effort.
3. **Setting unrealistic revenue expectations** — The "realistic monthly revenue" ranges in the database are real. Plan for the low end.
4. **Trying to do 3 ideas at once** — Focus on ONE. Add a second only after the first hits $1k/month.
5. **Quitting at month 4** — The trough of disillusionment is real. Push through to month 6 before deciding to pivot.

## Next Steps

- Read [Tutorial 2: Finding Your Niche](02_finding_your_niche.md)
- Read [Tutorial 3: Validating Your Idea](03_validating_idea.md)
- Read [Tutorial 4: Building Your MVP](04_building_MVP.md)
- Read [Tutorial 5: Scaling to $5k/month](05_scaling.md)

Or jump to:
- `docs/EVALUATION_FRAMEWORK.md` — Deep dive on how to evaluate ideas
- `docs/EXECUTION_PLAYBOOKS.md` — 90-day plans per category
- `docs/CASE_STUDIES.md` — Real-world examples
- `references/niche_markets.md` — Curated niche ideas per category
