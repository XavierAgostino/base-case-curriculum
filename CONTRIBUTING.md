# Contributing to Base Case Curriculum

Thanks for contributing to the open Base Case curriculum.

## What To Contribute

- Problem statement quality improvements
- Explanation clarity (`intuition`, `algorithm`, `complexity`)
- Better examples and test cases
- Curriculum metadata improvements (difficulty/category/pattern)
- Mermaid diagram fixes for learning clarity

## What Not To Contribute Here

This repo does not contain Base Case platform/runtime code. Please do not open platform feature requests or runtime bug reports here.

## Contribution Workflow

1. Fork this repository.
2. Create a branch.
3. Edit curriculum/tooling files in scope.
4. Run validation locally:
   - `python3 scripts/validate_curriculum_json.py`
   - `bash scripts/check-public-boundary.sh`
5. Open a pull request.

## PR Expectations

- Keep changes focused and reviewable.
- Explain why the curriculum change improves learning outcomes.
- Include before/after examples for major edits.
