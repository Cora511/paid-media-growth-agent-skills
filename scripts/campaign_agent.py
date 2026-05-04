#!/usr/bin/env python3
"""Safe helper CLI for paid media planning and analysis.

This script never calls ad platform APIs and never spends money. It creates
brief templates, campaign plans, naming conventions, and CSV-based diagnostics.
"""

from __future__ import annotations

import argparse
import csv
import json
from datetime import date
from pathlib import Path
from statistics import mean


DEFAULT_BRIEF = {
    "brand": "Demo Brand",
    "product": "Example product",
    "region": "US",
    "language": "en",
    "price": 49.0,
    "gross_margin": 0.6,
    "target_customer": "People who need a practical solution for a clear pain point.",
    "pain_points": ["Current alternatives are expensive", "The problem wastes time"],
    "offer": "15% off first order",
    "goal": "purchase",
    "target_cpa": 18.0,
    "daily_budget": 100.0,
    "test_days": 7,
    "platforms": ["tiktok", "meta", "google", "pinterest"],
    "assets_available": ["short_video", "product_images", "landing_page"],
    "tracking": ["pixel", "utm"],
}


PLATFORM_ROLES = {
    "douyin": "short video discovery, ecommerce/live/local conversion",
    "xhs": "seeding, search capture, trust building, product decision",
    "tiktok": "short video discovery, creator-style creative testing, ecommerce/app/lead",
    "google": "high-intent search, shopping, YouTube, remarketing",
    "meta": "broad conversion, Instagram/Facebook discovery, retargeting",
    "facebook": "Meta placement for social discovery and conversion",
    "instagram": "Meta placement for visual discovery and conversion",
    "pinterest": "visual inspiration, planning intent, lifestyle shopping",
}


def money(value: float) -> str:
    return f"{value:,.2f}"


