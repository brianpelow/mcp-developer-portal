# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- Backstage failures returned sample services as if they were real.
- Scaffolding reported a service as created when nothing had been submitted.
- Names were put into request paths without escaping.
- The README listed tools under the wrong names.

### Changed
- The GitHub owner used in scaffolds is configurable.

### Added
- First architecture decision record: sample data is labelled, and failure is an error.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.2.0] - 2026-12-13

### Changed
- Requires `fastmcp>=4.0,<5` (was `>=0.4.0`). FastMCP 4 targets the MCP 2026-07-28 specification and still serves older clients. Verified with a client round-trip: list tools and call one.
- `scaffold_service_tool` and the server instructions now say the tool prepares a Scaffolder request and does not create anything.

### Added
- Trust boundary section in the README: stdio, no authentication, what the server can reach, and OWASP MCP07.

## [0.1.0] - 2026-04-12

### Added
- MCP server with 7 developer portal tools
- Backstage catalog client — query services, APIs, teams
- TechDocs client — fetch documentation by entity
- Scaffolding tool — create services from golden-path templates
- Ownership lookup tool
- Dependency graph tool
- Nightly agent workflow