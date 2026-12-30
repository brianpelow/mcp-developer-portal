# ADR 0001: Sample data is labelled, and failure is an error

**Status:** Accepted
**Date:** 2026-12-30

## Context

The server answered with sample services when Backstage could not be reached. An agent has no way to tell a sample from the real catalog.

## Decision

1. With a Backstage URL set, a failed call is returned as an error.
2. Without one, every response carries `source: sample`.
3. A scaffold request returns `not_submitted`.

## Consequences

An agent now has to handle an unavailable catalog.
