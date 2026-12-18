#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="298"
SKILL_SLUG="uxd-table-crud-bulk-actions-ux"
REPO_URL="https://github.com/vbc-official/uxd-table-crud-bulk-actions-ux.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Row & Column Schema" "Columns, data types (text, currency, status, date, avatar), and typical row volume."
  printf '  - %s: %s\n' "CRUD & Bulk Operations" "Supported actions (create, inline edit, drawer edit, bulk status change, export, delete)."
  printf '  - %s: %s\n' "Pagination / Virtualization" "Server-side pagination vs. infinite scroll vs. virtualized table."
  printf '  - %s: %s\n' "Density & Viewport Needs" "Compact vs. comfortable row density and mobile/tablet fallback requirements."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Table anatomy spec (header, sticky columns, alignment, density presets)."
  printf '%s\n' "2. [ ] Multi-select & contextual bulk-action bar interaction spec."
  printf '%s\n' "3. [ ] Inline edit state machine (Idle -> Editing -> Saving -> Error/Saved) with keyboard shortcuts."
  printf '%s\n' "4. [ ] Undo toast and bulk-delete confirmation guardrail spec."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
