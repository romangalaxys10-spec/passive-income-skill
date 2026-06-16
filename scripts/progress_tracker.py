#!/usr/bin/env python3
"""
Passive Income Skill — Progress Tracker
========================================

Tracks monthly metrics across multiple income streams.

Usage:
    python progress_tracker.py --init
    python progress_tracker.py --add-stream "Affiliate Marketing" --category digital
    python progress_tracker.py --log --stream "Affiliate Marketing" --month 2026-06 --revenue 250 --hours 10
    python progress_tracker.py --report
    python progress_tracker.py --report --json
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


TRACKER_PATH = Path(__file__).parent.parent / "tracker_data.json"


def init_tracker() -> None:
    """Initialize a new tracker file."""
    if TRACKER_PATH.exists():
        print(f"Tracker already exists at {TRACKER_PATH}")
        if input("Overwrite? (y/N): ").lower() != "y":
            return
    data = {"streams": [], "logs": [], "created_at": datetime.now().isoformat()}
    TRACKER_PATH.write_text(json.dumps(data, indent=2))
    print(f"✓ Initialized tracker at {TRACKER_PATH}")


def add_stream(name: str, category: str, target_monthly: float = 0) -> None:
    """Add a new income stream to track."""
    data = _load()
    stream = {
        "id": len(data["streams"]) + 1,
        "name": name,
        "category": category,
        "target_monthly": target_monthly,
        "created_at": datetime.now().isoformat(),
    }
    data["streams"].append(stream)
    _save(data)
    print(f"✓ Added stream: {name} (category: {category}, target: ${target_monthly}/month)")


def log_entry(stream_name: str, month: str, revenue: float, hours: float = 0, notes: str = "") -> None:
    """Log a monthly entry for a stream."""
    data = _load()
    stream = _find_stream(data, stream_name)
    if not stream:
        print(f"Stream not found: {stream_name}")
        sys.exit(1)

    # Check for existing entry for this month
    existing = None
    for log in data["logs"]:
        if log["stream_id"] == stream["id"] and log["month"] == month:
            existing = log
            break

    entry = {
        "stream_id": stream["id"],
        "stream_name": stream["name"],
        "month": month,
        "revenue": revenue,
        "hours": hours,
        "notes": notes,
        "logged_at": datetime.now().isoformat(),
    }

    if existing:
        data["logs"] = [entry if log is existing else log for log in data["logs"]]
        print(f"✓ Updated entry for {stream_name} ({month}): ${revenue}")
    else:
        data["logs"].append(entry)
        print(f"✓ Logged entry for {stream_name} ({month}): ${revenue}")

    _save(data)


def generate_report(as_json: bool = False) -> None:
    """Generate a progress report."""
    data = _load()
    if not data["streams"]:
        print("No streams yet. Run --add-stream first.")
        return

    # Group logs by stream
    by_stream: Dict[str, List] = {}
    for log in data["logs"]:
        name = log["stream_name"]
        if name not in by_stream:
            by_stream[name] = []
        by_stream[name].append(log)

    # Sort each stream's logs by month
    for name in by_stream:
        by_stream[name].sort(key=lambda x: x["month"])

    report = {
        "generated_at": datetime.now().isoformat(),
        "total_streams": len(data["streams"]),
        "streams": [],
        "totals": {
            "total_revenue": 0,
            "total_hours": 0,
            "active_streams": 0,
        },
    }

    for stream in data["streams"]:
        logs = by_stream.get(stream["name"], [])
        total_rev = sum(log["revenue"] for log in logs)
        total_hours = sum(log["hours"] for log in logs)
        latest_rev = logs[-1]["revenue"] if logs else 0
        target_progress = (latest_rev / stream["target_monthly"] * 100) if stream["target_monthly"] > 0 else None

        # Calculate trend (last 3 months)
        recent = logs[-3:] if len(logs) >= 3 else logs
        if len(recent) >= 2:
            trend = ((recent[-1]["revenue"] - recent[0]["revenue"]) / max(recent[0]["revenue"], 1)) * 100
        else:
            trend = 0

        # Hourly rate
        hourly_rate = total_rev / total_hours if total_hours > 0 else 0

        stream_report = {
            "name": stream["name"],
            "category": stream["category"],
            "target_monthly": stream["target_monthly"],
            "total_revenue": round(total_rev, 2),
            "total_hours": total_hours,
            "latest_month_revenue": latest_rev,
            "latest_month": logs[-1]["month"] if logs else None,
            "trend_last_3_months_pct": round(trend, 1),
            "hourly_rate": round(hourly_rate, 2),
            "target_progress_pct": round(target_progress, 1) if target_progress is not None else None,
            "entries_logged": len(logs),
        }
        report["streams"].append(stream_report)

        report["totals"]["total_revenue"] += total_rev
        report["totals"]["total_hours"] += total_hours
        if logs:
            report["totals"]["active_streams"] += 1

    report["totals"]["total_revenue"] = round(report["totals"]["total_revenue"], 2)
    report["totals"]["overall_hourly_rate"] = round(
        report["totals"]["total_revenue"] / report["totals"]["total_hours"], 2
    ) if report["totals"]["total_hours"] > 0 else 0

    if as_json:
        print(json.dumps(report, indent=2))
        return

    _print_report(report)


def _print_report(report: Dict) -> None:
    """Pretty-print the report."""
    print("\n" + "=" * 70)
    print(f"  Passive Income Progress Report")
    print(f"  Generated: {report['generated_at'][:19]}")
    print("=" * 70 + "\n")

    totals = report["totals"]
    print(f"  Total revenue logged:    ${totals['total_revenue']:,.2f}")
    print(f"  Total hours invested:    {totals['total_hours']:,}")
    print(f"  Overall hourly rate:     ${totals['overall_hourly_rate']:,.2f}/hr")
    print(f"  Active streams:          {totals['active_streams']} / {report['total_streams']}")
    print()

    print("  Per-Stream Breakdown:")
    print(f"  {'Stream':<28}{'Latest $':<12}{'Trend':<10}{'Target %':<10}{'Hourly $':<12}")
    print(f"  {'-' * 28}{'-' * 12}{'-' * 10}{'-' * 10}{'-' * 12}")

    for stream in report["streams"]:
        name = stream["name"][:26]
        latest = f"${stream['latest_month_revenue']:,.0f}" if stream["latest_month_revenue"] else "—"
        trend = f"{stream['trend_last_3_months_pct']:+.1f}%"
        target = f"{stream['target_progress_pct']:.0f}%" if stream["target_progress_pct"] is not None else "—"
        hourly = f"${stream['hourly_rate']:,.0f}" if stream["hourly_rate"] > 0 else "—"

        print(f"  {name:<28}{latest:<12}{trend:<10}{target:<10}{hourly:<12}")
    print()

    # Insights
    print("  Insights:")
    sorted_streams = sorted(report["streams"], key=lambda x: x["total_revenue"], reverse=True)
    if sorted_streams and sorted_streams[0]["total_revenue"] > 0:
        print(f"  • Top earner: {sorted_streams[0]['name']} (${sorted_streams[0]['total_revenue']:,.2f} total)")
    stagnant = [s for s in report["streams"] if s["trend_last_3_months_pct"] < -10]
    if stagnant:
        print(f"  • ⚠️  Declining: {', '.join(s['name'] for s in stagnant)}")
    growing = [s for s in report["streams"] if s["trend_last_3_months_pct"] > 20]
    if growing:
        print(f"  • 🚀 Growing fast: {', '.join(s['name'] for s in growing)}")
    print()


def _load() -> Dict:
    if not TRACKER_PATH.exists():
        print(f"Tracker not initialized. Run --init first.")
        sys.exit(1)
    return json.loads(TRACKER_PATH.read_text())


def _save(data: Dict) -> None:
    TRACKER_PATH.write_text(json.dumps(data, indent=2))


def _find_stream(data: Dict, name: str) -> Optional[Dict]:
    for stream in data["streams"]:
        if stream["name"].lower() == name.lower():
            return stream
    return None


def main():
    parser = argparse.ArgumentParser(description="Track passive income progress.")
    parser.add_argument("--init", action="store_true", help="Initialize a new tracker")
    parser.add_argument("--add-stream", action="store_true", help="Add a new income stream")
    parser.add_argument("--log", action="store_true", help="Log a monthly entry")
    parser.add_argument("--report", action="store_true", help="Generate progress report")

    # Add-stream args
    parser.add_argument("--name", type=str, help="Stream name (for --add-stream)")
    parser.add_argument("--category", type=str, default="digital", help="Stream category")
    parser.add_argument("--target", type=float, default=0, help="Target monthly revenue ($)")

    # Log args
    parser.add_argument("--stream", type=str, help="Stream name (for --log)")
    parser.add_argument("--month", type=str, help="Month (YYYY-MM)")
    parser.add_argument("--revenue", type=float, help="Revenue ($)")
    parser.add_argument("--hours", type=float, default=0, help="Hours invested")
    parser.add_argument("--notes", type=str, default="", help="Notes")

    parser.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    if args.init:
        init_tracker()
        return

    if args.add_stream:
        if not args.name:
            parser.error("--name is required for --add-stream")
        add_stream(args.name, args.category, args.target)
        return

    if args.log:
        if not args.stream or not args.month or args.revenue is None:
            parser.error("--stream, --month, and --revenue are required for --log")
        log_entry(args.stream, args.month, args.revenue, args.hours, args.notes)
        return

    if args.report:
        generate_report(as_json=args.json)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
