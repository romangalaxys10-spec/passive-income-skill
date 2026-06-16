# Evaluation Framework

> How to score, compare, and choose between passive income ideas.

The biggest mistake people make with passive income is choosing ideas based on what *sounds* cool rather than what *fits* their situation. A $10k/month YouTube channel sounds great until you realize you hate being on camera and have 30 minutes a week to spare.

This framework turns that vague "what should I do?" question into a numbers-driven decision.

## The 7 Dimensions

Every idea in the catalog is scored on 7 dimensions, each on a 1–10 scale. The overall score is a weighted average that prioritizes the dimensions most aligned with the goal of *passive* income.

### 1. Passive Score (weight: 25%)

The most important dimension. How passive is the income *once the asset is built*?

- **10/10**: Truly hands-off. Money shows up whether you work or not. Examples: dividend investing, HYSA, REITs.
- **7-9/10**: Minimal maintenance. A few hours a month. Examples: digital products, stock photography, Notion templates.
- **4-6/10**: Meaningful ongoing work, but you've decoupled hours from dollars. Examples: newsletters, YouTube channels.
- **1-3/10**: Mostly active income dressed up as passive. Examples: consulting, freelancing with retainers.

**Key insight**: Most ideas are not passive *while you're building them*. A newsletter requires weekly writing for 6–24 months before the paid tier generates meaningful revenue. Plan for that build phase.

### 2. Speed to Revenue (weight: 15%)

How fast can you realistically see your first dollar?

- **10/10**: First sale in days. Examples: Notion templates on Gumroad, printables on Etsy.
- **7-8/10**: First sale in weeks. Examples: affiliate marketing, print-on-demand.
- **4-6/10**: First sale in months. Examples: niche sites, paid newsletters, online courses.
- **1-3/10**: First sale in years. Examples: traditional publishing, patent licensing.

### 3. Scalability (weight: 15%)

How big can this grow?

- **10/10**: Effectively unlimited. Examples: digital products, software, content.
- **5-7/10**: Limited by your time or capital. Examples: membership sites, vending machines.
- **1-3/10**: Hard ceiling. Examples: renting out your single car, single ATM.

### 4. Low Maintenance (weight: 15%)

How much ongoing work does it take *after* the asset is built?

- **10/10**: Zero ongoing work. Examples: dividend stocks, HYSA.
- **7-9/10**: A few hours a month. Examples: digital products, stock photography.
- **3-6/10**: Significant weekly effort. Examples: newsletters, podcasts.
- **1-2/10**: Effectively a full-time job. Examples: SaaS, active membership sites.

### 5. Capital Efficiency (weight: 10%)

How much revenue can you generate per dollar of capital deployed?

- **10/10**: $0–$100 capital. Examples: digital products, content.
- **6-8/10**: $100–$1k capital. Examples: print-on-demand, vending machine.
- **3-5/10**: $1k–$10k capital. Examples: SaaS, subscription box, dropshipping.
- **1-2/10**: $10k+ capital. Examples: real estate, big stock portfolios.

### 6. Risk-Adjusted Return (weight: 10%)

How likely are you to lose money?

- **10/10**: Almost no downside. Examples: HYSA, dividend ETFs (long-term).
- **7-8/10**: Low risk. Examples: digital products, content.
- **4-6/10**: Medium risk. Examples: SaaS, dropshipping, crypto staking.
- **1-3/10**: High risk. Examples: speculative crypto, domain flipping.

### 7. Skill Leverage (weight: 10%)

How much does this idea benefit from *your specific* skills?

- **10/10**: Highly leveraged. A skilled designer earns 5x more on Notion templates than a beginner.
- **5-7/10**: Moderately leveraged. Skills help but aren't decisive.
- **1-3/10**: Anyone can do it equally well. Examples: HYSA, dividend investing.

## How To Use The Framework

### Step 1: Profile Yourself

Before scoring any idea, write down:

1. **Capital available** — How much can you deploy in the next 90 days *without stress*?
2. **Time available** — How many hours per week, realistically, for the next 6 months?
3. **Skills** — What are you already good at? (This is where you have unfair advantage.)
4. **Risk tolerance** — How would you feel if you lost 50% of your invested capital?
5. **Time horizon** — When do you need to see first revenue? (Be honest — if you need money next month, that eliminates 70% of ideas.)

### Step 2: Filter Hard Constraints

Eliminate ideas that violate your hard constraints:

- Can't afford the capital? Cut.
- Time horizon too short? Cut.
- Risk too high? Cut.

The `idea_generator.py` script does this automatically.

### Step 3: Score The Survivors

For each remaining idea, run `idea_evaluator.py` to get the 7-dimension score.

### Step 4: Compare Top 3

Use `idea_evaluator.py --compare` to see a side-by-side table.

### Step 5: Apply Judgment

The numbers are guidance, not gospel. Ask:

- Which idea am I most likely to stick with for 12+ months? (Most people quit too early. Pick what you'll actually keep doing.)
- Which idea builds an asset I can sell later? (Some assets have exit value: SaaS, niche sites, email lists. Others don't: dividend stocks, HYSA.)
- Which idea teaches me skills I want to learn? (Building a SaaS teaches you product, marketing, sales. Buying dividend stocks teaches you nothing.)
- Which idea fits my personality? (Introvert + podcast = bad fit. Extrovert + niche blog = underusing your strengths.)

## Worked Example

**Profile**: 30-year-old developer, $5k savings, 15 hours/week, intermediate coding skills, 500 Twitter followers, medium risk tolerance, needs first revenue in 3 months.

**Hard filters** eliminate: dividend investing (low capital), traditional publishing (too slow), ATM placement (capital), real estate (capital).

**Top 3 survivors after scoring**:

1. **Micro-SaaS** (8.4/10) — Capital-efficient, leverages coding skills, scalable. Downside: high maintenance, slow to revenue.
2. **AI Services / Wrappers** (8.0/10) — Faster to revenue than SaaS, leverages dev skills. Downside: less defensible.
3. **Digital Products** (7.9/10) — Highest passive score, lowest risk. Downside: lower ceiling without audience.

**Recommendation**: Start with **AI Services** as the faster path to revenue. Build the wrapper, validate the market, then convert the learnings into a **Micro-SaaS** with a real moat. Use profits to fund a **Dividend Investing** stream on the side.

This is what a good recommendation looks like: personalized, sequenced, and grounded in trade-offs.

## Common Decision Mistakes

- **Optimizing for the highest revenue ceiling**: A $50k/month SaaS sounds great, but if you can't code, you'll never get there. Pick ideas you can actually execute.
- **Ignoring personality fit**: Introverts shouldn't start podcasts. Disorganized people shouldn't run membership sites. Honest self-assessment beats hype.
- **Picking more than 2 ideas at once**: Diversification is for *after* you've built your first income stream. Focus until you have $1k/month from one source, then add a second.
- **Quitting at month 4**: Almost every passive income idea has a "trough of disillusionment" around months 3–6 where progress feels slow. Push through.
- **Comparing to outliers**: Yes, some YouTubers make $100k/month. That's the 0.01%. Plan for the 50th percentile outcome, which is much more modest and much more achievable.
