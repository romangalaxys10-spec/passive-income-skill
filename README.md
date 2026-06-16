# 💰 Passive Income Skill

> **50 proven passive income ideas. Personalized matching, multi-dimensional scoring, 90-day execution playbooks, and progress tracking. Built as a production-grade AI skill.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Made with ❤️](https://img.shields.io/badge/made%20with-%E2%9D%A4-red.svg)](https://github.com/roman-ryzenadvanced/passive-income-skill)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Stars](https://img.shields.io/github/stars/roman-ryzenadvanced/passive-income-skill?style=social)](https://github.com/roman-ryzenadvanced/passive-income-skill/stargazers)

---

## 🎯 What This Is

A complete, production-grade AI skill that helps anyone discover, evaluate, and execute **passive income ideas** — from $0-capital digital products to $100k+ investment portfolios.

**Inspired by** [@ai_logician's viral thread](https://x.com/ai_logician/status/2066738679247454532) on "50 Passive Income Ideas That Can Build Wealth While You Sleep" — significantly expanded with deep research, real revenue data, multi-dimensional scoring, and executable playbooks.

> _"Most people work for money. Smart people build assets that generate income repeatedly. This skill helps you become the second kind of person — systematically, not by accident."_

---

## ✨ Key Features

### 📊 50-Idea Database (Machine-Readable)
Every idea scored on 7 dimensions: passive score, capital efficiency, speed to revenue, scalability, risk, maintenance burden, and skill leverage. Stored as JSON for programmatic access.

### 🎯 Personalized Idea Matching
Tell the skill your capital, time, skills, audience, risk tolerance, and time horizon. Get a ranked shortlist of ideas that actually fit *your* situation — not generic "top 10" lists.

### 📋 90-Day Execution Playbooks
For each idea category, a detailed 3-phase playbook with weekly milestones, recommended tools, common mistakes to avoid, and realistic revenue projections.

### 🧮 Revenue Calculator
Project 12-month revenue under conservative, base, and aggressive scenarios. Supports 4 models: subscription, traffic, investment, and one-off sales.

### 📈 Progress Tracker
Track monthly revenue, hours invested, and trends across multiple income streams. Get insights on top earners, declining streams, and growth rates.

### 📚 Deep Documentation
- **Ideas Catalog** (7,000+ words) — full details on all 50 ideas
- **Evaluation Framework** — how to choose between ideas
- **Execution Playbooks** — 90-day plans per category
- **Case Studies** — real revenue data from 5 builders
- **FAQ** — answers to 30+ common questions
- **Tax & Legal Guide** — US-focused, with international notes
- **Niche Markets** — curated profitable niches per category
- **Tools & Resources** — every recommended tool, organized

### 🛠️ Standalone Python Scripts
No dependencies beyond Python 3.8 standard library. Run anywhere, no installation required.

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/roman-ryzenadvanced/passive-income-skill.git
cd passive-income-skill
```

### 2. Run the interactive profiler

```bash
python3 scripts/idea_generator.py --interactive
```

Answer 6 questions about your situation. Get a ranked shortlist of 5 ideas that fit you.

### 3. Evaluate your top pick

```bash
python3 scripts/idea_evaluator.py --idea "Digital Products"
```

See the 7-dimension score, recommended tools, and step-by-step playbook.

### 4. Build your 90-day roadmap

```bash
python3 scripts/roadmap_builder.py --idea "Digital Products" --output my_roadmap.md
```

### 5. Project your revenue

```bash
# For digital product sales:
python3 scripts/revenue_calculator.py sales --sales 10 --price 30 --growth 15

# For subscription revenue (SaaS, newsletters, memberships):
python3 scripts/revenue_calculator.py subscription --subscribers 500 --conversion 5 --price 15 --churn 5 --growth 10

# For traffic-based revenue (blogs, YouTube):
python3 scripts/revenue_calculator.py traffic --traffic 5000 --rpm 15 --growth 20

# For investment income (dividends, REITs, HYSA):
python3 scripts/revenue_calculator.py investment --capital 50000 --yield-rate 4 --contribution 500
```

### 6. Set up tracking

```bash
python3 scripts/progress_tracker.py --init
python3 scripts/progress_tracker.py --add-stream --name "Digital Products" --category digital --target 1000
python3 scripts/progress_tracker.py --log --stream "Digital Products" --month 2026-06 --revenue 250 --hours 20
python3 scripts/progress_tracker.py --report
```

That's it. You're ready to start building.

📖 **Full installation guide**: [`docs/INSTALLATION.md`](docs/INSTALLATION.md)
📖 **Full usage guide**: [`docs/USAGE.md`](docs/USAGE.md)

---

## 📂 Repository Structure

```
passive-income-skill/
├── SKILL.md                          # Main skill file (AI agent loads this)
├── README.md                         # You are here
├── LICENSE                           # MIT
├── CHANGELOG.md
├── CONTRIBUTING.md
├── package.json                      # Skill metadata
├── .gitignore
│
├── docs/                             # Deep documentation
│   ├── IDEAS_CATALOG.md              # Full 50-idea catalog
│   ├── EVALUATION_FRAMEWORK.md       # How to score ideas
│   ├── EXECUTION_PLAYBOOKS.md        # 90-day plans per category
│   ├── CASE_STUDIES.md               # Real revenue examples
│   ├── INSTALLATION.md
│   ├── USAGE.md
│   └── FAQ.md
│
├── references/                       # Loaded on-demand
│   ├── ideas_database.json           # Authoritative 50-idea database
│   ├── evaluation_matrix.md          # Detailed scoring rubric
│   ├── niche_markets.md              # Curated profitable niches
│   ├── tax_legal_considerations.md   # Tax & legal guide
│   └── tools_resources.md            # All recommended tools
│
├── scripts/                          # Standalone Python tools
│   ├── idea_generator.py             # Personalized idea matching
│   ├── idea_evaluator.py             # 7-dimension scoring
│   ├── roadmap_builder.py            # 90-day plan generation
│   ├── revenue_calculator.py         # 12-month revenue projection
│   ├── progress_tracker.py           # Monthly tracking
│   └── generate_catalog_doc.py       # Catalog doc generator
│
├── templates/                        # User-facing templates
│   ├── business_plan.md
│   ├── monthly_tracker.md
│   ├── niche_validation.md
│   └── competitor_analysis.md
│
├── examples/                         # Real-world examples
│   ├── example_affiliate.md          # $10k/month affiliate site
│   ├── example_digital_product.md    # $5k/month Notion templates
│   └── example_saas.md               # $4.8k MRR micro-SaaS
│
└── tutorials/                        # Step-by-step tutorials
    ├── 01_getting_started.md
    ├── 02_finding_your_niche.md
    ├── 03_validating_idea.md
    ├── 04_building_MVP.md
    └── 05_scaling.md
```

---

## 🎨 The 50 Ideas At A Glance

| # | Idea | Category | Capital | Passive Score | Realistic Monthly $ |
|---|------|----------|---------|---------------|---------------------|
| 1 | 💸 Affiliate Marketing | digital | $ | 7/10 | $50 - $10,000+ |
| 2 | 📚 Digital Products | digital | $ | 9/10 | $100 - $50,000+ |
| 3 | 🎓 Online Courses | digital | $$ | 7/10 | $500 - $100,000+ |
| 4 | ✍️ Blogging | content | $ | 6/10 | $100 - $20,000+ |
| 5 | 👕 Print-on-Demand | ecommerce | $ | 6/10 | $50 - $10,000+ |
| 6 | 🤖 AI Services | platform | $$ | 5/10 | $200 - $50,000+ |
| 7 | 📈 Dividend Investing | investment | $$$ | 10/10 | $50 - $5,000+ |
| 8 | 🏢 REITs | investment | $$ | 9/10 | $30 - $3,000+ |
| 9 | 💻 Micro-SaaS | platform | $$ | 6/10 | $100 - $50,000+ MRR |
| 10 | 📧 Paid Newsletters | content | $ | 5/10 | $100 - $40,000+ |
| 11 | 🔒 Membership Sites | platform | $$ | 5/10 | $200 - $30,000+ MRR |
| 12 | 🎙️ Podcasts | content | $ | 4/10 | $100 - $20,000+ |
| 13 | 📱 Mobile Apps | platform | $$ | 6/10 | $50 - $30,000+ |
| 14 | 🖼️ Stock Photography | content | $ | 8/10 | $20 - $3,000+ |
| 15 | 🎵 Music Licensing | content | $ | 8/10 | $50 - $5,000+ |
| 16 | 📖 eBooks (KDP) | digital | $ | 8/10 | $30 - $10,000+ |
| 17 | 🎨 Notion Templates | digital | $ | 9/10 | $100 - $15,000+ |
| 18 | 🌐 Niche Websites | content | $ | 7/10 | $100 - $30,000+ |
| 19 | 🛒 E-commerce / Dropshipping | ecommerce | $$ | 4/10 | $500 - $50,000+ |
| 20 | 📺 YouTube (Faceless) | content | $ | 5/10 | $100 - $50,000+ |
| 21 | 💬 Online Communities | platform | $ | 5/10 | $200 - $30,000+ MRR |
| 22 | ✈️ Telegram Channel | content | $ | 5/10 | $100 - $20,000+ |
| 23 | 🎧 Audiobook Narration | content | $ | 8/10 | $50 - $5,000+ |
| 24 | 🧊 3D Models | digital | $ | 9/10 | $50 - $5,000+ |
| 25 | 🎯 Icon/UI Kits | digital | $ | 9/10 | $100 - $10,000+ |
| 26 | 🔧 WordPress Themes | platform | $$ | 6/10 | $200 - $30,000+ |
| 27 | 📸 Lightroom Presets | digital | $ | 9/10 | $50 - $5,000+ |
| 28 | 🎹 Beats (BeatStars) | content | $ | 8/10 | $100 - $10,000+ |
| 29 | 📹 Stock Footage | content | $ | 9/10 | $50 - $5,000+ |
| 30 | 🔤 Fonts | digital | $ | 9/10 | $50 - $5,000+ |
| 31 | 🖍️ Coloring Books (KDP) | digital | $ | 9/10 | $50 - $5,000+ |
| 32 | 🖼️ Wall Art | ecommerce | $ | 8/10 | $50 - $5,000+ |
| 33 | 📦 Subscription Box | ecommerce | $$ | 4/10 | $500 - $30,000+ MRR |
| 34 | 📷 Premium Photography | content | $ | 9/10 | $100 - $5,000+ |
| 35 | 🌍 Domain Flipping | investment | $$ | 7/10 | $100 - $20,000+ |
| 36 | 🔄 Website Flipping | investment | $$$ | 6/10 | $1,000 - $50,000+ |
| 37 | ⛓️ Crypto Staking | investment | $$ | 9/10 | $50 - $5,000+ |
| 38 | 🤝 P2P Lending | investment | $$ | 8/10 | $50 - $3,000+ |
| 39 | 🏦 HYSA / CDs | investment | $ | 10/10 | $10 - $1,000+ |
| 40 | 🥤 Vending Machines | real_estate | $$ | 6/10 | $100 - $3,000+ per unit |
| 41 | 🗃️ Rent Storage | real_estate | $ | 9/10 | $50 - $1,500+ per space |
| 42 | 🚗 Turo Car Rental | real_estate | $$$ | 6/10 | $500 - $3,000+ per car |
| 43 | 💳 ATM Placement | real_estate | $$ | 7/10 | $200 - $1,500+ per ATM |
| 44 | 🖨️ Printables (Etsy) | digital | $ | 9/10 | $100 - $10,000+ |
| 45 | 💾 Code / Plugins | digital | $ | 7/10 | $50 - $5,000+ |
| 46 | 📊 Notion Dashboards | digital | $ | 9/10 | $200 - $15,000+ |
| 47 | 🎨 Canva Templates | digital | $ | 9/10 | $100 - $5,000+ |
| 48 | 📈 Spreadsheets | digital | $ | 9/10 | $100 - $5,000+ |
| 49 | 📜 Patent Licensing | investment | $$$ | 9/10 | $500 - $50,000+ |
| 50 | 📚 Book Royalties | content | $ | 9/10 | $200 - $20,000+ |

📖 **Full catalog with playbooks**: [`docs/IDEAS_CATALOG.md`](docs/IDEAS_CATALOG.md)

---

## 🤖 Using As An AI Skill

This package follows the SKILL.md format used by Claude Code, GLM Code, and similar AI agents.

### Installation

1. Clone this repo to your skills directory:
   ```bash
   cd ~/.claude/skills/  # or your agent's skill directory
   git clone https://github.com/roman-ryzenadvanced/passive-income-skill.git
   ```

2. Restart your AI agent. The skill will be auto-loaded.

3. Ask naturally:
   > "I have $500, 10 hours a week, and writing skills. What passive income ideas fit me?"

The agent will:
- Invoke the skill
- Run the idea generator with your parameters
- Present ranked ideas with explanations
- Offer to build a roadmap or project revenue

### Example Prompts

- "Compare newsletters vs. membership sites for me"
- "What's the 90-day plan for launching a micro-SaaS?"
- "Project 12-month revenue for a paid newsletter with 1,000 subscribers at $10/month"
- "I want passive income but only have 5 hours a week. What should I do?"
- "Score the idea of selling Notion templates on a 1-10 scale"

---

## 💡 Why This Skill Exists

Every other "passive income" resource online falls into one of three buckets:

1. **Hype-fests** — "I made $50k last month working 4 hours a week!" ( Survivorship bias, no methodology, often fake.)
2. **Generic lists** — "Here are 50 passive income ideas." (No scoring, no personalization, no execution plan.)
3. **Single-idea courses** — "$499 to learn how I built my Kindle publishing empire." (Narrow, expensive, often outdated.)

This skill is none of those things. It's:
- **Data-driven** — Real revenue ranges, not aspirational marketing
- **Personalized** — Scored against YOUR situation, not a generic "best idea" list
- **Executable** — 90-day playbooks, not vague advice
- **Free** — MIT licensed, no upsells, no courses to buy
- **Honest** — "Passive" income takes 6-24 months to materialize. We say so.

---

## 📈 Realistic Expectations

If you're hoping to make $10k/month passive in 90 days, this skill will disappoint you. That's not how passive income works.

What this skill WILL do:
- Match you to ideas that fit your actual situation
- Show you realistic revenue ranges based on 2026 market data
- Give you a 90-day execution plan
- Help you track progress over time
- Save you from the most common mistakes

Most builders who use this skill seriously will:
- See first revenue in 2-4 months
- Hit $1k/month in 6-12 months
- Hit $5k/month in 12-24 months (those who stick with it)

This is slower than the hype promises, but it's also real.

---

## 🔧 Customization

### Add Your Own Ideas

Edit `references/ideas_database.json` and add entries to the `ideas` array:

```json
{
  "id": 51,
  "name": "Your New Idea",
  "category": "digital",
  "emoji": "🚀",
  "summary": "Short one-line description.",
  "capital_required": "$",
  "time_to_first_dollar": "weeks",
  "effort_to_maintain": "low",
  "risk_level": "low",
  "scalability": "high",
  "passive_score": 8,
  "realistic_monthly_revenue": "$100 - $5,000+",
  "best_for": ["creators", "experts"],
  "tools": ["Tool1", "Tool2"],
  "playbook": "Step 1 -> Step 2 -> Step 3",
  "common_mistakes": ["Mistake 1", "Mistake 2"]
}
```

Then regenerate the catalog doc:
```bash
python3 scripts/generate_catalog_doc.py
```

### Adjust Scoring Weights

The evaluator uses weighted scoring. To change weights, edit the `weights` dict in `scripts/idea_evaluator.py`:

```python
weights = {
    "passive_score": 0.25,      # Increase for more passive focus
    "capital_efficiency": 0.10,
    "speed_to_revenue": 0.15,
    "scalability": 0.15,
    "risk_adjusted": 0.10,
    "low_maintenance": 0.15,
    "skill_leverage": 0.10,
}
```

---

## 🤝 Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Areas where we especially need help:
- **More case studies** — Real revenue data is the most valuable contribution
- **International tax info** — Currently US-focused; need EU, UK, Canada, Australia
- **New ideas** — Found a passive income idea we missed? Add it!
- **Niche validation data** — Search volume, competition data for specific niches
- **Translations** — Currently English-only

---

## 📜 License

MIT License — see [LICENSE](LICENSE) for details.

You're free to:
- ✅ Use this skill personally or commercially
- ✅ Modify and redistribute
- ✅ Include in your own products
- ✅ Sell derivative works

Just include the original license.

---

## ⭐ Acknowledgments

- **[@ai_logician](https://x.com/ai_logician)** — Original thread that inspired this skill
- **[Indie Hackers community](https://indiehackers.com)** — Source of many case studies and revenue data points
- **[r/passive_income](https://reddit.com/r/passive_income)** — Community-sourced insights
- **Every builder who shared their numbers publicly** — This skill exists because you did

---

## ⚠️ Disclaimer

This skill is for educational purposes only. Nothing in this repository is:
- Financial advice
- Legal advice
- Tax advice
- A guarantee of income

Passive income involves risk. Most ideas require significant upfront work. Consult licensed professionals (CPA, attorney, financial advisor) for your specific situation.

Revenue ranges in the database are based on aggregated public data and are not promises. Individual results vary widely based on effort, market conditions, and luck.

---

## 🌟 Star History

If this skill helped you, please ⭐ star the repo. It helps others discover it.

[![Star History Chart](https://api.star-history.com/svg?repos=roman-ryzenadvanced/passive-income-skill&type=Date)](https://star-history.com/#roman-ryzenadvanced/passive-income-skill&Date)

---

**Built by [Roman | RyzenAdvanced](https://github.com/roman-ryzenadvanced)** · Inspired by [@ai_logician](https://x.com/ai_logician) · MIT License
