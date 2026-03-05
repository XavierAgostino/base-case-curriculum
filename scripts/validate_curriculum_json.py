#!/usr/bin/env python3
"""Public-safe curriculum validation for base-case-curriculum."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REQUIRED_TOP_LEVEL_KEYS = {"curriculum_version", "metadata", "tracks", "problems"}
REQUIRED_PROBLEM_KEYS = {
    "id",
    "name",
    "slug",
    "track",
    "category",
    "difficulty",
    "importance",
}
VALID_MERMAID_PREFIXES = (
    "flowchart TD",
    "flowchart LR",
    "flowchart TB",
    "flowchart RL",
    "graph TD",
    "graph LR",
    "graph TB",
    "graph RL",
    "sequenceDiagram",
    "stateDiagram",
    "classDiagram",
)


def validate_mermaid_header(diagram: str) -> bool:
    stripped = diagram.strip()
    if stripped.startswith("```"):
        lines = [line for line in stripped.splitlines() if line.strip()]
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        stripped = "\n".join(lines).strip()

    if not stripped:
        return False

    first_line = stripped.splitlines()[0].strip()
    return any(first_line.startswith(prefix) for prefix in VALID_MERMAID_PREFIXES)


def main() -> int:
    curriculum_path = Path("src/data/curriculum.json")
    if not curriculum_path.exists():
      print("Missing src/data/curriculum.json", file=sys.stderr)
      return 1

    try:
        payload = json.loads(curriculum_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON: {exc}", file=sys.stderr)
        return 1

    if not isinstance(payload, dict):
        print("Curriculum root must be an object.", file=sys.stderr)
        return 1

    missing_top = sorted(REQUIRED_TOP_LEVEL_KEYS - payload.keys())
    if missing_top:
        print(f"Missing top-level keys: {', '.join(missing_top)}", file=sys.stderr)
        return 1

    problems = payload.get("problems")
    if not isinstance(problems, list) or not problems:
        print("`problems` must be a non-empty array.", file=sys.stderr)
        return 1

    seen_slugs: set[str] = set()
    for idx, problem in enumerate(problems):
        label = f"problems[{idx}]"
        if not isinstance(problem, dict):
            print(f"{label} must be an object.", file=sys.stderr)
            return 1

        missing_keys = sorted(REQUIRED_PROBLEM_KEYS - problem.keys())
        if missing_keys:
            print(f"{label} missing keys: {', '.join(missing_keys)}", file=sys.stderr)
            return 1

        slug = problem.get("slug")
        if not isinstance(slug, str) or not slug.strip():
            print(f"{label}.slug must be a non-empty string.", file=sys.stderr)
            return 1

        if slug in seen_slugs:
            print(f"Duplicate slug detected: {slug}", file=sys.stderr)
            return 1
        seen_slugs.add(slug)

        diagram = problem.get("diagram_mermaid")
        if diagram is not None:
            if not isinstance(diagram, str) or not validate_mermaid_header(diagram):
                print(
                    f"Invalid diagram_mermaid header for slug '{slug}'.",
                    file=sys.stderr,
                )
                return 1

    print(f"Curriculum JSON validation passed ({len(problems)} problems).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
