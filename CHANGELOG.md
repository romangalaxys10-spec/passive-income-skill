# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-06-16

### Added

- **Initial release** of the Passive Income Skill
- 50-idea machine-readable database (`references/ideas_database.json`) with 7-dimension scoring for each idea
- 5 standalone Python scripts:
  - `idea_generator.py` — Personalized idea matching based on user profile
  - `idea_evaluator.py` — 7-dimension scoring and side-by-side comparison
  - `roadmap_builder.py` — 90-day execution plan generation
  - `revenue_calculator.py` — 12-month revenue projection (4 models: subscription, traffic, investment, sales)
  - `progress_tracker.py` — Monthly tracking and reporting
- Comprehensive documentation suite:
  - `SKILL.md` — Main skill file for AI agents
  - `README.md` — Premium public-facing README
  - `docs/IDEAS_CATALOG.md` — Full 50-idea catalog with playbooks
  - `docs/EVALUATION_FRAMEWORK.md` — How to score and compare ideas
  - `docs/EXECUTION_PLAYBOOKS.md` — 90-day plans per category
  - `docs/CASE_STUDIES.md` — 5 real-world revenue examples
  - `docs/INSTALLATION.md` and `docs/USAGE.md`
  - `docs/FAQ.md` — 30+ common questions answered
- Reference materials:
  - `references/evaluation_matrix.md` — Detailed scoring rubric
  - `references/niche_markets.md` — Curated profitable niches per category
  - `references/tax_legal_considerations.md` — Tax and legal guide (US-focused with international notes)
  - `references/tools_resources.md` — Every recommended tool, organized by category
- User-facing templates:
  - `templates/business_plan.md`
  - `templates/monthly_tracker.md`
  - `templates/niche_validation.md`
  - `templates/competitor_analysis.md`
- Real-world examples:
  - `examples/example_affiliate.md` — $10k/month affiliate site in 12 months
  - `examples/example_digital_product.md` — $5k/month Notion templates in 8 months
  - `examples/example_saas.md` — $4.8k MRR micro-SaaS in 14 months
- Step-by-step tutorials:
  - `tutorials/01_getting_started.md` — First session walkthrough
  - `tutorials/02_finding_your_niche.md` — 3-level niche-down method
  - `tutorials/03_validating_idea.md` — 4-level validation framework
  - `tutorials/04_building_MVP.md` — Minimum Viable Product construction
  - `tutorials/05_scaling.md` — Path from $1k to $5k/month

### Inspired By

- [@ai_logician's thread on "50 Passive Income Ideas"](https://x.com/ai_logician/status/2066738679247454532) — Original inspiration
- Significantly expanded with deep research, real revenue data, multi-dimensional scoring, and executable playbooks

### Categories Covered

- **Digital Products** (11 ideas) — eBooks, templates, courses, presets, fonts, etc.
- **Content Assets** (10 ideas) — Blogs, YouTube, podcasts, photography, music, etc.
- **Platform / SaaS** (5 ideas) — Micro-SaaS, AI wrappers, memberships, mobile apps, etc.
- **E-commerce / POD** (4 ideas) — Print-on-demand, dropshipping, subscription boxes, etc.
- **Investment Income** (7 ideas) — Dividends, REITs, HYSA, crypto staking, P2P lending, etc.
- **Real-World Assets** (4 ideas) — Vending, Turo, ATMs, storage rentals

### Documentation Stats

- ~30,000 words of original content
- 50 ideas with full scoring data
- 5 detailed case studies
- 30+ FAQ entries
- 4 user-facing templates
- 5 step-by-step tutorials

### Technical

- Python 3.8+ (standard library only, no pip dependencies)
- MIT licensed
- Works with Claude Code, GLM Code, and any agent supporting SKILL.md format

## [Unreleased]

### Planned

- International tax sections (EU, UK, Canada, Australia)
- More case studies from diverse builders
- Niche validation data (search volume, competition metrics)
- Additional ideas based on community submissions
- Translations (Spanish, French, German, Mandarin)
- Web UI for non-technical users
- Integration with Notion / Obsidian for direct installation
