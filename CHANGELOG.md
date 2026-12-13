# Changelog

## [Unreleased]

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