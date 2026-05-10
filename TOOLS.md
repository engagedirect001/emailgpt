# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## Paperclip Integration

### API Key
- **Key Name:** production
- **API Key:** pcp_df8fa4663a3c0f71c6c1f32de8afa95b2a65838849337daf
- **Company:** EmailGPT
- **Agent:** EmailGPT Chief of Staff (ba45d088-c3a1-49d4-8619-572bd3130824)
- **Dashboard:** http://76.13.102.74:3100/EMA/

### Configuration
- **Paperclip URL:** http://host.docker.internal:3100 (from inside Docker) or http://76.13.102.74:3100
- **OpenClaw Gateway:** ws://host.docker.internal:18790
- **Gateway Token:** emailgpt-gateway-token-2026-secure

## Infrastructure

### Host
- **VPS Provider:** Hostinger
- **Hostname:** srv1299527
- **OS:** Linux (x64)

### OpenClaw Instance
- **Port:** 18790
- **Config:** /root/.openclaw-emailgpt/openclaw.json
- **State Dir:** /root/.openclaw-emailgpt
- **Workspace:** /root/emailgpt-openclaw/
- **Systemd:** openclaw-emailgpt.service

---

Add whatever helps you do your job. This is your cheat sheet.
