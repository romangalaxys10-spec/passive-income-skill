# Contributing to Passive Income Skill

First off, **thank you** for considering a contribution. This skill exists to help people build real wealth, and every contribution makes it better.

## 📋 Ways to Contribute

### 1. Report Bugs & Issues

Found a bug in a script? Incorrect data in the catalog? Outdated pricing? Please [open an issue](https://github.com/roman-ryzenadvanced/passive-income-skill/issues/new).

Include:
- What you expected
- What actually happened
- Your Python version and OS
- Steps to reproduce

### 2. Suggest New Ideas

Know a passive income idea we missed? Add it to the database!

Edit `references/ideas_database.json` and add a new entry with all required fields. Then run:

```bash
python3 scripts/generate_catalog_doc.py
```

To regenerate the catalog doc.

Submit a PR with both the JSON change and the regenerated catalog.

### 3. Add Case Studies

Real revenue data is the most valuable contribution. If you've built a passive income stream and want to share your numbers:

1. Open an issue with the title "Case study: [your idea]"
2. Include:
   - Idea name (from catalog)
   - Starting capital
   - Months to first revenue
   - Current monthly revenue
   - Hours per week invested
   - What worked
   - What didn't
   - Lessons learned

We'll anonymize if needed and add to `docs/CASE_STUDIES.md`.

### 4. Improve Documentation

Found a typo? Section confusing? Explanation could be better? PRs welcome on any doc file.

### 5. Add International Tax Info

Currently the tax guide is US-focused. We need:
- EU VAT rules
- UK self-employment tax
- Canada GST/HST
- Australia GST
- Other jurisdictions

If you're a CPA or tax professional in a non-US jurisdiction, your contribution would be hugely valuable.

### 6. Translate

Want to translate the skill to Spanish, French, German, Mandarin, or another language? Open an issue first to coordinate.

### 7. Build Tools

Have an idea for a new script that would help builders? Open an issue to discuss, then PR.

Some ideas:
- Niche validation script (automate the niche_validation.md template)
- A/B test calculator
- Cohort analysis tool
- Affiliate link tracker

## 🛠️ Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR-USERNAME/passive-income-skill.git
cd passive-income-skill

# Set up upstream
git remote add upstream https://github.com/roman-ryzenadvanced/passive-income-skill.git

# Create a branch
git checkout -b feature/your-feature-name

# Make your changes...

# Test your changes
python3 scripts/idea_generator.py --capital 1000 --time 10 --skills "writing" --top 5
python3 scripts/idea_evaluator.py --list
python3 scripts/idea_evaluator.py --idea "Digital Products"

# Commit
git add .
git commit -m "feat: add new idea 'AI prompt packs' to digital category"

# Push
git push origin feature/your-feature-name

# Open PR
```

## 📏 Coding Standards

### Python Scripts

- **Python 3.8+** compatible (no f-strings = controversial, but they're fine in 3.8+)
- **Standard library only** — no pip dependencies. The skill should work without `pip install` anything.
- **Type hints** preferred for function signatures
- **Docstrings** for all public functions
- **ArgumentParser** with `--help` text for all CLI args
- **JSON output** option (`--json` flag) for all scripts that produce data
- **Color/output formatting** is fine but keep it readable in plain terminals

### Markdown Docs

- **Line length**: No hard limit, but try to keep paragraphs reasonable
- **Headings**: Use sentence case for H1, Title Case for H2+
- **Tables**: Include a header row and separator
- **Code blocks**: Always specify language for syntax highlighting
- **Links**: Use relative paths for internal links, full URLs for external

### JSON Data

- **2-space indentation**
- **Trailing newlines** at end of file
- **Alphabetical order** for object keys where it makes sense
- **Validation**: Ensure all required fields are present

## 🧪 Testing Your Changes

There's no formal test suite yet. Manually test:

```bash
# Verify all scripts still work
python3 scripts/idea_generator.py --capital 1000 --time 10 --skills "writing" --top 5
python3 scripts/idea_evaluator.py --list
python3 scripts/idea_evaluator.py --idea "Digital Products"
python3 scripts/idea_evaluator.py --idea "Micro-SaaS" --compare "AI Services"
python3 scripts/roadmap_builder.py --idea "Paid Newsletters"
python3 scripts/revenue_calculator.py subscription --subscribers 1000 --conversion 5 --price 10 --churn 5 --growth 10
python3 scripts/revenue_calculator.py investment --capital 50000 --yield-rate 4
python3 scripts/progress_tracker.py --init
python3 scripts/progress_tracker.py --add-stream --name "Test" --category digital --target 1000
python3 scripts/progress_tracker.py --log --stream "Test" --month 2026-06 --revenue 100 --hours 10
python3 scripts/progress_tracker.py --report
rm tracker_data.json  # Clean up

# Verify JSON is valid
python3 -c "import json; json.load(open('references/ideas_database.json'))"

# Verify catalog regenerates cleanly
python3 scripts/generate_catalog_doc.py
```

## 📝 Commit Message Convention

We follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation only
- `style:` Formatting, no code change
- `refactor:` Code change that neither fixes a bug nor adds a feature
- `perf:` Performance improvement
- `test:` Adding tests
- `chore:` Build process, auxiliary tools, etc.

Examples:
```
feat: add 'AI prompt packs' as idea #51 in digital category
fix: correct revenue calculator formula for investment compounding
docs: add case study for $8k/month newsletter
fix: typo in EVALUATION_FRAMEWORK.md
chore: regenerate catalog after database update
```

## 🚦 Pull Request Process

1. **Open an issue first** for major changes (new ideas, new scripts, structural changes)
2. **Fork the repo** and create your branch from `main`
3. **Make your changes** following the coding standards above
4. **Test your changes** using the manual tests above
5. **Update documentation** if needed (CHANGELOG.md, README.md, etc.)
6. **Submit PR** with:
   - Clear title following conventional commits
   - Description of what changed and why
   - Link to related issue if applicable
   - Screenshots/output if relevant

PRs will be reviewed within 7 days.

## 🎯 Priority Areas

If you're not sure where to start, these are high-priority needs:

### High Priority
- **More case studies** — Real revenue data is gold
- **International tax info** — Currently US-focused
- **Niche validation data** — Search volume, competition metrics for specific niches
- **Mobile app ideas expansion** — Currently underrepresented

### Medium Priority
- **Additional AI service ideas** — AI wrapper market moves fast
- **Crypto staking options** — Update yields and protocols
- **Translation** — Spanish, French first
- **Video tutorials** — Walkthroughs of each script

### Lower Priority
- **Web UI** — Currently CLI-only
- **Mobile app** — For tracking on the go
- **Integration with Notion / Obsidian**

## ❓ Questions?

Open an issue with the `question` label, or reach out via [GitHub Discussions](https://github.com/roman-ryzenadvanced/passive-income-skill/discussions) if enabled.

## 📜 Code of Conduct

Be kind. Be helpful. Be honest. No spam, no self-promotion of paid products, no shilling.

This is a free, MIT-licensed project. Contributions should align with that spirit — sharing knowledge freely to help others build real wealth.

## 🙏 Recognition

All contributors will be acknowledged in:
- The README acknowledgments section
- The CHANGELOG for the release their contribution ships in
- Our hearts ❤️

Thank you for making this skill better.
