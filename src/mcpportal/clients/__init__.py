"""API clients. Sample data without a Backstage URL, SourceError when a live call fails."""


class SourceError(RuntimeError):
    """A configured source could not be read. MCP clients see this as a tool error."""
