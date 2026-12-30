# mcp-developer-portal

> MCP server wrapping Backstage — query service catalog, fetch TechDocs, and scaffold services via AI agents.

![CI](https://github.com/brianpelow/mcp-developer-portal/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.12+-green.svg)
![MCP](https://img.shields.io/badge/MCP-compatible-purple.svg)

## Overview

`mcp-developer-portal` is a Model Context Protocol server that exposes your
Backstage internal developer portal to AI agents. It enables LLMs to query
the service catalog, fetch TechDocs documentation, look up ownership, explore
dependency graphs, and prepare scaffolding requests from golden-path templates.

Built for platform engineering teams in regulated financial services and
manufacturing who use Backstage as their engineering system of record.

## Tools exposed

| Tool | Description |
|------|-------------|
| `search_catalog_tool` | Search the Backstage catalog by name, kind, or owner |
| `get_entity_tool` | Get full details for a catalog entity |
| `get_techdocs_tool` | Fetch TechDocs documentation for an entity |
| `get_ownership_tool` | Look up who owns a service or component |
| `get_dependencies_tool` | Get upstream and downstream dependencies |
| `scaffold_service_tool` | Prepare, but not submit, a Scaffolder request for a template |
| `list_templates_tool` | List available scaffolding templates |

## Quick start

```bash
pip install git+https://github.com/brianpelow/mcp-developer-portal

export BACKSTAGE_URL=https://your-backstage.example.com
export BACKSTAGE_TOKEN=your_backstage_token

mcp-developer-portal
```

## Sample data and failures

Every result names its `source`. Without `BACKSTAGE_URL` that source is `sample`, and the catalog is illustrative. With it, a call that fails returns a tool error, and a missing entity returns "not found". Sample entries never stand in for either.

## Trust boundary

This server speaks MCP over stdio. It has no authentication of its own: it trusts the process that launched it, and any agent connected to that process can call every tool listed above. The MCP authorization specification applies to HTTP transports; a stdio server inherits the trust of its host. That is OWASP MCP07 (insufficient authentication and authorization) by design, so run it only inside a host you already trust, never exposed over a network.

What it can reach:

- **Backstage, with your token.** Catalog, TechDocs, ownership and dependency tools read through the Backstage API using `BACKSTAGE_TOKEN`. Every connected agent acts with that token's permissions.
- **No writes today.** `scaffold_service_tool` validates the template and returns the parameters a Scaffolder request would use. It does not submit them. Wiring it to the Scaffolder API would turn an agent's request into a new repository with no authorization check beyond the token, so that step should require a named human approval before it is added.

Built on FastMCP 4, which targets the MCP 2026-07-28 specification and still serves clients on earlier protocol versions.

## Configuration

| Variable | Description | Required |
|----------|-------------|----------|
| `BACKSTAGE_URL` | Backstage instance URL | For live data |
| `BACKSTAGE_TOKEN` | Backstage API token | No |
| `PORTAL_GITHUB_OWNER` | GitHub owner used in scaffold parameters | No |
| `PORTAL_INDUSTRY` | Industry context (fintech/manufacturing) | No |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Apache 2.0 — see [LICENSE](LICENSE).