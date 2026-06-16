# Tutorial 4: Building Your MVP

> You've validated the idea. Now build the Minimum Viable Product — the smallest version that solves the core pain and earns the first dollar.

**Time to complete**: 2-6 weeks depending on idea
**Prerequisites**: Tutorials 1-3 completed, idea validated

## What Is An MVP?

A Minimum Viable Product is the simplest version of your product that:
1. **Solves the core pain** — Not all pains, just the one you validated
2. **Can be sold** — Real money can change hands
3. **CanBe shipped in 2-6 weeks** — Not 6 months

The MVP is NOT:
- A polished, feature-complete product
- A "version 0.1" with everything you'll eventually build
- Something to be embarrassed about

The MVP IS:
- The fastest path to learning what customers actually want
- A chance to gather real revenue data
- A foundation you can iterate on

## MVP Principles

### Principle 1: Cut Features Ruthlessly

For every feature, ask:
- Does this directly solve the validated pain? → Keep
- Is this something customers asked for in interviews? → Keep
- Is this something I think is cool? → Cut
- Is this something competitors have? → Cut (unless customers mentioned it)
- Is this a "nice to have"? → Cut

Your MVP should have 3-5 core features, not 20.

### Principle 2: Use Existing Tools

Don't build what you can buy or borrow. Examples:
- **Auth**: Don't build custom auth. Use Clerk, Supabase Auth, or Auth0.
- **Payments**: Don't build payment processing. Use Stripe or Lemon Squeezy.
- **Email**: Don't build email infrastructure. Use Resend, Loops, or Postmark.
- **Database**: Don't set up your own DB. Use Supabase, Firebase, or PlanetScale.
- **Hosting**: Don't manage servers. Use Vercel, Netlify, or Cloudflare Pages.

### Principle 3: Set A Hard Deadline

Parkinson's Law: Work expands to fill the time available. Set a deadline of 2-4 weeks for your MVP. If you can't ship in that time, your scope is too big. Cut more.

### Principle 4: Charge From Day 1

Free MVPs attract tire-kickers. Charging from day 1:
- Filters out non-serious users
- Generates revenue (even if small)
- Tests real willingness to pay
- Forces you to think about pricing

If you're scared to charge, offer a 14-day money-back guarantee.

### Principle 5: Manual Behind The Scenes

The user-facing experience should feel polished. Behind the scenes, manual is fine:
- Don't build an admin panel. Edit the database directly.
- Don't build reporting. Email users their stats manually.
- Don't build integrations. Use Zapier for the first 10 customers.
- Don't build notifications. Send them yourself.

## MVP Examples By Idea Type

### Digital Product MVP (1-2 weeks)

**The smallest viable digital product**:
- A 20-50 page PDF (not 300 pages)
- A Notion template with 5-10 pages (not 50)
- A video course with 3-5 modules (not 20)
- A preset pack with 5-10 presets (not 50)

**Build process**:
1. Outline the structure (1 day)
2. Create the content (5-10 days)
3. Set up Gumroad storefront (1 day)
4. Write sales page (1 day)
5. Record demo video (1 day)
6. Launch (1 day)

**Tools**: Canva, Notion, Loom, Gumroad

### SaaS MVP (2-4 weeks)

**The smallest viable SaaS**:
- Solves ONE painful workflow
- Has 3-5 core features
- Has auth, billing, and the core value prop
- No team features, no integrations, no mobile app

**Build process**:
1. Set up Next.js + Supabase + Stripe (1 day)
2. Build auth flow (1 day)
3. Build the core feature (5-10 days)
4. Set up billing (1 day)
5. Build basic dashboard (2 days)
6. Polish UI (2-3 days)
7. Launch (1 day)

**Stack**: Next.js + Tailwind + Supabase + Stripe + Vercel

**Don't build**: Admin panel, team features, integrations, mobile app, advanced reporting, notifications, custom domains.

### Content Site MVP (2-3 weeks)

**The smallest viable content site**:
- 10-15 high-quality articles (not 100)
- Clean WordPress or Astro setup
- Email capture from day 1
- 1-2 monetization methods (not 5)

**Build process**:
1. Pick platform + theme (1 day)
2. Set up hosting + domain (1 day)
3. Write 10 articles (10-14 days)
4. Set up email capture (1 day)
5. Apply to 3 affiliate programs (1 day)
6. Publish + announce (1 day)

**Tools**: WordPress + Kadence theme, or Astro for developers

### YouTube Channel MVP (4-6 weeks)

**The smallest viable YouTube channel**:
- 5-10 videos published
- Consistent thumbnail style
- Clear niche positioning
- Email list started

**Build process**:
1. Research 20 video ideas (2 days)
2. Pick top 10 by search volume + competition (1 day)
3. Script first 5 videos (5 days)
4. Record + edit first 5 videos (10 days)
5. Design thumbnail template (1 day)
6. Publish 1 video/week for 5 weeks (ongoing)
7. Set up email capture (1 day)

**Tools**: Phone/camera, CapCut or DaVinci Resolve, Canva for thumbnails

### Newsletter MVP (1-2 weeks)

