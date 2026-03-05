#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

FORBIDDEN_PATHS=(
  "src/app"
  "src/features"
  "src/shared"
  "convex"
  ".env"
  ".env.local"
  ".env.production"
  "next.config.ts"
  "package.json"
  "pnpm-lock.yaml"
)

is_allowed_file() {
  local file="$1"
  case "$file" in
    "README.md"|"CONTRIBUTING.md"|"LICENSE"|".gitignore"|"docs/CONTENT_PIPELINE.md"|"src/data/curriculum.json"|"tools/content-pipeline/requirements.txt"|"tools/content-pipeline/scripts/validate_mermaid.py"|"tools/content-pipeline/scripts/fix_broken_diagrams.py"|"tools/content-pipeline/scripts/fix_all_broken_diagrams.py"|"scripts/check-public-boundary.sh"|"scripts/validate_curriculum_json.py"|".github/workflows/curriculum-ci.yml"|".github/pull_request_template.md")
      return 0
      ;;
    *)
      return 1
      ;;
  esac
}

for path in "${FORBIDDEN_PATHS[@]}"; do
  if [[ -e "$REPO_ROOT/$path" ]]; then
    echo "Boundary violation: forbidden path exists: $path" >&2
    exit 1
  fi
done

FILES=()
while IFS= read -r line; do
  [[ -z "$line" ]] && continue
  FILES+=("$line")
done < <(cd "$REPO_ROOT" && find . -type f ! -path './.git/*' | sed 's|^./||' | sort)

for file in "${FILES[@]}"; do
  if ! is_allowed_file "$file"; then
    echo "Boundary violation: non-whitelisted file: $file" >&2
    exit 1
  fi
done

echo "Public boundary check passed."
