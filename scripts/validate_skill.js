#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
