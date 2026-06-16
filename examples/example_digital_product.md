# Example: Selling Notion Templates for Designers

> Walkthrough of how to build a profitable digital product business in 8 months. Numbers are illustrative but realistic.

## Profile

- **Idea**: Notion Templates (#17) + Sell Notion Dashboards (#46)
- **Builder**: Sarah (anonymized, see Case Studies doc)
- **Starting capital**: $200
- **Time available**: 10 hours/week
- **Skills**: Designer (5 years experience)
- **Audience**: 2,000 Twitter followers
- **Risk tolerance**: Low

## Niche Selection

**Broad niche**: Notion templates (saturated)
**Sub-niche**: Notion templates for designers (still competitive)
**Micro-niche**: Notion templates specifically for freelance designers managing client projects

**Why this niche**:
- Personal expertise (5 years as freelance designer)
- Pain point I personally had: project management chaos
- Existing audience in this niche (Twitter designer community)
- Higher willingness to pay than general Notion users ($30-99 vs $5-15)

## Validation

- Surveyed 20 freelance designer friends. 17 said they struggled with project management.
- Pre-sold 5 templates at $30 each before building. Made $150 in week 1.
- Checked Gumroad: 3 competitors in this niche. All priced $19-49. None had the comprehensive client portal I was planning.
- Twitter: searched "freelance designer Notion" — many people asking for recommendations.

## Product Development (Week 1-4)

Built 5 templates:
1. **Freelance Designer OS** — Complete workspace with projects, clients, invoices, content calendar. Price: $99.
2. **Client Portal Template** — Shareable client-facing portal with project status, files, feedback. Price: $49.
3. **Project Tracker** — Simple project tracking with milestones, deliverables, deadlines. Price: $29.
4. **Invoice Tracker** — Track sent invoices, payments, follow-ups. Price: $19.
5. **Content Calendar** — Social media + blog content calendar. Price: $19.

Total time: 40 hours (8 hours per template, including video tutorials)

## Launch Strategy (Week 5-8)

### Step 1: Set up storefront
- Gumroad account (free)
- Custom banner and product photos
- Demo video for each template (3-5 minutes)
- Sales page focused on transformation: "Save 5 hours/week on project admin"

### Step 2: Twitter launch
- Built up to 2,500 followers over 4 weeks with daily Notion tips
- Posted launch thread with screen recordings of templates
- 50 retweets, 12,000 thread views
- Result: 18 sales in launch week = $580

### Step 3: Free template as lead magnet
- Created a simple "Designer Project Brief Template" — free with email signup
- 200 downloads in first month = 200 emails
- Funneled emails to paid templates
- Result: 8 conversions from email list = $240

## Months 1-8 Revenue

| Month | Templates Sold | Total Revenue | Email Subs | Notes |
|-------|----------------|---------------|------------|-------|
| 1 | 8 (launch) | $580 | 200 | Launch week + free lead magnet |
| 2 | 12 | $640 | 380 | Steady organic traffic |
| 3 | 32 | $1,920 | 650 | One template went viral on Twitter |
| 4 | 28 | $1,680 | 920 | Added YouTube channel |
| 5 | 42 | $2,520 | 1,300 | YouTube started driving traffic |
| 6 | 58 | $3,480 | 1,750 | Launched $99 "Designer OS" bundle |
| 7 | 72 | $4,200 | 2,200 | Bundle became 60% of revenue |
| 8 | 95 | $5,400 | 2,650 | Affiliate program launched |

## What Worked

1. **Niche expertise**: Real design experience meant templates solved real problems. Customers could tell.
2. **Premium pricing**: $99 bundle outperformed $19 single templates 3:1 in revenue.
3. **Twitter content marketing**: Daily tips + template showcases built audience before launch.
4. **YouTube tutorials**: Each template got a YouTube walkthrough. Videos drove 30% of sales by month 5.
5. **Email funnel**: Free template → email list → paid template sequence converted 4% of subscribers.

## What Didn't Work

1. **Etsy store**: Tried Etsy. 4 months in, made $40. Etsy buyers want $5 printables, not $30 templates.
2. **Affiliate program (early)**: Set up at month 2. 0 sales for 4 months. Affiliates need hand-holding. Reactivated at month 8 with active outreach — got 5 super-affiliates who now drive 20% of sales.
3. **Custom template service**: Offered custom templates for $500. Got 3 clients but each took 20+ hours. Killed it — hourly rate too low.
4. **Notion Marketplace**: Submitted to official marketplace. Got rejected (Notion requires exclusive content). Decided it wasn't worth exclusivity.

## Key Decisions

1. **No course in year 1**: Could have launched a $199 course on freelance design systems. Deferred to year 2. Focus on templates first.
2. **Kept Twitter as primary channel**: LinkedIn and Instagram tried. Both converted at 0.5% vs Twitter's 4%. Poured resources into Twitter.
3. **Bundle strategy**: $99 bundle (all 5 templates) launched at month 6. It became 60% of revenue. Should have done it at month 2.

## Year 1 Numbers (8 months)

- **Total revenue**: $20,420
- **Total expenses**: $1,420 (Gumroad fees, ConvertKit, Canva Pro, domain)
- **Net profit**: $19,000
- **Total hours invested**: ~320 (10 hrs/week × 32 weeks)
- **Effective hourly rate**: ~$60/hour

## Year 2 Plan

- Publish 5 more templates (collaborating with other designers)
- Launch $199 course on freelance design systems
- Build membership community ($29/month) for ongoing template access + community
- Goal: $8,000/month by end of year 2

## Lessons For Other Builders

1. **Niche to your expertise**. Being a real designer made the templates 10x better than what a generic creator would make.
2. **Premium pricing works**. The $99 bundle was scary to launch. It tripled revenue.
3. **Free lead magnets are essential**. 200 emails in month 1 was worth more than 200 Twitter followers.
4. **Pick ONE platform**. Twitter won. Should have stopped trying Instagram/LinkedIn sooner.
5. **Bundle from day 1**. The bundle is the highest-margin product. Launching it at month 6 was a missed opportunity.

## Files Used

- `references/ideas_database.json` — Used idea #17 (Notion Templates) and #46 (Notion Dashboards)
- `docs/EXECUTION_PLAYBOOKS.md` — Digital Products playbook
- `templates/business_plan.md` — Initial plan
- `scripts/revenue_calculator.py` — Projected revenue before launch
- `scripts/progress_tracker.py` — Tracked monthly sales

## Replicate This Example

```bash
# Step 1: Validate the niche fits your profile
python3 scripts/idea_generator.py --capital 200 --time 10 --skills "design" --audience 2000 --risk low --top 5

# Step 2: Evaluate Notion Templates specifically
python3 scripts/idea_evaluator.py --idea "Notion Templates"

# Step 3: Compare with similar ideas
python3 scripts/idea_evaluator.py --idea "Notion Templates" --compare "Digital Products"

# Step 4: Build a 90-day roadmap
python3 scripts/roadmap_builder.py --idea "Notion Templates" --output my_roadmap.md

# Step 5: Project sales-based revenue
python3 scripts/revenue_calculator.py sales --sales 20 --price 50 --growth 15
```
