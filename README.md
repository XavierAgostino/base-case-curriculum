# Base Case Curriculum

Open curriculum for Base Case.

This repository is intentionally limited to curriculum content and curriculum contributor tooling.

## Repository Scope

Open here:
- `src/data/curriculum.json`
- Mermaid/curriculum maintenance scripts in `tools/content-pipeline/scripts/`
- Curriculum contribution docs

Not open here:
- Base Case platform/runtime/backend implementation
- Authentication, deployment, and infrastructure code
- Private application internals

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## Validate Changes

```bash
python3 scripts/validate_curriculum_json.py
bash scripts/check-public-boundary.sh
```

## License

Curriculum content is licensed under [MIT](./LICENSE).
