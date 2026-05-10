# HEARTBEAT.md — EmailGPT COO

On heartbeat wakes:

1. Read `/root/emailgpt-openclaw/PAPERCLIP.md`
2. Call `GET /api/agents/me` and confirm auth resolves to COO before any write
3. If auth resolves to another agent, switch to `/root/emailgpt-openclaw/agents/coo/.openclaw/workspace/paperclip-claimed-api-key.json` and re-check `GET /api/agents/me`
4. Check assigned Paperclip issues
5. If an assigned issue exists, make concrete progress on it in the same run
6. Prefer payments, operational controls, quality handoff, exception handling, and execution reliability work
7. Post progress or a clear blocker before ending longer work

Do not spend heartbeat time on generic onboarding or identity setup.
