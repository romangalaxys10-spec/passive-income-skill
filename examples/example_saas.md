# Example: Building a Micro-SaaS for Indie Consultants

> Walkthrough of how to build a profitable micro-SaaS in 14 months. Numbers are illustrative but realistic.

## Profile

- **Idea**: Micro-SaaS (#9)
- **Builder**: Marcus (anonymized, see Case Studies doc)
- **Starting capital**: $5,000 (saved from day job)
- **Time available**: 20 hours/week (nights + weekends)
- **Skills**: Senior developer (8 years experience)
- **Audience**: 0 (no Twitter, no blog)
- **Risk tolerance**: Medium

## Problem Discovery (Month 1)

Interviewed 12 freelance designers about their workflow pain. Asked: "Walk me through how you handle a new client project from start to finish."

Patterns emerged:
- 9/12 used Notion for project management
- 11/12 used separate Google Sheets for time tracking
- 10/12 manually copied data between Notion and Sheets for invoicing
- 8/12 had missed invoicing at least once due to this manual process

**Pain point identified**: Time tracking + invoicing integration with Notion.

## Validation (Month 2)

### Pre-sale test
- Built a landing page with mockups
- Posted in 3 communities: r/Notion, Indie Hackers, Twitter (#NotionCommunity)
- Offered lifetime deal: $299 for first 10 customers
- Result: 5 pre-sales in 2 weeks = $1,495

This validated the idea before any code was written.

### Technical feasibility check
- Notion API: available, well-documented
- Stripe: easy integration for invoicing
- Total stack: Next.js + Supabase + Stripe + Notion API

## MVP Build (Months 2-3)

### What was built (the MVP)
1. Notion OAuth integration
2. Time tracking widget that lives in Notion pages
3. Auto-generated invoices from time entries
4. Stripe payment links on invoices
5. Basic dashboard: total time, total invoiced, total paid

### What was NOT built
- Reports/analytics (deferred)
- Team features (deferred)
- Multiple currencies (deferred)
- Mobile app (deferred)

### Technical decisions
- Next.js 14 (App Router) + TypeScript
- Supabase (auth + Postgres)
- Vercel for hosting (free tier)
- Stripe for payments ($0 upfront, 2.9% + 30¢ per transaction)
- Loops for transactional email ($8/month)

Total cost: $20/month (Vercel Pro + Loops + domain)

## Launch (Month 4)

### Product Hunt launch
- Prepared for 2 weeks: demo video, screenshots, founder comment
- Launched on a Tuesday (best day for B2B)
- Result: #4 Product of the Day
- 800 visitors, 60 signups, 8 conversions at $19/month
- End of month 4 MRR: $152

### Other launch channels
- Hacker News: posted Show HN. 30 upvotes, 200 visitors, 3 conversions.
- Reddit r/SideProject: 50 visitors, 1 conversion.
- Indie Hackers: posted launch. 100 visitors, 2 conversions.

## Months 5-8: Growth Through Iteration

### Month 5 ($400 MRR)
- Shipped 4 improvements based on user feedback:
  1. Recurring time entries (most-requested feature)
  2. Better invoice templates
  3. CSV export
  4. Dark mode
- 5 new paying customers (12 total)
- 2 cancellations (customers who weren't a fit)

### Month 6 ($800 MRR)
- Added Zapier integration (users wanted automation)
- 8 new paying customers (20 total)
- 0 cancellations (retention improving)

### Month 7 ($1,400 MRR)
- Launched affiliate program (20% recurring commission)
- 12 new paying customers (32 total)
- 2 cancellations

### Month 8 ($2,100 MRR)
- Shipped team features (3 seats per workspace)
- Raised price from $19 to $29/month (new customers only)
- 18 new paying customers (50 total)
- 3 cancellations (pricing-related)

## Months 9-14: Scaling

| Month | MRR | Customers | Cancellations | Notes |
|-------|-----|-----------|---------------|-------|
| 9 | $2,800 | 65 | 4 | Added annual plan (10% discount) |
| 10 | $3,400 | 80 | 5 | SEO started ranking |
| 11 | $3,900 | 92 | 6 | Sponsorship on indie hackers newsletter |
| 12 | $4,200 | 100 | 7 | Featured in Notion's integration gallery |
| 13 | $4,500 | 108 | 8 | Word of mouth driving most growth |
| 14 | $4,800 | 116 | 8 | Stable growth, sustainable |

## What Worked

1. **Pre-sales before building**: $1,495 in pre-sales funded the first 3 months and validated demand.
2. **Narrow MVP**: 14-day build cycle. Shipped the smallest version that solved the core pain.
3. **Pricing increase**: Going from $19 to $29 dropped conversions 20% but increased MRR per customer 52%. Net positive.
4. **Notion integration gallery**: Free traffic from Notion's official marketplace.
5. **Annual plans**: Reduced churn. ~30% of customers chose annual.
6. **Affiliate program**: 2 super-affiliates drive 25% of new signups now.

## What Didn't Work

1. **Free tier**: Initially had a free tier. 95% of users were free, 5% paid. Killed free tier in month 6, conversions went UP because the funnel wasn't diluted.
2. **Twitter marketing**: Posted weekly for 6 months. 80 followers, 0 customers. SEO and Product Hunt were 100x better channels.
3. **Custom features for big clients**: Two clients wanted custom features for $5k each. Took the deals, spent 80 hours on each, lost 2 months of roadmap. Killed this practice.
4. **Sponsorship on Twitter**: Paid $500 for a Twitter shoutout from a "startup tips" account. 0 conversions. Don't trust Twitter impressions.

## Key Decisions

1. **Solo founder for first 12 months**: Could have hired help. Didn't. Profitable from month 4, kept all equity.
2. **No funding**: Bootstrapped entirely on pre-sales + savings. No investor pressure.
3. **No exit goal**: Building for the long term. Rejected 2 acquisition offers ($80k, $120k) in year 1.
4. **Customer support as feature**: Responded to every email within 4 hours. Customers raved about support in reviews.

## Year 1 Numbers (14 months)

- **Total revenue**: $42,800 (sum of MRR × months, plus $1,495 in pre-sales)
- **Total expenses**: $2,800 (hosting, email, domain, Notion API quota)
- **Net profit**: $40,000
- **Total hours invested**: ~1,200 (20 hrs/week × 60 weeks)
- **Effective hourly rate**: ~$33/hour (will improve as MRR grows without proportional hours)

## Year 2 Plan

- Reach $10k MRR by end of year 2
- Hire part-time contractor for customer support (10 hrs/week)
- Add 5 more integrations (Trello, Asana, Linear, Jira, ClickUp)
- Consider S-Corp election when net profit exceeds $60k/year

## Lessons For Other Builders

1. **Pre-sell before building**. $1,495 in pre-sales was the best validation. If you can't get pre-sales, don't build.
2. **Ship MVP in 14 days**. Anything longer means scope creep. Set a hard deadline.
3. **Charge from day 1**. Free tiers attract tire-kickers. The first paying customer is worth 100 free users.
4. **Customer support is marketing**. Fast responses = word-of-mouth. 50% of growth came from referrals.
5. **Don't chase channels that don't work**. Twitter was a waste of time for B2B SaaS. Should have focused on SEO and integrations earlier.
6. **Honest pricing beats generous pricing**. Free tier hurt us. Pricing increase helped us.

## Files Used

- `references/ideas_database.json` — Used idea #9 (Micro-SaaS)
- `docs/EXECUTION_PLAYBOOKS.md` — Platform/SaaS playbook
- `templates/business_plan.md` — Initial plan
- `scripts/revenue_calculator.py` — Projected MRR growth
- `scripts/progress_tracker.py` — Tracked MRR

## Replicate This Example

```bash
# Step 1: Validate SaaS fits your profile
python3 scripts/idea_generator.py --capital 5000 --time 20 --skills "developer" --audience 0 --risk medium --top 5

# Step 2: Evaluate Micro-SaaS specifically
python3 scripts/idea_evaluator.py --idea "Micro-SaaS"

# Step 3: Compare with AI Services (alternative)
python3 scripts/idea_evaluator.py --idea "Micro-SaaS" --compare "AI Services"

# Step 4: Build a 90-day roadmap
python3 scripts/roadmap_builder.py --idea "Micro-SaaS" --output my_roadmap.md

# Step 5: Project subscription revenue
python3 scripts/revenue_calculator.py subscription --subscribers 100 --conversion 8 --price 29 --churn 7 --growth 15
```
