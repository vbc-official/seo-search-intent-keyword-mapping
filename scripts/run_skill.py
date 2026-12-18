#!/usr/bin/env python3
"""Python runner and input validator for seo-search-intent-keyword-mapping."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "301",
  "slug": "seo-search-intent-keyword-mapping",
  "title": "Search Intent Classification and One-Page-One-Intent Keyword Mapping",
  "description": "Classifies raw keyword lists by dominant SERP search intent, groups overlapping queries into canonical clusters, and assigns one target page per intent to prevent keyword cannibalization.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Raw Keyword Dataset",
      "detail": "CSV or table of candidate keywords with monthly search volume, keyword difficulty, CPC, and current ranking URLs if any."
    },
    {
      "field": "Business & Product Context",
      "detail": "Core product offering, target buyer personas, pricing model, and revenue-generating conversion pages."
    },
    {
      "field": "Target Market & Language",
      "detail": "Primary country/locale for SERP inspection (for example, US English, UK English) and device bias (desktop vs. mobile)."
    },
    {
      "field": "Existing URL Inventory",
      "detail": "List of live site URLs with primary topics and organic traffic to detect existing overlap or cannibalization."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Normalize and Clean the Keyword Export",
      "actions": [
        "Deduplicate exact and near-exact plurals, punctuation variants, and zero-signal noise queries.",
        "Tag branded queries, competitor brand queries, and out-of-scope terms for separate handling."
      ]
    },
    {
      "stepTitle": "Classify Intent via SERP Pattern Analysis",
      "actions": [
        "Inspect top-ranking page types (guides, listicles, tools, category pages, SaaS landing pages) for head and mid-tail terms.",
        "Assign each keyword a primary intent: Informational (Know), Commercial Investigation (Compare), Transactional (Buy/Use), or Navigational."
      ]
    },
    {
      "stepTitle": "Cluster by SERP URL Overlap",
      "actions": [
        "Group keywords that share 3 or more ranking URLs in the top 10 into a single parent topic cluster.",
        "Select the highest-clarity, highest-value query as the cluster's primary keyword and record remaining terms as secondary modifiers."
      ]
    },
    {
      "stepTitle": "Map Clusters to Canonical Pages",
      "actions": [
        "Assign each cluster to an existing URL (refresh/expand) or a new planned URL with an explicit page template.",
        "Flag any existing URLs competing for the same cluster and specify a consolidation, canonical, or 301 redirect action."
      ]
    },
    {
      "stepTitle": "Score and Sequence Execution Priority",
      "actions": [
        "Score each mapped page on business relevance (1-3), SERP winnability (1-3), and traffic/conversion upside.",
        "Output a prioritized keyword-to-URL mapping matrix sorted by ROI tier and funnel stage."
      ]
    }
  ],
  "rules": [
    "Cluster Rule: Two keywords belong on the same page if they share >= 30% of top-10 SERP URLs and require the same content format.",
    "Priority Score = (Business Relevance * 2) + Winnability + Search Demand Tier.",
    "Never map both a parent category term and its exact synonym onto separate URLs; consolidate into one authoritative page."
  ],
  "pitfalls": [
    "Grouping keywords purely by lexical similarity when the SERP shows completely different user intents (for example, 'CRM definition' vs. 'CRM software').",
    "Chasing high-volume informational head terms that have zero realistic path to product conversion.",
    "Ignoring existing ranking pages and publishing duplicate articles that trigger internal cannibalization."
  ],
  "checklist": [
    "Cleaned keyword-to-URL mapping spreadsheet with primary keyword, secondary keywords, intent tag, and target template.",
    "Cannibalization resolution log listing overlapping URLs and recommended consolidate/redirect actions.",
    "Prioritized content queue segmented by funnel stage (BOFU transactional/comparison first, then MOFU/TOFU).",
    "Verified SERP format match for every Tier-1 target cluster."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