**The smallest viable newsletter**:
- 4 issues published
- Clear niche + format
- Free subscriber base of 100+
- Welcome sequence set up

**Build process**:
1. Pick platform (Substack, Kit, Beehiiv) (1 hour)
2. Define niche + format (1 day)
3. Write 4 issues (4 days)
4. Set up welcome sequence (1 day)
5. Create lead magnet (1 day)
6. Launch + promote (2 days)

**Tools**: Substack (free) or Kit (free up to 10k subscribers)

### E-commerce / POD MVP (1-2 weeks)

**The smallest viable POD store**:
- 20-50 product listings
- Etsy OR Shopify (not both yet)
- 1 supplier (Printify or Printful)
- Basic SEO optimization

**Build process**:
1. Research trending products (2 days)
2. Create 20-50 designs (5-7 days)
3. Set up store + listings (2 days)
4. Connect POD supplier (1 day)
5. Optimize listings for SEO (1 day)
6. Launch + share (1 day)

**Tools**: Canva or Kittl for design, Printify/Printful for POD, Etsy or Shopify

## MVP Quality Standards

Your MVP should feel polished even if it's simple:

### Visual Quality
- Consistent color palette (use 3-5 colors max)
- Consistent typography (1-2 fonts max)
- Professional images (no stock photos of handshakes)
- Mobile-responsive (test on your phone)

### Copy Quality
- Clear headline that states the benefit
- 3 bullet points of features/benefits
- Social proof (even 1 testimonial beats none)
- Clear pricing and CTA

### Functional Quality
- No broken links
- No broken images
- No obvious bugs
- Fast page load (<3 seconds)

### Trust Signals
- About page (people buy from people)
- Contact info (email at minimum)
- Privacy policy (use a generator)
- Terms of service (use a generator)
- Money-back guarantee (if applicable)

## Common MVP Mistakes

1. **Scope creep** — Adding "just one more feature" until the MVP takes 6 months. Set a deadline. Stick to it.
2. **Over-polishing** — Spending 2 weeks on animations when the core feature doesn't work. Ship imperfect.
3. **Undercharging** — Pricing the MVP at $9 "because it's just an MVP." Charge real money. You can always raise prices later.
4. **No marketing plan** — Building the MVP and expecting customers to find it. Build distribution in parallel.
5. **Listening to everyone** — Every user has feedback. You can't implement all of it. Filter for patterns.
6. **Quitting after launch** — The MVP launch is the start, not the end. Most MVPs need 3-6 months of iteration post-launch.

## Post-Launch: The First 30 Days

After launching your MVP:

### Week 1: Get First 10 Customers
- Personal outreach to 50 people in your target audience
- Post in 5 relevant communities (follow rules!)
- Email your waitlist with the launch announcement
- Goal: 10 paying customers (or 100 free signups)

### Week 2: Gather Feedback
- Email every customer personally
- Ask: "What's one thing that confused you?" and "What's one thing you wish it did?"
- Schedule 3-5 customer calls (15 min each)
- Goal: Identify top 3 friction points

### Week 3: Ship First Improvement
- Pick the #1 friction point from week 2
- Ship a fix
- Email customers: "You asked, we listened"
- Goal: Show momentum, build trust

### Week 4: Plan Iteration 2
- Review all feedback data
- Decide on next 3 improvements to ship in months 2-3
- Set pricing experiments (try +20% on new customers)
- Goal: Clear roadmap for next 90 days

## Tools For Building Your MVP

### No-Code (fastest)
- **Bubble** — Full apps without code
- **Glide** — Apps from spreadsheets
- **Webflow** — Websites with visual builder
- **Make / Zapier** — Automation
- **Airtable** — Database + UI

### Code (most control)
- **Next.js + Tailwind** — Modern web apps
- **Supabase / Firebase** — Backend-as-a-service
- **Stripe** — Payments
- **Vercel / Netlify** — Hosting
- **Clerk / Auth0** — Authentication

### Design
- **Figma** (Free) — UI design
- **Canva** ($13/month) — Marketing materials
- **Undraw** (Free) — Illustrations
- **Unsplash** (Free) — Photos

### Content
- **Notion** (Free) — Writing + planning
- **Loom** (Free) — Demo videos
- **CapCut** (Free) — Video editing
- **GarageBand** (Free on Mac) — Audio editing

## Next Steps

Once your MVP is built and launched:

1. Read [Tutorial 5: Scaling to $5k/month](05_scaling.md)
2. Use `scripts/progress_tracker.py` to track weekly metrics
3. Use `scripts/revenue_calculator.py` to project growth
4. Read `docs/CASE_STUDIES.md` for inspiration on what's possible
5. Join a community (Indie Hackers, r/Entrepreneur, etc.) for support

## MVP Truths To Remember

- **Your first MVP will be embarrassing in retrospect**. That's fine. Ship it anyway.
- **Your customers will surprise you**. They'll use your product in ways you didn't expect.
- **Most features you build will be unused**. Don't build features without customer demand.
- **The MVP is the start of the journey, not the end**. The real work begins after launch.
- **Perfection is the enemy of the MVP**. Ship imperfect. Iterate based on data.
