# Content Pipeline (Public Curriculum)

This public repository stores curriculum source content and curriculum maintenance scripts.

## Source of Truth

- `src/data/curriculum.json`

## Included Scripts

- `tools/content-pipeline/scripts/validate_mermaid.py`
- `tools/content-pipeline/scripts/fix_broken_diagrams.py`
- `tools/content-pipeline/scripts/fix_all_broken_diagrams.py`

Note: these scripts were originally authored against the private platform data flow and may require private-environment context for full end-to-end execution.

## Public Validation

Use the public-safe checks in this repo:

```bash
python3 scripts/validate_curriculum_json.py
bash scripts/check-public-boundary.sh
```

## Boundary Contract

This repository intentionally excludes private platform implementation details.
