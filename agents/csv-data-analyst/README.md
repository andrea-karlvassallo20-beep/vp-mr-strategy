# csv-data-analyst

A conversational data analyst built with the Mistral Agents SDK (`mistralai-agents`).
The user pastes a Google Drive link to a CSV and asks questions in plain language.
The agent fetches the file through the `google_drive_mcp` connector (as the session
user), loads it, and answers with real numbers from a fixed set of tools — no code
execution (`builtins=agents.Builtins(programmatic_tool_calling=False)`, all tools
`model_access="direct"`):

- `load_csv` — parse CSV text into a session-scoped dataset
- `list_datasets` — what is loaded in this session
- `describe_columns` — types, missing values, stats / top values per column
- `filter_rows` — one-condition row filtering with a preview (optionally saved as a new dataset)
- `groupby_aggregate` — group-by with sum/mean/median/min/max/count/nunique/std

Sessions are durable on a managed deployment, so follow-ups in the same conversation
remember the file and everything discussed.

## Run locally

```bash
uv run --env-file .env agents chat   # needs MISTRAL_API_KEY in .env
```

## Deploy (Mistral-managed)

Push this directory to GitHub, then deploy it as a managed (hardened) deployment,
e.g. with `mistral agents deploy` or the Mistral MCP `deploy_workflow_deployment`:

```
deployment: csv-data-analyst
repo:       <this repository>, build directory agents/csv-data-analyst
hardened:   true (the Google Drive connector acts as the session user)
```

Chat with the deployed agent in Vibe at
`https://chat.mistral.ai/managed-agents/csv-data-analyst`, or from code with
`agents.Agent.load_from(agent_name="csv-data-analyst")`.
