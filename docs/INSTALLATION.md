# Installation

The Passive Income Skill is a self-contained package of markdown docs, JSON data, and Python scripts. There's no `pip install` — you just clone the repo and use the tools directly.

## Prerequisites

- **Python 3.8+** (for the helper scripts)
- **Git** (to clone the repo)
- A markdown viewer or text editor (for the docs)
- Optional: A JSON viewer (VS Code, jq) for inspecting the ideas database

Check Python:

```bash
python3 --version
# Python 3.8.10 or higher is fine
```

## Install

### Option 1: Clone from GitHub

```bash
git clone https://github.com/roman-ryzenadvanced/passive-income-skill.git
cd passive-income-skill
```

### Option 2: Download ZIP

1. Go to https://github.com/roman-ryzenadvanced/passive-income-skill
2. Click the green "Code" button → "Download ZIP"
3. Unzip and `cd` into the directory

### Option 3: Use as a Claude/GLM Skill

If you're using Claude Code, GLM Code, or any AI agent that supports the SKILL.md format:

1. Clone or download the repo
2. Place the `passive-income-skill` folder in your skills directory (typically `~/.claude/skills/` or similar)
3. The skill will be automatically loaded next time you start a conversation

Refer to your agent's documentation for skill installation details.

## Verify

Run the idea generator to confirm everything works:

```bash
python3 scripts/idea_generator.py --capital 1000 --time 10 --skills "writing" --top 3
```

You should see a ranked shortlist of 3 ideas.

Run the evaluator to confirm the database loads:

```bash
python3 scripts/idea_evaluator.py --list
```

You should see all 50 ideas listed.

## Troubleshooting

### "Database not found"

Make sure you're running the script from inside the `passive-income-skill` directory, or use absolute paths:

```bash
python3 /path/to/passive-income-skill/scripts/idea_generator.py --capital 1000 --time 10
```

### "Permission denied"

Make the scripts executable:

```bash
chmod +x scripts/*.py
```

### Python version issues

The scripts use only Python standard library (no pip packages required). If you're on Python 3.7 or earlier, you may need to update `from __future__ import annotations` imports or other small fixes.

## Uninstall

Just delete the directory:

```bash
rm -rf passive-income-skill
```

The skill leaves no traces outside its own folder (no system installs, no hidden config files).
