"""Check, filter and display CareerBytes signals.

python tools/signals.py check
python tools/signals.py find --region Ontario --industry Technology --audience "New Graduates"
python tools/signals.py show sample-001
"""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "sample_signals.json"

CATEGORIES = ("AI", "Immigration", "Hiring", "Skills", "Layoffs", "Economy", "Trends")
INDUSTRIES = ("Technology", "Healthcare", "Finance", "Consulting", "Education", "Government")
REGIONS = ("Canada-wide", "Ontario", "Toronto", "BC", "Alberta", "Remote")
AUDIENCES = ("Students", "New Graduates", "Newcomers to Canada", "Early & Mid-Career Professionals",
             "Job Seekers", "Career Transitions")

# The nine parts of a CareerByte: field name -> heading shown to readers
SECTIONS = {
    "signal": "The Signal",
    "who_is_affected": "Who Is Affected",
    "employers_want": "What Employers Are Looking For",
    "what_it_means": "What This Means For You",
    "editors_take": "Editor's Take",
    "key_takeaways": "Key Takeaways",
    "action_plan": "Action Plan",
    "skill_pathway": "Skill Pathway",
    "role_roadmap": "Role Roadmap",
}
LISTS = ("key_takeaways", "action_plan")
LEVELS = ("beginner", "intermediate", "advanced")


def check(signal):
    """Return a list of problems. An empty list means the signal is complete."""
    problems = [f"{f} is missing" for f in ("id", "title", "reviewed_by", *SECTIONS) if not signal.get(f)]
    for field, allowed in (("category", CATEGORIES), ("industry", INDUSTRIES), ("region", REGIONS)):
        if signal.get(field) not in allowed:
            problems.append(f"{field} must be one of: {', '.join(allowed)}")
    audiences = signal.get("audiences") or []
    if not audiences or any(a not in AUDIENCES for a in audiences):
        problems.append(f"audiences must come from: {', '.join(AUDIENCES)}")
    try:
        date.fromisoformat(str(signal.get("published")))
    except ValueError:
        problems.append("published must be a date such as 2026-12-31")
    for field in LISTS:
        if signal.get(field) and not isinstance(signal[field], list):
            problems.append(f"{field} must be a list")
    pathway = signal.get("skill_pathway")
    if pathway and (not isinstance(pathway, dict) or any(not pathway.get(level) for level in LEVELS)):
        problems.append("skill_pathway needs beginner, intermediate and advanced")
    if not signal.get("sources") and not signal.get("fictional"):
        problems.append("a real signal needs at least one source")
    return problems


def find(signals, category=None, industry=None, region=None, audience=None):
    """Filter signals, newest first. A regional search also returns Canada-wide signals."""
    result = [s for s in signals
              if (not category or s["category"] == category)
              and (not industry or s["industry"] == industry)
              and (not region or s["region"] in (region, "Canada-wide"))
              and (not audience or audience in s["audiences"])]
    return sorted(result, key=lambda s: s["published"], reverse=True)


def show(signal):
    """Turn a signal into readable Markdown."""
    lines = [f"# {signal['title']}", "",
             f"{signal['category']} | {signal['industry']} | {signal['region']} | {signal['published']}"]
    if signal.get("fictional"):
        lines += ["", "**Sample only. This signal is fictional.**"]
    for field, heading in SECTIONS.items():
        value = signal[field]
        lines += ["", f"## {heading}"]
        if isinstance(value, dict):
            lines += [f"- **{level.title()}:** {value[level]}" for level in LEVELS]
        elif isinstance(value, list):
            lines += [f"- {item}" for item in value]
        else:
            lines.append(value)
    if signal.get("sources"):
        lines += ["", "## Sources", *[f"- {s}" for s in signal["sources"]]]
    lines += ["", f"Reviewed by: {signal['reviewed_by']}"]
    return "\n".join(lines)


def load(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check")
    search = commands.add_parser("find")
    for name, options in (("category", CATEGORIES), ("industry", INDUSTRIES),
                          ("region", REGIONS), ("audience", AUDIENCES)):
        search.add_argument(f"--{name}", choices=options)
    commands.add_parser("show").add_argument("id")
    args = parser.parse_args()
    signals = load()

    if args.command == "check":
        failed = False
        for s in signals:
            problems = check(s)
            failed = failed or bool(problems)
            print(f"{s.get('id', 'no id')}: {'; '.join(problems) if problems else 'complete'}")
        sys.exit(1 if failed else 0)
    if args.command == "find":
        matches = find(signals, args.category, args.industry, args.region, args.audience)
        print("\n".join(f"{s['id']}  {s['published']}  {s['title']}" for s in matches) or "No matching signals.")
    if args.command == "show":
        match = next((s for s in signals if s["id"] == args.id), None)
        print(show(match) if match else f"No signal with the id {args.id}.")


if __name__ == "__main__":
    main()
