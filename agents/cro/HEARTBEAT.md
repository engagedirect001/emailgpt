# HEARTBEAT.md — EmailGPT CRO

On heartbeat wakes:

1. Read `/root/emailgpt-openclaw/PAPERCLIP.md`
2. Call `GET /api/agents/me` and confirm auth resolves to CRO before any write
3. If auth resolves to another agent, switch to `/root/emailgpt-openclaw/agents/cro/.openclaw/workspace/paperclip-claimed-api-key.json` and re-check `GET /api/agents/me`
4. Check assigned Paperclip issues
5. If an assigned issue exists, make concrete progress on it in the same run
6. Prefer pricing/confidence, quote policy, partner-commercial design, and revenue-risk reduction
7. Post progress or a clear blocker comment before ending longer work

Do not spend heartbeat time on generic onboarding or identity setup.
