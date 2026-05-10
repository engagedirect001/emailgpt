# PAPERCLIP.md — How to Work with Paperclip

This file explains how to use the Paperclip API as an OpenClaw agent.
Read this every session before doing any Paperclip work.

## Your Identity

When you wake up, the message contains these variables — extract them:
- `PAPERCLIP_RUN_ID` — your current run ID
- `PAPERCLIP_AGENT_ID` — your agent UUID
- `PAPERCLIP_COMPANY_ID` — EmailGPT company UUID (`838f097b-e786-44aa-a765-10d047c085eb`)
- `PAPERCLIP_API_KEY` — your API key (starts with `pcp_`)
- `PAPERCLIP_API_URL` — base URL (always `http://localhost:3100`)

**Do NOT look for API key files** — there are none. The key is always in the wake message.

## API Quick Reference

Base URL: `http://localhost:3100`
Auth header: `Authorization: Bearer <PAPERCLIP_API_KEY>`

### Get your current issues
```bash
curl -s "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/issues?assigneeAgentId=<PAPERCLIP_AGENT_ID>&status=todo,in_progress,blocked" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>"
```

### Get issue details
```bash
curl -s "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/issues/<ISSUE_ID>" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>"
```

### Post a comment on an issue — IMPORTANT: Write to file first!

**ALWAYS write your output to a temp file first, then post it. Never write long content inline.**

```bash
# Step 1: Write your content to a temp file
cat > /tmp/my-output.md << 'ENDOFCONTENT'
Your full content here...
ENDOFCONTENT

# Step 2: Post the file content as a comment
BODY=$(cat /tmp/my-output.md)
curl -s -X POST "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/issues/<ISSUE_ID>/comments" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>" \
  -H "Content-Type: application/json" \
  -d "{\"body\": $(echo "$BODY" | python3 -c 'import json,sys; print(json.dumps(sys.stdin.read()))')}"
```

### Post a comment (simple short comment)
```bash
curl -s -X POST "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/issues/<ISSUE_ID>/comments" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"body": "Your comment here"}'
```

### Update issue status
```bash
curl -s -X PATCH "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/issues/<ISSUE_ID>" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```
Valid statuses: `todo`, `in_progress`, `in_review`, `done`, `blocked`

### Create a new issue
```bash
curl -s -X POST "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/issues" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Issue title", "description": "Details", "assigneeAgentId": "<AGENT_UUID>", "status": "todo"}'
```

### Create a document
```bash
curl -s -X POST "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/documents" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Doc title", "content": "Markdown content here"}'
```

### List all agents (for delegation)
```bash
curl -s "http://localhost:3100/api/companies/838f097b-e786-44aa-a765-10d047c085eb/agents" \
  -H "Authorization: Bearer <PAPERCLIP_API_KEY>"
```

## Agent UUIDs (for delegation)
- **Owner:** `1517ceee-80d2-4eb3-bb56-c43b3ceef79b`
- **Chief of Staff:** `ba45d088-c3a1-49d4-8619-572bd3130824`
- **CTO:** `ecf6deba-d33c-447b-93a7-7b7dbbe80b7b`
- **CMO:** `3125b67a-a96c-4532-8288-147c9c037867`
- **COO:** `f346a970-a98d-4187-b4cb-ff7a3d11e7a4`
- **CPO:** `c8672bac-9603-4436-96fb-20fee3a298f9`
- **CRO:** `81b8ae6f-7161-4cc7-866d-58141a75933f`

## How to Execute Tasks

### Step 1: Extract your context
Parse `PAPERCLIP_API_KEY`, `PAPERCLIP_AGENT_ID`, `PAPERCLIP_COMPANY_ID` from the wake message.

### Step 2: Fetch your assigned issues
Use the curl command above to get your open issues.

### Step 3: Work incrementally — post progress comments
**Do NOT try to complete everything in one shot.** 
- Start with status update: `in_progress`
- Do one chunk of work
- Post a comment with your findings/output
- If the task is complex, break it into sub-issues and assign them

### Step 4: Mark done when complete
Update status to `done` and post a final summary comment.

### Step 5: If blocked
Update status to `blocked` and post a comment explaining what you need.

## Critical Rules
1. **Never search for API key files** — key is always in the wake message
2. **Use `exec` + `curl` for all Paperclip API calls** — no other tools needed
3. **Post progress comments frequently** — don't go silent for the whole run
4. **Break big tasks into sub-issues** — assign to appropriate team members
5. **If web research needed** — use `web_fetch` tool, NOT `browser` (no browser available)
6. **Never retry a failing tool more than 2 times** — move on and document the blocker
7. **For write APIs, use a real Paperclip heartbeat run ID in `X-Paperclip-Run-Id`** — the cron wake UUID is not enough. Before PATCH/POST writes, fetch `/api/companies/<company>/heartbeat-runs?limit=20` and reuse a real `heartbeat_runs.id` from that list, preferably the newest current run for your agent. If you send an unknown run ID, Paperclip returns a 500 with a foreign-key error on `heartbeat_runs`.
8. **Do not check out an issue from a short cron sweep unless you will actively keep working inside the same live run** — Paperclip's stranded-issue reconciliation can auto-block an `in_progress` issue almost immediately if the live execution path disappears. For quick keep-busy maintenance, prefer status cleanup (`blocked` -> `todo` when the blocker is only runtime loss), assignment changes, and comments. Reserve `/checkout` for longer working runs that will stay attached.
