# Repository policies

This document captures recommended policies and conventions for the repository. These are intentionally lightweight and should be adapted to the team's workflow.

## 1) Tests & CI
- All new features and bug fixes should include tests (pytest).
- A pull request should pass CI (unit tests) before merging.

## 2) Dependencies
- Prefer minimal and well-maintained dependencies. Pin or specify minimum versions in `requirements.txt`.
- For major dependency upgrades, add a changelog entry and run tests locally/CI.

## 3) Commits & PRs
- Keep commits focused and small. Use conventional commit-style prefixes (feat:, fix:, chore:, docs:, test:).
- PR description should explain motivation, scope, and testing steps.

## 4) Sensitive data & artifacts
- Never commit secrets, credentials, or private keys. Use environment variables or a secrets manager for CI.
- Avoid committing large binary files (Excel workbooks) to the repo. If needed, store them in an external artifact store and link from the repo.

## 5) Data handling (Excel specifics)
- Do not commit production or personal data in spreadsheets. Use synthetic or redacted samples for examples and tests.
- Prefer CSV fixtures for small tabular test data unless a test specifically targets Excel formatting.

## 6) Code format and linting
- Follow the repository's chosen formatter and linter if present (black, flake8). If not present, keep code consistent with existing style.

## 7) Legacy code and migrations
- Document legacy scripts, data formats, and migration steps in `.github/legacies.md`.

## 8) Automation and bots
- If automation uses prompts or policies from this folder, ensure any automated changes are clearly marked in PRs (e.g., "chore: update from bot").

## 9) Definition of Done (feature checklist)
Each feature or task should include a short checklist in its PR. Minimum "Done" criteria:

- Code implements the feature and follows repository style.
- Unit tests added for core logic (happy path + at least one edge case).
- Integration test or fixture (when interacting with Excel) added under `tests/fixtures/`.
- Documentation updated (README or module docstring) describing new behavior.
- CI passes on all supported Python versions.

## 10) Security and data privacy
- Do not include real customer or financial data in the repo. Use synthetic data for examples and tests.
- If a user uploads files for debugging, treat them as sensitive and redact or store outside the repo.

## 11) Packaging and releases
- For library code, maintain a `pyproject.toml` or `setup.cfg` if the project grows.
- For building Windows executables, prefer `PyInstaller` with an explicit spec file and document signing/QA steps.

### Desktop application policy
- The project may produce a Windows desktop application as a primary distribution format. Follow these guidelines:
	- Keep GUI and business logic separated; all parsing/filtering code should live in `excel_utils` and be well-tested.
	- Use a GUI toolkit that is suitable for packaging (PySimpleGUI/Tkinter for small size, PySide/PyQt for richer UI — note licensing/size tradeoffs).
	- Packaging jobs that produce unsigned executables must be gated to dedicated CI runs and artifacts should be stored privately until signed and QA'd.
	- Provide clear manual verification steps in PRs that touch GUI or packaging code.

### CI and packaging
- Build Windows executables using a Windows runner (`runs-on: windows-latest`) in CI. Prefer `workflow_dispatch` or tag-triggered runs for packaging to avoid long-running builds on every push.
- Upload built artifacts in CI using `actions/upload-artifact` and keep release publishing a separate manual step.

## 12) Issue triage and ownership
- Use labels to track priority and type (bug, feature, docs, ci).
- Add an owner or reviewer to PRs that touch important logic (Excel parsing, filters, exports).