def command_brief_template(args: argparse.Namespace) -> None:
    output = Path(args.output)
    output.write_text(json.dumps(DEFAULT_BRIEF, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote brief template: {output}")


def load_brief(path: str) -> dict:
    with Path(path).open("r", encoding="utf-8") as fh:
        return json.load(fh)


def command_plan(args: argparse.Namespace) -> None:
    brief = load_brief(args.brief)
    platforms = [p.lower() for p in brief.get("platforms", [])]
    daily_budget = float(brief.get("daily_budget", 0))
    target_cpa = float(brief.get("target_cpa", 0))
    test_days = int(brief.get("test_days", 7))
    total_budget = daily_budget * test_days

    rows = []
    primary_share = 0.7 if len(platforms) <= 3 else 0.6
    testing_share = 0.3 if len(platforms) <= 3 else 0.4
    for index, platform in enumerate(platforms):
        if index == 0:
            share = primary_share
        else:
            share = testing_share / max(len(platforms) - 1, 1)
        rows.append(
            {
                "platform": platform,
                "role": PLATFORM_ROLES.get(platform, "paid media test channel"),
                "daily_budget": round(daily_budget * share, 2),
                "test_budget": round(total_budget * share, 2),
                "objective": brief.get("goal", "conversion"),
            }
        )

    print(f"# Media Plan - {brief.get('brand', 'Brand')} - {date.today().isoformat()}")
    print()
    print("## Business Assumptions")
    print(f"- Product: {brief.get('product')}")
    print(f"- Region/language: {brief.get('region')} / {brief.get('language')}")
    print(f"- Offer: {brief.get('offer')}")
    print(f"- Target customer: {brief.get('target_customer')}")
    print(f"- Target CPA: {money(target_cpa)}")
    print(f"- Test budget: {money(total_budget)} across {test_days} days")
    print()
    print("## Platform Split")
    print("| Platform | Role | Daily Budget | Test Budget | Objective |")
    print("|---|---|---:|---:|---|")
    for row in rows:
        print(
            f"| {row['platform']} | {row['role']} | {money(row['daily_budget'])} | "
            f"{money(row['test_budget'])} | {row['objective']} |"
        )
    print()
    print("## Creative Test Matrix")
    print("| Angle | Hook | Format | KPI |")
    print("|---|---|---|---|")
    print("| Pain point | Tired of the old way to solve this problem? | short video/image | CTR, CPA |")
    print("| Proof | Here is what changed after using the product | UGC video | CVR, CPA |")
    print("| Comparison | Before you buy another option, check this | carousel/video | CTR, ROAS |")
    print("| Offer | First order deal with a clear deadline | image/video | CPA, ROAS |")
    print()
    print("## Stop-loss Rules")
    print(f"- Review if spend exceeds {money(target_cpa * 1.5)} without one conversion.")
    print(f"- Pause or rebuild if spend exceeds {money(target_cpa * 2)} without strong leading signals.")
    print("- Do not scale until tracking is verified and at least one creative has stable signal.")


def parse_float(row: dict, key: str) -> float:
    raw = row.get(key, "")
    if raw is None or raw == "":
        return 0.0
    return float(str(raw).replace(",", "").replace("$", "").strip())


def command_analyze(args: argparse.Namespace) -> None:
    path = Path(args.metrics)
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    if not rows:
        print("No rows found.")
        return

    normalized = []
    for row in rows:
        spend = parse_float(row, "spend")
        impressions = parse_float(row, "impressions")
        clicks = parse_float(row, "clicks")
        conversions = parse_float(row, "conversions")
        revenue = parse_float(row, "revenue")
        ctr = clicks / impressions if impressions else 0.0
        cpc = spend / clicks if clicks else 0.0
        cpa = spend / conversions if conversions else 0.0
        roas = revenue / spend if spend else 0.0
        normalized.append({**row, "ctr": ctr, "cpc": cpc, "cpa": cpa, "roas": roas})

    target_cpa = float(args.target_cpa) if args.target_cpa else None
    print(f"# Optimization Analysis - {path.name}")
    print()
    print(f"- Rows: {len(normalized)}")
    print(f"- Total spend: {money(sum(parse_float(r, 'spend') for r in normalized))}")
    print(f"- Average CTR: {mean(r['ctr'] for r in normalized) * 100:.2f}%")
    print()
    print("| Object | Spend | CTR | CPC | Conversions | CPA | ROAS | Recommendation |")
    print("|---|---:|---:|---:|---:|---:|---:|---|")
    for row in normalized:
        name = row.get("ad") or row.get("ad_set") or row.get("campaign") or row.get("platform") or "row"
        spend = parse_float(row, "spend")
        clicks = parse_float(row, "clicks")
        conversions = parse_float(row, "conversions")
        recommendation = diagnose(row, target_cpa)
        print(
            f"| {name} | {money(spend)} | {row['ctr'] * 100:.2f}% | {money(row['cpc'])} | "
            f"{conversions:.0f} | {money(row['cpa']) if conversions else '-'} | "
            f"{row['roas']:.2f} | {recommendation} |"
        )


def diagnose(row: dict, target_cpa: float | None) -> str:
    spend = parse_float(row, "spend")
    impressions = parse_float(row, "impressions")
    clicks = parse_float(row, "clicks")
    conversions = parse_float(row, "conversions")
    ctr = row["ctr"]
    cpa = row["cpa"]

    if impressions < 1000 and spend > 0:
        return "Low delivery: check bid, budget, audience size, review status."
    if impressions >= 1000 and ctr < 0.008:
        return "Low CTR: rebuild hook, first frame, offer, or audience match."
    if clicks >= 50 and conversions == 0:
        return "Clicks but no conversion: inspect landing page, offer, tracking, checkout."
    if target_cpa and conversions > 0 and cpa > target_cpa * 1.3:
        return "CPA above target: reduce spend or test new creative/audience/landing page."
    if target_cpa and conversions > 0 and cpa <= target_cpa:
        return "CPA on target: consider controlled budget increase and more creative variants."
    if spend == 0:
        return "No spend: verify status, schedule, bid, budget, billing, approval."
    return "Keep collecting data; avoid changing too many variables at once."


def command_naming(args: argparse.Namespace) -> None:
    today = date.today().strftime("%Y%m%d")
    parts = [
        args.platform.upper(),
        args.region.upper(),
        args.objective.upper(),
        args.funnel.upper(),
        args.audience.upper(),
        args.angle.upper(),
        today,
        args.owner.upper(),
    ]
    print("_".join(parts))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Safe paid media planning helper")
    sub = parser.add_subparsers(dest="command", required=True)

    brief = sub.add_parser("brief-template", help="Write a campaign brief JSON template")
    brief.add_argument("--output", default="campaign_brief.json")
    brief.set_defaults(func=command_brief_template)

    plan = sub.add_parser("plan", help="Generate a media plan from a JSON brief")
    plan.add_argument("--brief", required=True)
    plan.set_defaults(func=command_plan)

    analyze = sub.add_parser("analyze", help="Analyze a CSV metrics export")
    analyze.add_argument("--metrics", required=True)
    analyze.add_argument("--target-cpa", type=float)
    analyze.set_defaults(func=command_analyze)

    naming = sub.add_parser("naming", help="Generate a parseable campaign name")
    naming.add_argument("--platform", required=True)
    naming.add_argument("--brand", default="brand")
    naming.add_argument("--region", default="US")
    naming.add_argument("--objective", default="sales")
    naming.add_argument("--funnel", default="cold")
    naming.add_argument("--audience", default="broad")
    naming.add_argument("--angle", default="problem-solution")
    naming.add_argument("--owner", default="pzm")
    naming.set_defaults(func=command_naming)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
