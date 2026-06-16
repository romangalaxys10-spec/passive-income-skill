#!/usr/bin/env python3
"""
Passive Income Skill — Revenue Calculator
==========================================

Projects 12-month revenue under 3 scenarios (conservative, base, aggressive).

Usage:
    python revenue_calculator.py --type newsletter --subscribers 1000 --conversion 5 --price 10
    python revenue_calculator.py --type saas --customers 20 --mrr 50 --churn 5 --growth 10
    python revenue_calculator.py --type content --traffic 10000 --rpm 20 --growth 15
    python revenue_calculator.py --type dividend --capital 50000 --yield 4
"""

import argparse
import json
import sys
from dataclasses import dataclass
from typing import Dict


@dataclass
class Scenario:
    name: str
    growth_multiplier: float  # Multiplier on growth rate
    churn_multiplier: float   # Multiplier on churn rate
    conversion_multiplier: float  # Multiplier on conversion rate


SCENARIOS = [
    Scenario("Conservative", 0.5, 1.3, 0.6),
    Scenario("Base", 1.0, 1.0, 1.0),
    Scenario("Aggressive", 1.5, 0.7, 1.4),
]


def project_subscription_model(
    starting_subscribers: int,
    conversion_rate_pct: float,
    monthly_price: float,
    monthly_churn_pct: float,
    monthly_growth_pct: float,
    months: int = 12,
) -> Dict:
    """Project subscription revenue (newsletters, SaaS, memberships)."""
    results = {}
    for scenario in SCENARIOS:
        subscribers = starting_subscribers
        paid_subs = int(subscribers * (conversion_rate_pct / 100) * scenario.conversion_multiplier)
        growth = monthly_growth_pct * scenario.growth_multiplier
        churn = monthly_churn_pct * scenario.churn_multiplier

        monthly_revenue = []
        cumulative_revenue = 0
        for month in range(1, months + 1):
            # New subscribers
            new_subs = int(subscribers * (growth / 100))
            # Churned subscribers
            churned_subs = int(paid_subs * (churn / 100))
            # Update
            subscribers += new_subs
            paid_subs = max(0, paid_subs + int(new_subs * (conversion_rate_pct / 100) * scenario.conversion_multiplier) - churned_subs)

            revenue = paid_subs * monthly_price
            monthly_revenue.append({
                "month": month,
                "total_subscribers": subscribers,
                "paid_subscribers": paid_subs,
                "revenue": round(revenue, 2),
            })
            cumulative_revenue += revenue

        results[scenario.name] = {
            "monthly": monthly_revenue,
            "month_12_mrr": monthly_revenue[-1]["revenue"] if monthly_revenue else 0,
            "cumulative_revenue": round(cumulative_revenue, 2),
        }

    return results


def project_traffic_model(
    starting_monthly_traffic: int,
    rpm: float,
    monthly_growth_pct: float,
    months: int = 12,
) -> Dict:
    """Project ad/affiliate revenue from traffic (blogs, niche sites, YouTube)."""
    results = {}
    for scenario in SCENARIOS:
        traffic = starting_monthly_traffic
        growth = monthly_growth_pct * scenario.growth_multiplier

        monthly_revenue = []
        cumulative_revenue = 0
        for month in range(1, months + 1):
            revenue = (traffic / 1000) * rpm
            monthly_revenue.append({
                "month": month,
                "traffic": traffic,
                "revenue": round(revenue, 2),
            })
            cumulative_revenue += revenue
            traffic = int(traffic * (1 + growth / 100))

        results[scenario.name] = {
            "monthly": monthly_revenue,
            "month_12_revenue": monthly_revenue[-1]["revenue"] if monthly_revenue else 0,
            "cumulative_revenue": round(cumulative_revenue, 2),
        }

    return results


def project_investment_model(
    capital: float,
    annual_yield_pct: float,
    monthly_contribution: float = 0,
    months: int = 12,
) -> Dict:
    """Project investment income (dividends, REITs, HYSA, crypto staking)."""
    results = {}
    for scenario in SCENARIOS:
        balance = capital
        yield_rate = annual_yield_pct * scenario.conversion_multiplier  # Yield varies too

        monthly_revenue = []
        cumulative_revenue = 0
        monthly_yield = yield_rate / 100 / 12

        for month in range(1, months + 1):
            income = balance * monthly_yield
            monthly_revenue.append({
                "month": month,
                "balance": round(balance, 2),
                "income": round(income, 2),
            })
            cumulative_revenue += income
            # Reinvest + contribute
            balance += income + monthly_contribution

        results[scenario.name] = {
            "monthly": monthly_revenue,
            "month_12_income": monthly_revenue[-1]["income"] if monthly_revenue else 0,
            "cumulative_income": round(cumulative_revenue, 2),
            "final_balance": round(balance, 2),
        }

    return results


