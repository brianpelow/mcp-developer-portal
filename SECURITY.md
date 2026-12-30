# Security policy

## Reporting a vulnerability

Open a [private security advisory](https://github.com/brianpelow/mcp-developer-portal/security/advisories/new) rather than a public issue. Expect a first response within seven days.

## Scope

Calls Backstage with `BACKSTAGE_TOKEN` on behalf of the calling agent, so the agent sees whatever that token can see. Use a read-only token. Scaffolding returns a plan and submits nothing.

## Supported versions

Fixes go to the `main` branch. There are no maintained release branches.
