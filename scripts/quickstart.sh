#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="301"
SKILL_SLUG="seo-search-intent-keyword-mapping"
REPO_URL="https://github.com/vbc-official/seo-search-intent-keyword-mapping.git"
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
  printf '  - %s: %s\n' "Raw Keyword Dataset" "CSV or table of candidate keywords with monthly search volume, keyword difficulty, CPC, and current ranking URLs if any."
  printf '  - %s: %s\n' "Business & Product Context" "Core product offering, target buyer personas, pricing model, and revenue-generating conversion pages."
  printf '  - %s: %s\n' "Target Market & Language" "Primary country/locale for SERP inspection (for example, US English, UK English) and device bias (desktop vs. mobile)."
  printf '  - %s: %s\n' "Existing URL Inventory" "List of live site URLs with primary topics and organic traffic to detect existing overlap or cannibalization."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Cleaned keyword-to-URL mapping spreadsheet with primary keyword, secondary keywords, intent tag, and target template."
  printf '%s\n' "2. [ ] Cannibalization resolution log listing overlapping URLs and recommended consolidate/redirect actions."
  printf '%s\n' "3. [ ] Prioritized content queue segmented by funnel stage (BOFU transactional/comparison first, then MOFU/TOFU)."
  printf '%s\n' "4. [ ] Verified SERP format match for every Tier-1 target cluster."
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
