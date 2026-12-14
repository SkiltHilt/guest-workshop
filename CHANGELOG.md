# Changelog

All notable changes to this project are documented here.

## [0.2.0] - 2026-12-14

### Added
- CI checks with Ruff and pytest on pushes and pull requests.
- GHCR publishing after successful checks on `main` and semantic-version tags.
- Runbook for deployment, verification, and rollback.
- Basic API tests.

### Fixed
- Added the missing `GREETING` setting used by `GET /`.
- Made message fields non-empty and bounded in length.
