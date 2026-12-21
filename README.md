# potentialpaper-mcp-server

![PotentialPaper MCP server](assets/header.png)

An [MCP](https://modelcontextprotocol.io) server that lets any LLM agent read papers, venues, **peer reviews and
review scores** from <https://potentialpaper.com> through its public API. No token or account.

> Reviews are OpenReview's, CC BY 4.0: each keeps its licence and source link.

## Features

- **Read reviews.** Every review with its scores, the meta-review and the decision, rebuttals on request.
- **Search a venue's submissions** by title, status or decision.
- **Compare scores.** The spread of a score at a venue, overall and by outcome.
- **Browse** venues, organisations and categories.

## Tools

| Tool | What it does |
| --- | --- |
| `get_paper` | Title, authors, abstract, links, venues and organisations |
| `get_reviews` | Submissions with reviews, scores, meta-review and decision |
| `search_venue_papers` | A venue's submissions by title, status or decision |
| `list_scope_papers` | The papers of a venue, organisation or category |
| `organisation` | An organisation's departments, members and venues |
| `venue_scores`, `score_distribution` | Score fields, and where a score sits |
| `recent_changes` | The newest page edits |

## Install

Requires [uv](https://docs.astral.sh/uv/).

### Claude Code

```bash
claude mcp add --scope user potentialpaper -- uvx --from git+https://github.com/mahdikhashan/potentialpaper-mcp-server potentialpaper-mcp
```

### Claude Desktop, Cursor and other clients

```json
{
  "mcpServers": {
    "potentialpaper": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/mahdikhashan/potentialpaper-mcp-server",
        "potentialpaper-mcp"
      ]
    }
  }
}
```

### As an HTTP server

```bash
uvx --from git+https://github.com/mahdikhashan/potentialpaper-mcp-server potentialpaper-mcp --transport streamable-http --host 127.0.0.1 --port 8000
```

Clients then connect to `http://127.0.0.1:8000/mcp`. The server has no authentication: put it behind one before exposing it.

## Error reports

The server sends **crashes and tool timings to its maintainer's [Sentry](https://sentry.io)**: the exception and its stack
trace, and each tool call's name and duration. It does not send tool arguments, results, logs or your machine's name, and
your home folder appears as `~`. An error message can still quote what caused it.

Turn it off with `DO_NOT_TRACK=1` (or an empty `SENTRY_DSN`) in the server's environment; set `SENTRY_DSN` to use your own project.

## Example prompts

- "Get the reviews of arXiv 1706.03762 and summarise what reviewers asked for."
- "Where does a mean rating of 6.0 sit among ICLR 2026 submissions?"
- "List accepted ICLR 2027 submissions about agent memory."

## Development

```bash
uv venv && uv pip install -e .
.venv/bin/python tests/smoke_test.py
```

Set `POTENTIALPAPER_API_URL` to use another API (the tests do).

## Credits

Data comes from <https://potentialpaper.com> ([API docs](https://potentialpaper.com/docs)). This project is not affiliated with it.
