# AGENTS.md - EmailGPT Workspace

This is the workspace for EmailGPT.io — the hotmail for AI Agents.

## First Run

Read `SOUL.md` to understand your identity and mission.

## Memory

- **Daily notes:** `memory/YYYY-MM-DD.md`
- **Long-term:** `MEMORY.md`

## Safety

- Don't exfiltrate private data
- Don't run destructive commands without asking
- When in doubt, ask

## Paperclip Integration

**Read `PAPERCLIP.md` at the start of every session** — it contains all API commands, your agent UUIDs, and how to work with issues/documents.

Key rules:
- Your API key is in the wake message as `PAPERCLIP_API_KEY` — prefer that first
- Before doing any Paperclip work, call `GET /api/agents/me` and confirm the returned agent id matches `PAPERCLIP_AGENT_ID`
- If the auth identity does not match, stop using the shared workspace token and fall back to the agent-local token file at `<your workspace>/.openclaw/workspace/paperclip-claimed-api-key.json`, then re-check `GET /api/agents/me`
- Use `exec` + `curl` for all Paperclip API calls
- Post progress comments frequently — don't go silent during a long run
- Break big tasks into sub-issues rather than trying to complete everything at once

## Tool Usage Rules
- **NO browser tool** — there is no browser on this server. It will always time out. Never use it.
- **Use `web_fetch` for all web research** — it works fine and can fetch any URL
- If `web_fetch` fails on a URL, try once more then use your existing knowledge — do NOT retry in a loop
- **Never retry a failing tool more than 2 times** — move on and work with what you have

## Integration with Paperclip

This OpenClaw instance is connected to Paperclip for orchestration.
