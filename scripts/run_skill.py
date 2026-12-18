#!/usr/bin/env python3
"""Python runner and input validator for uxd-table-crud-bulk-actions-ux."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "298",
  "slug": "uxd-table-crud-bulk-actions-ux",
  "title": "Designing Enterprise Tables with Inline Edits, Bulk Actions, and Undo",
  "description": "Designs high-productivity enterprise data tables supporting sorting, column management, inline editing, multi-row bulk actions, keyboard navigation, and safe undo flows.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Row & Column Schema",
      "detail": "Columns, data types (text, currency, status, date, avatar), and typical row volume."
    },
    {
      "field": "CRUD & Bulk Operations",
      "detail": "Supported actions (create, inline edit, drawer edit, bulk status change, export, delete)."
    },
    {
      "field": "Pagination / Virtualization",
      "detail": "Server-side pagination vs. infinite scroll vs. virtualized table."
    },
    {
      "field": "Density & Viewport Needs",
      "detail": "Compact vs. comfortable row density and mobile/tablet fallback requirements."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Structure Columns, Alignment, and Sticky Chrome",
      "actions": [
        "Pin selection checkbox and primary identifier column on the left, and row action menu ('...') on the right when horizontal scrolling is needed.",
        "Use sticky table headers on vertical scroll and clear sort-direction indicators on sortable columns."
      ]
    },
    {
      "stepTitle": "Design Multi-Select & Contextual Bulk Action Bar",
      "actions": [
        "Support header 'Select all on page' (with optional banner to 'Select all N matching items across pages') and Shift+Click range selection.",
        "Display a floating or top contextual bar ('12 selected' + Edit Status, Export, Delete + Clear selection) without shifting page layout."
      ]
    },
    {
      "stepTitle": "Specify Inline Editing & Validation",
      "actions": [
        "Indicate editable cells clearly on hover/focus; commit on Enter/blur and cancel on Escape.",
        "Show inline cell spinner/error state if a save fails, keeping the user's edited value intact for retry."
      ]
    },
    {
      "stepTitle": "Implement Safe Delete & Undo Flows",
      "actions": [
        "For single low-risk deletes or status changes, execute optimistically and show a 5-8s Undo toast.",
        "For bulk deletes (> 1 item) or irreversible actions, require a confirmation modal stating exact item count and consequences."
      ]
    },
    {
      "stepTitle": "Handle Density, Empty/Loading States, and Mobile",
      "actions": [
        "Provide Compact (36-40px row) vs. Default (48-52px row) density options when power users scan large sets.",
        "Define skeleton rows matching column widths and a mobile card-list fallback for narrow viewports."
      ]
    }
  ],
  "rules": [
    "Alignment Rule: Left-align text/IDs/dates (ISO), right-align numbers/currencies/counts, center-align only compact icons/checkboxes.",
    "Bulk Confirmation Threshold: Single reversible action = optimistic + Undo toast; Bulk destructive action (>= 2 items) = explicit confirmation modal with count.",
    "Row Action Hygiene: Keep <= 2 primary inline icon actions + 1 overflow menu ('...') to avoid visual noise."
  ],
  "pitfalls": [
    "Losing row selection when changing sort order or navigating back from a detail drawer.",
    "Center-aligning all columns, creating ragged zig-zag scanning lines.",
    "Using hover-only row action buttons with no keyboard-focus reveal."
  ],
  "checklist": [
    "Table anatomy spec (header, sticky columns, alignment, density presets).",
    "Multi-select & contextual bulk-action bar interaction spec.",
    "Inline edit state machine (Idle -> Editing -> Saving -> Error/Saved) with keyboard shortcuts.",
    "Undo toast and bulk-delete confirmation guardrail spec."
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