def project_sales_model(
    starting_monthly_sales: int,
    avg_price: float,
    monthly_growth_pct: float,
    months: int = 12,
) -> Dict:
    """Project one-off sales (digital products, eBooks, templates)."""
    results = {}
    for scenario in SCENARIOS:
        sales = starting_monthly_sales
        growth = monthly_growth_pct * scenario.growth_multiplier

        monthly_revenue = []
        cumulative_revenue = 0
        for month in range(1, months + 1):
            revenue = sales * avg_price
            monthly_revenue.append({
                "month": month,
                "sales": sales,
                "revenue": round(revenue, 2),
            })
            cumulative_revenue += revenue
            sales = max(1, int(sales * (1 + growth / 100)))

        results[scenario.name] = {
            "monthly": monthly_revenue,
            "month_12_revenue": monthly_revenue[-1]["revenue"] if monthly_revenue else 0,
            "cumulative_revenue": round(cumulative_revenue, 2),
        }

    return results


def print_projection(model_type: str, results: Dict) -> None:
    """Pretty-print the projection."""
    print("\n" + "=" * 70)
    print(f"  12-Month Revenue Projection — {model_type.upper()} Model")
    print("=" * 70 + "\n")

    for scenario_name, data in results.items():
        monthly_key = "month_12_mrr" if "month_12_mrr" in data else \
                      "month_12_revenue" if "month_12_revenue" in data else \
                      "month_12_income"
        cumulative_key = "cumulative_revenue" if "cumulative_revenue" in data else "cumulative_income"

        print(f"  {scenario_name}:")
        print(f"    Month 12 monthly revenue: ${data[monthly_key]:,.2f}")
        print(f"    12-month cumulative:      ${data[cumulative_key]:,.2f}")
        if "final_balance" in data:
            print(f"    Final balance:            ${data['final_balance']:,.2f}")
        print()

    # Print month-by-month for base case
    print("  Month-by-Month (Base Case):")
    print(f"  {'Month':<8}{'Key Metric':<25}{'Revenue':<15}")
    print(f"  {'-' * 8}{'-' * 25}{'-' * 15}")
    base = results["Base"]["monthly"]
    for entry in base:
        metric_key = "paid_subscribers" if "paid_subscribers" in entry else \
                     "traffic" if "traffic" in entry else \
                     "sales" if "sales" in entry else \
                     "balance"
        metric_value = entry.get(metric_key, "—")
        if isinstance(metric_value, (int, float)):
            metric_str = f"{metric_value:,}"
        else:
            metric_str = str(metric_value)
        print(f"  {entry['month']:<8}{metric_str:<25}${entry['revenue' if 'revenue' in entry else 'income']:,.2f}")
    print()


def main():
    parser = argparse.ArgumentParser(description="Project 12-month revenue for an idea.")
    subparsers = parser.add_subparsers(dest="type", help="Revenue model type")

    # Subscription model
    sub_parser = subparsers.add_parser("subscription", help="Newsletters, SaaS, memberships")
    sub_parser.add_argument("--subscribers", type=int, required=True, help="Starting total subscribers")
    sub_parser.add_argument("--conversion", type=float, default=5, help="Free-to-paid conversion %%")
    sub_parser.add_argument("--price", type=float, required=True, help="Monthly price ($)")
    sub_parser.add_argument("--churn", type=float, default=5, help="Monthly churn %")
    sub_parser.add_argument("--growth", type=float, default=10, help="Monthly audience growth %")

    # Traffic model
    traffic_parser = subparsers.add_parser("traffic", help="Blogs, niche sites, YouTube")
    traffic_parser.add_argument("--traffic", type=int, required=True, help="Starting monthly traffic/views")
    traffic_parser.add_argument("--rpm", type=float, required=True, help="Revenue per 1k impressions")
    traffic_parser.add_argument("--growth", type=float, default=15, help="Monthly traffic growth %")

    # Investment model
    inv_parser = subparsers.add_parser("investment", help="Dividends, REITs, HYSA, staking")
    inv_parser.add_argument("--capital", type=float, required=True, help="Starting capital ($)")
    inv_parser.add_argument("--yield-rate", dest="yield_rate", type=float, required=True, help="Annual yield %")
    inv_parser.add_argument("--contribution", type=float, default=0, help="Monthly contribution ($)")

    # Sales model
    sales_parser = subparsers.add_parser("sales", help="Digital products, eBooks, templates")
    sales_parser.add_argument("--sales", type=int, required=True, help="Starting monthly sales")
    sales_parser.add_argument("--price", type=float, required=True, help="Average price ($)")
    sales_parser.add_argument("--growth", type=float, default=10, help="Monthly sales growth %")

    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--months", type=int, default=12, help="Number of months to project")

    args = parser.parse_args()

    if not args.type:
        parser.print_help()
        sys.exit(1)

    if args.type == "subscription":
        results = project_subscription_model(
            args.subscribers, args.conversion, args.price, args.churn, args.growth, args.months
        )
    elif args.type == "traffic":
        results = project_traffic_model(args.traffic, args.rpm, args.growth, args.months)
    elif args.type == "investment":
        results = project_investment_model(args.capital, args.yield_rate, args.contribution, args.months)
    elif args.type == "sales":
        results = project_sales_model(args.sales, args.price, args.growth, args.months)
    else:
        print(f"Unknown model type: {args.type}")
        sys.exit(1)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_projection(args.type, results)


if __name__ == "__main__":
    main()
