#!/usr/bin/env python3
import base64
import email
import hashlib
import hmac
import imaplib
import json
import os
import re
import shutil
import smtplib
import subprocess
import tempfile
import time
import urllib.request
from datetime import datetime, timezone, timedelta
from email.header import decode_header
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import getaddresses
from pathlib import Path

ROOT = Path('/root/emailgpt-openclaw')
OPENCLAW_HOME = Path('/root/.openclaw-emailgpt')
AGENTS_DIR = ROOT / 'agents'
MAP_PATH = ROOT / 'dedicated_agent_map.json'
PROCESSED_PATH = ROOT / 'processed_emails_v2.json'
LOG_PATH = ROOT / 'dedicated_agent_mail_log.json'
DAILY_SUMMARY_PATH = ROOT / 'mailbox_daily_summary.json'
ENV_GMAIL = ROOT / '.env.gmail'
ENV_RESEND = ROOT / '.env.resend'
STATE_DIR = ROOT / 'state'
RESEND_STATE_PATH = STATE_DIR / 'resend_inbound_state.json'
EMAIL = 'request@emailgpt.io'
APP_PASSWORD = None
IMAP_HOST = 'imap.gmail.com'
IMAP_PORT = 993
SMTP_HOST = 'smtp.gmail.com'
SMTP_PORT = 465
DEFAULT_MODEL = 'openai-codex/gpt-5.4'
RESEND_API_KEY = None
RESEND_DOMAIN = 'hireagentops.com'
RESEND_DOMAIN_ID = None
AGENT_EMAIL_LOCAL_SUFFIX = '+assistant'
AGENT_PUBLIC_DOMAIN = 'hireagentops.com'
NON_OWNER_AUTO_REPLY = 'This is a dedicated agent for an active user of EmailGPT. If you want your own agent then send an email requesting an agent to request@emailgpt.io . Check out more details about dedicated agents with their mailbox at EmailGPT.io'
NEW_AGENT_CONFIRM_TEMPLATE = '''Your dedicated EmailGPT agent has been created and is ready.

Agent status: created and ready
Agent email: {public_email}

Please send your instructions and any attachments to:
{public_email}

The agent will shortly send you a separate introduction email.

Since this is a new email address, please check spam and move it to inbox if it lands there.'''
NEW_AGENT_INTRO_TEMPLATE = '''Hi,

I’m your dedicated EmailGPT agent, and I’m ready.

You can send me:
- instructions
- documents
- attachments
- questions
- drafts to improve

Send everything directly to this email address, and I’ll handle it from here.

If my messages land in spam at first, please move them to inbox so future replies are easier to find.'''

EXPLICIT_AGENT_PATTERNS = [
    r'\bdedicated agent\b',
    r'\bmy own agent\b',
    r'\bpersonal agent\b',
    r'\bcustom agent\b',
    r'\bcreate (?:me )?(?:a )?dedicated agent\b',
    r'\bassign me (?:a )?dedicated agent\b'
]
SKIP_SENDERS = ['corrlinks', 'noreply', 'no-reply', 'mailer-daemon', 'postmaster']
USER_FACING_EXTS = {'.txt', '.md', '.pdf', '.doc', '.docx', '.csv', '.json', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.ppt', '.pptx', '.xls', '.xlsx'}


def load_env_file(path):
    values = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if '=' not in line or line.strip().startswith('#'):
                continue
            k, v = line.split('=', 1)
            values[k.strip()] = v.strip()
    return values


def load_env():
    global APP_PASSWORD, IMAP_HOST, IMAP_PORT, SMTP_HOST, SMTP_PORT, RESEND_API_KEY, RESEND_DOMAIN, RESEND_DOMAIN_ID
    gmail_env = load_env_file(ENV_GMAIL)
    APP_PASSWORD = gmail_env.get('EMAILGPT_GMAIL_APP_PASSWORD')
    IMAP_HOST = gmail_env.get('EMAILGPT_GMAIL_IMAP_HOST', IMAP_HOST)
    IMAP_PORT = int(gmail_env.get('EMAILGPT_GMAIL_IMAP_PORT', IMAP_PORT))
    SMTP_HOST = gmail_env.get('EMAILGPT_GMAIL_SMTP_HOST', SMTP_HOST)
    SMTP_PORT = int(gmail_env.get('EMAILGPT_GMAIL_SMTP_PORT', SMTP_PORT))

    resend_env = load_env_file(ENV_RESEND)
    RESEND_API_KEY = resend_env.get('RESEND_API_KEY')
    RESEND_DOMAIN = resend_env.get('RESEND_DOMAIN', RESEND_DOMAIN)
    RESEND_DOMAIN_ID = resend_env.get('RESEND_DOMAIN_ID')

    if not APP_PASSWORD:
        raise RuntimeError('Missing Gmail app password')


def load_json(path, default):
    p = Path(path)
    if p.exists():
        return json.loads(p.read_text())
    return default


def save_json(path, data):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, default=str))


def decode_str(s):
    if s is None:
        return ''
    out = []
    for val, enc in decode_header(s):
        if isinstance(val, bytes):
            out.append(val.decode(enc or 'utf-8', errors='replace'))
        else:
            out.append(str(val))
    return ''.join(out)


def extract_email_address(from_header):
    m = re.search(r'<([^>]+)>', from_header or '')
    return (m.group(1) if m else (from_header or '')).strip().lower()


def get_body(msg):
    text_parts = []
    html_parts = []
    if msg.is_multipart():
        for part in msg.walk():
            ctype = part.get_content_type()
            disp = str(part.get('Content-Disposition', ''))
            if 'attachment' in disp.lower():
                continue
            try:
                decoded = (part.get_payload(decode=True) or b'').decode('utf-8', errors='replace').strip()
            except Exception:
                decoded = ''
            if not decoded:
                continue
            if ctype == 'text/plain':
                text_parts.append(decoded)
            elif ctype == 'text/html':
                html_parts.append(re.sub(r'<[^>]+>', ' ', decoded))
    else:
        try:
            decoded = (msg.get_payload(decode=True) or b'').decode('utf-8', errors='replace').strip()
        except Exception:
            decoded = ''
        if decoded:
            if msg.get_content_type() == 'text/html':
                html_parts.append(re.sub(r'<[^>]+>', ' ', decoded))
            else:
                text_parts.append(decoded)
    body = '\n\n'.join([p for p in text_parts if p]).strip()
    if body:
        return body
    body = '\n\n'.join([re.sub(r'\s+', ' ', p).strip() for p in html_parts if p]).strip()
    return body


def get_attachments(msg):
    items = []
    if msg.is_multipart():
        for part in msg.walk():
            disp = str(part.get('Content-Disposition', ''))
            if 'attachment' in disp.lower():
                filename = part.get_filename()
                if filename:
                    data = part.get_payload(decode=True) or b''
                    items.append({
                        'filename': decode_str(filename),
                        'content_type': part.get_content_type(),
                        'bytes_b64': base64.b64encode(data).decode(),
                        'size': len(data),
                    })
    return items


def parse_recipients(msg):
    recipients = []
    for header in ['To', 'Cc']:
        recipients.extend(getaddresses(msg.get_all(header, [])))
    cleaned = []
    seen = set()
    for _, addr in recipients:
        addr = (addr or '').strip().lower()
        if not addr or addr == EMAIL.lower():
            continue
        if addr not in seen:
            seen.add(addr)
            cleaned.append(addr)
    return cleaned


def update_daily_summary(event):
    summary = load_json(DAILY_SUMMARY_PATH, {})
    day = event['timestamp'][:10]
    day_rec = summary.get(day, {
        'newUsers': 0,
        'replies': 0,
        'replyAlls': 0,
        'newAgentsCreated': 0,
        'attachmentsIn': 0,
        'attachmentsOut': 0,
        'senders': [],
        'agentIds': []
    })
    day_rec['replies'] += 1
    if event.get('replyAll'):
        day_rec['replyAlls'] += 1
    if event.get('newUser'):
        day_rec['newUsers'] += 1
    if event.get('newAgentCreated'):
        day_rec['newAgentsCreated'] += 1
    day_rec['attachmentsIn'] += len(event.get('attachmentsIn', []))
    day_rec['attachmentsOut'] += len(event.get('attachmentsOut', []))
    sender = event.get('from')
    if sender and sender not in day_rec['senders']:
        day_rec['senders'].append(sender)
    agent_id = event.get('dedicatedAgent')
    if agent_id and agent_id not in day_rec['agentIds']:
        day_rec['agentIds'].append(agent_id)
    summary[day] = day_rec
    save_json(DAILY_SUMMARY_PATH, summary)


def wants_dedicated_agent(subject, body):
    text = f'{subject}\n{body}'.lower()
    return any(re.search(p, text) for p in EXPLICIT_AGENT_PATTERNS)


def slugify_email(addr):
    local = re.sub(r'[^a-zA-Z0-9]+', '-', addr.split('@')[0]).strip('-').lower()
    domain = re.sub(r'[^a-zA-Z0-9]+', '-', addr.split('@')[1]).strip('-').lower() if '@' in addr else 'user'
    return f'user-{local}-{domain}'[:50]


def build_public_agent_email(agent_id):
    local = re.sub(r'[^a-z0-9]+', '-', agent_id.lower()).strip('-') or 'agent'
    local = local[:40]
    return f'{local}{AGENT_EMAIL_LOCAL_SUFFIX}@{AGENT_PUBLIC_DOMAIN}'


def canonical_public_agent_email(agent_id):
    local = re.sub(r'[^a-z0-9]+', '-', agent_id.lower()).strip('-') or 'agent'
    local = local[:40]
    return f'{local}@{AGENT_PUBLIC_DOMAIN}'


def canonicalize_inbound_recipient(address):
    addr = (address or '').strip().lower()
    if '@' not in addr:
        return addr
    local, domain = addr.split('@', 1)
    local = local.split('+', 1)[0]
    return f'{local}@{domain}'


def make_agent_seed(addr, subject, body, public_email=None):
    snippet = re.sub(r'\s+', ' ', (body or subject or '')).strip()[:300]
    public_line = f'Your public email address for the user is {public_email}. ' if public_email else ''
    return (
        'You are a dedicated EmailGPT agent assigned to one external user. '
        f'User email: {addr}. '
        + public_line +
        'Help them directly by email, fulfill requests, use attachments when provided, and create files when useful. '
        'Create or update user files only inside your own workspace, never outside it. '
        'Any files you create in your workspace may be sent back to the user as attachments. '
        f'Initial request context: {snippet}'
    )


def register_agent_config(agent_id, addr, workspace):
    conf_path = OPENCLAW_HOME / 'openclaw.json'
    conf = json.loads(conf_path.read_text())
    existing = {a['id'] for a in conf.get('agents', {}).get('list', [])}
    changed = False
    if agent_id not in existing:
        conf['agents']['list'].append({
            'id': agent_id,
            'name': f'Dedicated Agent for {addr}',
            'workspace': str(workspace),
            'model': DEFAULT_MODEL,
            'identity': {'name': f'Agent for {addr}', 'emoji': '📬'}
        })
        conf_path.write_text(json.dumps(conf, indent=2))
        changed = True
    agent_dir = OPENCLAW_HOME / 'agents' / agent_id / 'agent'
    agent_dir.mkdir(parents=True, exist_ok=True)
    src_auth = OPENCLAW_HOME / 'agents' / 'main' / 'agent' / 'auth-profiles.json'
    if src_auth.exists() and not (agent_dir / 'auth-profiles.json').exists():
        shutil.copy2(src_auth, agent_dir / 'auth-profiles.json')
    return changed


def self_heal_dedicated_agents(mapping):
    changed = False
    for addr, info in list(mapping.items()):
        agent_id = info.get('agentId')
        workspace = Path(info.get('workspace') or (AGENTS_DIR / agent_id))
        if not agent_id:
            continue
        public_email = info.get('publicEmail') or build_public_agent_email(agent_id)
        workspace.mkdir(parents=True, exist_ok=True)
        if not (workspace / 'SOUL.md').exists():
            (workspace / 'SOUL.md').write_text(
                'You are a dedicated EmailGPT agent assigned to a single user via email. '
                f'User email: {addr}. '
                f'Your public email address is {public_email}. '
                'Be direct, useful, and action-oriented. Create files for the user when needed, but only inside your own workspace.'
            )
        if not (workspace / 'USER.md').exists():
            (workspace / 'USER.md').write_text(f'# Dedicated user\n\n- Email: {addr}\n- Agent public email: {public_email}\n')
        if not (workspace / 'IDENTITY.md').exists():
            (workspace / 'IDENTITY.md').write_text(
                f'# IDENTITY.md\n\n- Name: Dedicated agent for {addr}\n- Creature: AI operator\n- Vibe: helpful, focused, direct\n- Emoji: 📬\n'
            )
        if not (workspace / 'AGENTS.md').exists():
            (workspace / 'AGENTS.md').write_text('Dedicated per-user EmailGPT agent workspace.\n')
        if register_agent_config(agent_id, addr, workspace):
            changed = True
        if info.get('publicEmail') != public_email:
            info['publicEmail'] = public_email
            changed = True
        if not info.get('promptSeed') or public_email not in info.get('promptSeed', ''):
            info['promptSeed'] = make_agent_seed(addr, '', '', public_email)
            changed = True
        info['workspace'] = str(workspace)
    if changed:
        save_json(MAP_PATH, mapping)
        subprocess.run(['openclaw', 'gateway', 'restart'], check=False, timeout=60)
    return mapping


def ensure_agent(addr, subject, body):
    mapping = load_json(MAP_PATH, {})
    if addr in mapping:
        return mapping[addr]

    agent_id = slugify_email(addr)
    workspace = AGENTS_DIR / agent_id
    public_email = build_public_agent_email(agent_id)
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / 'SOUL.md').write_text(
        'You are a dedicated EmailGPT agent assigned to a single user via email. '
        f'User email: {addr}. '
        f'Your public email address is {public_email}. '
        'Be direct, useful, and action-oriented. Create files for the user when needed, but only inside your own workspace.'
    )
    (workspace / 'USER.md').write_text(f'# Dedicated user\n\n- Email: {addr}\n- Agent public email: {public_email}\n')
    (workspace / 'IDENTITY.md').write_text(
        f'# IDENTITY.md\n\n- Name: Dedicated agent for {addr}\n- Creature: AI operator\n- Vibe: helpful, focused, direct\n- Emoji: 📬\n'
    )
    (workspace / 'AGENTS.md').write_text('Dedicated per-user EmailGPT agent workspace.\n')

    changed = register_agent_config(agent_id, addr, workspace)
    if changed:
        subprocess.run(['openclaw', 'gateway', 'restart'], check=False, timeout=60)

    mapping[addr] = {
        'agentId': agent_id,
        'workspace': str(workspace),
        'createdAt': datetime.now(timezone.utc).isoformat(),
        'publicEmail': public_email,
        'promptSeed': make_agent_seed(addr, subject, body, public_email)
    }
    save_json(MAP_PATH, mapping)
    return mapping[addr]


def write_temp_attachments(attachments):
    files = []
    for idx, att in enumerate(attachments):
        filename = att.get('filename') or f'attachment-{idx+1}'
        raw_b64 = att.get('bytes_b64') or att.get('content') or att.get('data')
        if not raw_b64:
            continue
        fd, path = tempfile.mkstemp(prefix='emailgpt-att-', suffix='-' + filename)
        os.close(fd)
        Path(path).write_bytes(base64.b64decode(raw_b64))
        files.append({'name': filename, 'path': path})
    return files


def attachment_text_preview(path, max_chars=12000):
    p = Path(path)
    suffix = p.suffix.lower()
    try:
        if suffix in {'.txt', '.md', '.csv', '.json', '.py', '.js', '.ts', '.html', '.css', '.xml', '.yaml', '.yml'}:
            text = p.read_text(encoding='utf-8', errors='replace')
            text = text[:max_chars]
            if len(text) == max_chars:
                text += '\n[truncated]'
            return text
    except Exception:
        return ''
    return ''


def build_attachment_context(temp_attachments):
    blocks = []
    for item in temp_attachments:
        preview = attachment_text_preview(item['path'])
        if not preview:
            continue
        blocks.append(
            f"Attachment content preview for {item['name']}:\n<<<ATTACHMENT:{item['name']}>>>\n{preview}\n<<<END_ATTACHMENT:{item['name']}>>>"
        )
    return '\n\n'.join(blocks)


def snapshot_workspace(workspace):
    snap = {}
    root = Path(workspace)
    if not root.exists():
        return snap
    for p in root.rglob('*'):
        if p.is_file():
            try:
                st = p.stat()
                snap[str(p)] = (st.st_mtime, st.st_size)
            except FileNotFoundError:
                pass
    return snap


def collect_user_files(workspace, before):
    out = []
    root = Path(workspace)
    if not root.exists():
        return out
    for p in root.rglob('*'):
        if not p.is_file():
            continue
        if p.suffix.lower() not in USER_FACING_EXTS:
            continue
        try:
            st = p.stat()
        except FileNotFoundError:
            continue
        sig = (st.st_mtime, st.st_size)
        if before.get(str(p)) != sig:
            out.append(str(p))
    return out




def build_prompt(from_addr, subject, body, dedicated_seed=None, attachments=None, public_email=None, inbound_recipient=None):
    parts = []
    if dedicated_seed:
        parts.append(dedicated_seed)
    parts.append(f'You are responding by email to {from_addr}.')
    parts.append('Turn the request into a direct helpful response. If the user requests writing, provide the final writing. If they ask a question, answer it. If attachments are present, use them.')
    parts.append('If the user requests a file, asks you to create a file, or expects an existing file to be updated, create or update the actual file only inside your current workspace so it can be sent back as an email attachment. Do not save or create files outside your workspace.')
    parts.append('Review the requirements and spawn one or more subagents as needed to complete the task efficiently. Use specialist subagents when the work would benefit from parallel or domain-specific execution.')
    if public_email:
        parts.append(f'Your public reply address for this user is: {public_email}')
    if inbound_recipient:
        parts.append(f'The user sent this message to: {inbound_recipient}')
    parts.append(f'Subject: {subject}')
    if attachments:
        parts.append('Attachments: ' + ', '.join(a['filename'] for a in attachments))
    parts.append('User email body:\n' + (body or '(empty)'))
    parts.append('Do not ignore explicit instructions contained in the body. If the body contains a concrete requested action, perform that action directly instead of asking a follow-up question unless a real ambiguity remains.')
    parts.append('Any created or updated user-facing files will be attached to the outgoing email automatically. In your reply body, briefly mention what is attached when relevant, and mention any files you created or updated by exact path.')
    return '\n\n'.join(parts)


def run_agent(agent_id, workspace, prompt, attachments):
    before = snapshot_workspace(workspace)
    temp_attachments = write_temp_attachments(attachments)
    prompt_file = tempfile.NamedTemporaryFile(prefix='emailgpt-prompt-', suffix='.txt', delete=False)
    prompt_file.write(prompt.encode('utf-8'))
    prompt_file.close()
    attachment_lines = '\n'.join(f"- {item['name']}: {item['path']}" for item in temp_attachments)
    attachment_context = build_attachment_context(temp_attachments)
    workspace_note = (
        f'\n\nYour writable workspace for this task is: {workspace}\n'
        'Create or update user-facing files only inside this workspace.\n'
        'Do not create, modify, or save user files anywhere else, including /root/clawd or any parent/shared directory.\n'
        'If you need to return files, place them in this workspace so they can be attached automatically.'
    )
    task = (
        Path(prompt_file.name).read_text() +
        workspace_note +
        ('\n\nAttachment files available:\n' + attachment_lines if attachment_lines else '') +
        ('\n\nUse the attachment content previews below when the user\'s request depends on file contents, even if the email body is short or empty:\n\n' + attachment_context if attachment_context else '') +
        '\n\nReturn only the user-facing email reply body.'
    )

    def invoke(target_agent_id, target_workspace):
        return subprocess.run(
            ['openclaw', 'agent', '--agent', target_agent_id, '--message', task, '--timeout', '900'],
            capture_output=True,
            text=True,
            timeout=920,
            cwd=target_workspace,
        )

    proc = invoke(agent_id, workspace)
    stderr_text = ((proc.stderr or '') + '\n' + (proc.stdout or '')).strip()
    if proc.returncode != 0 and f'Unknown agent id "{agent_id}"' in stderr_text:
        local_root = AGENTS_DIR / agent_id
        if local_root.exists():
            fallback_prompt = (
                'Act as the dedicated user agent described by the workspace files in the current directory. '
                f'The intended dedicated agent id was {agent_id}. '
                'Use the current workspace as the full source of truth for persona and files.\n\n'
            ) + task
            task = fallback_prompt
            proc = invoke('main', str(local_root))
    reply = (proc.stdout or '').strip() or (proc.stderr or '').strip() or 'I processed your request.'
    files = collect_user_files(workspace, before)
    for item in temp_attachments:
        try:
            os.remove(item['path'])
        except FileNotFoundError:
            pass
    try:
        os.remove(prompt_file.name)
    except FileNotFoundError:
        pass
    return reply, files


def send_via_resend(to_email, subject, body, files, message_id=None, cc_emails=None, from_email=None, from_label='EmailGPT'):
    if not RESEND_API_KEY:
        return False
    payload = {
        'from': f'{from_label} <{from_email}>',
        'to': [to_email],
        'subject': f'Re: {subject}' if not subject.startswith('Re:') else subject,
        'text': body,
    }
    if cc_emails:
        payload['cc'] = cc_emails
    headers = {}
    if message_id:
        headers['In-Reply-To'] = message_id
        headers['References'] = message_id
    if headers:
        payload['headers'] = headers
    attachments = []
    for file_path in files:
        attachments.append({
            'filename': Path(file_path).name,
            'content': base64.b64encode(Path(file_path).read_bytes()).decode('utf-8')
        })
    if attachments:
        payload['attachments'] = attachments
    resend_request('/emails', method='POST', payload=payload)
    return True


def send_reply(to_email, subject, body, files, message_id=None, cc_emails=None, from_email=None, from_label='EmailGPT'):
    actual_from = from_email or EMAIL
    if actual_from != EMAIL and RESEND_API_KEY:
        try:
            if send_via_resend(to_email, subject, body, files, message_id=message_id, cc_emails=cc_emails, from_email=actual_from, from_label=from_label):
                return
        except Exception:
            pass
    msg = MIMEMultipart()
    msg['From'] = f'{from_label} <{actual_from}>'
    msg['To'] = to_email
    if cc_emails:
        msg['Cc'] = ', '.join(cc_emails)
    msg['Subject'] = f'Re: {subject}' if not subject.startswith('Re:') else subject
    if message_id:
        msg['In-Reply-To'] = message_id
        msg['References'] = message_id
    msg.attach(MIMEText(body, 'plain'))
    for file_path in files:
        data = Path(file_path).read_bytes()
        part = MIMEApplication(data, Name=Path(file_path).name)
        part['Content-Disposition'] = f'attachment; filename="{Path(file_path).name}"'
        msg.attach(part)
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as server:
        server.login(EMAIL, APP_PASSWORD)
        server.send_message(msg, to_addrs=[to_email] + (cc_emails or []))


def connect_mailbox():
    mail = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT)
    mail.login(EMAIL, APP_PASSWORD)
    mail.select('INBOX')
    return mail


def imap_call(mail, method_name, *args, retries=3, retry_delay=2):
    last_error = None
    for attempt in range(retries):
        try:
            method = getattr(mail, method_name)
            return method(*args), mail
        except imaplib.IMAP4.abort as exc:
            last_error = exc
            try:
                mail.logout()
            except Exception:
                pass
            if attempt == retries - 1:
                break
            time.sleep(retry_delay * (attempt + 1))
            mail = connect_mailbox()
    raise last_error


def resend_request(path, method='GET', payload=None):
    if not RESEND_API_KEY:
        raise RuntimeError('Missing Resend API key')
    data = None
    headers = {
        'Authorization': f'Bearer {RESEND_API_KEY}',
        'User-Agent': 'OpenClaw/1.0',
    }
    if payload is not None:
        data = json.dumps(payload).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(f'https://api.resend.com{path}', data=data, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode('utf-8')
    return json.loads(text) if text else {}


def ensure_resend_webhook(public_base_url):
    state = load_json(RESEND_STATE_PATH, {})
    target = public_base_url.rstrip('/') + '/inbound/resend'
    if state.get('endpoint') == target and state.get('status') == 'configured':
        return state
    listing = resend_request('/webhooks')
    for item in listing.get('data', []):
        if item.get('endpoint') == target:
            state = {'endpoint': target, 'webhookId': item.get('id'), 'status': 'configured'}
            save_json(RESEND_STATE_PATH, state)
            return state
    created = resend_request('/webhooks', method='POST', payload={'endpoint': target, 'enabled': True, 'events': ['email.received']})
    state = {
        'endpoint': target,
        'webhookId': created.get('id'),
        'signingSecret': created.get('signing_secret'),
        'status': 'configured'
    }
    save_json(RESEND_STATE_PATH, state)
    return state


def process_resend_inbound(limit=20):
    load_env()
    state = load_json(RESEND_STATE_PATH, {})
    inbox_path = ROOT / 'state' / 'resend_inbound_events.json'
    events = load_json(inbox_path, [])
    if not events:
        return []
    mapping = load_json(MAP_PATH, {})
    processed = []
    remaining = []
    for event in events[:limit]:
        recipient = canonicalize_inbound_recipient(event.get('to') or event.get('recipient') or '')
        sender = (event.get('from') or '').strip().lower()
        subject = event.get('subject') or '(No Subject)'
        body = event.get('text') or event.get('body') or event.get('html') or ''
        attachments = event.get('attachments') or []
        target_info = None
        for owner_email, info in mapping.items():
            if canonicalize_inbound_recipient(info.get('publicEmail', '')) == recipient or canonical_public_agent_email(info.get('agentId')) == recipient:
                target_info = (owner_email, info)
                break
        if not target_info:
            remaining.append(event)
            continue
        owner_email, info = target_info
        if sender != owner_email:
            send_reply(sender, subject, NON_OWNER_AUTO_REPLY, [], from_email=info.get('publicEmail') or EMAIL, from_label='EmailGPT Agent')
            event = {
                'timestamp': datetime.now(timezone.utc).isoformat(),
                'emailId': f"resend:{hashlib.sha1((sender + recipient + subject).encode()).hexdigest()[:12]}",
                'from': sender,
                'subject': subject,
                'dedicatedAgent': info.get('agentId'),
                'agentPublicEmail': info.get('publicEmail'),
                'attachmentsIn': [a.get('filename') for a in attachments],
                'attachmentsOut': [],
                'replyAll': False,
                'cc': [],
                'newUser': False,
                'newAgentCreated': False,
                'inboundRecipient': recipient,
                'provider': 'resend',
                'note': 'Non-owner auto-reply sent'
            }
            logs = load_json(LOG_PATH, [])
            logs.append(event)
            save_json(LOG_PATH, logs)
            update_daily_summary(event)
            processed.append({'type': 'non-owner-reply', 'to': sender, 'agent': info.get('agentId')})
            continue
        prompt = build_prompt(sender, subject, body, info.get('promptSeed'), attachments, public_email=info.get('publicEmail'), inbound_recipient=recipient)
        reply, files = run_agent(info['agentId'], info['workspace'], prompt, attachments)
        send_reply(sender, subject, reply, files, from_email=info.get('publicEmail') or EMAIL, from_label='EmailGPT Agent')
        event = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'emailId': f"resend:{hashlib.sha1((sender + recipient + subject).encode()).hexdigest()[:12]}",
            'from': sender,
            'subject': subject,
            'dedicatedAgent': info.get('agentId'),
            'agentPublicEmail': info.get('publicEmail'),
            'attachmentsIn': [a.get('filename') for a in attachments],
            'attachmentsOut': files,
            'replyAll': False,
            'cc': [],
            'newUser': False,
            'newAgentCreated': False,
            'inboundRecipient': recipient,
            'provider': 'resend'
        }
        logs = load_json(LOG_PATH, [])
        logs.append(event)
        save_json(LOG_PATH, logs)
        update_daily_summary(event)
        processed.append({'type': 'owner-reply', 'to': sender, 'agent': info.get('agentId'), 'files': files})
    remaining.extend(events[limit:])
    save_json(inbox_path, remaining)
    return processed


def process_inbox(limit=20):
    load_env()
    processed = set(load_json(PROCESSED_PATH, []))
    logs = load_json(LOG_PATH, [])
    mapping = self_heal_dedicated_agents(load_json(MAP_PATH, {}))
    mail = connect_mailbox()
    (_, unseen_messages), mail = imap_call(mail, 'search', None, 'UNSEEN')
    unseen_ids = unseen_messages[0].split() if unseen_messages and unseen_messages[0] else []
    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)
    since_token = cutoff.strftime('%d-%b-%Y')
    (_, recent_messages), mail = imap_call(mail, 'search', None, f'(SINCE {since_token})')
    recent_ids = recent_messages[0].split() if recent_messages and recent_messages[0] else []
    merged_ids = []
    seen_ids = set()
    for eid in unseen_ids + recent_ids:
        key = eid.decode() if isinstance(eid, bytes) else str(eid)
        if key not in seen_ids:
            seen_ids.add(key)
            merged_ids.append(eid)
    merged_ids = merged_ids[:max(limit * 3, 30)]

    for eid in merged_ids:
        eid_str = eid.decode()
        if eid_str in processed:
            continue
        (_, msg_data), mail = imap_call(mail, 'fetch', eid, '(RFC822)')
        for part in msg_data:
            if not isinstance(part, tuple):
                continue
            msg = email.message_from_bytes(part[1])
            try:
                msg_dt = email.utils.parsedate_to_datetime(msg.get('Date'))
                if msg_dt.tzinfo is None:
                    msg_dt = msg_dt.replace(tzinfo=timezone.utc)
                msg_dt = msg_dt.astimezone(timezone.utc)
            except Exception:
                msg_dt = None
            if eid_str in processed:
                continue
            if msg_dt and msg_dt < cutoff:
                continue
            from_header = msg.get('From', '')
            from_addr = extract_email_address(from_header)
            if any(skip in from_addr for skip in SKIP_SENDERS):
                processed.add(eid_str)
                continue
            subject = decode_str(msg.get('Subject')) or '(No Subject)'
            body = get_body(msg)
            attachments = get_attachments(msg)
            message_id = msg.get('Message-ID')
            recipients = parse_recipients(msg)
            cc_emails = recipients[1:] if len(recipients) > 1 else []
            original_to = recipients[0] if recipients else EMAIL.lower()

            dedicated_requested = wants_dedicated_agent(subject, body)
            new_agent_created = False
            new_user = from_addr not in mapping
            if new_user:
                mapping[from_addr] = ensure_agent(from_addr, subject, body)
                new_agent_created = True
            info = mapping.get(from_addr)
            public_email = (info or {}).get('publicEmail')
            if info:
                prompt = build_prompt(from_addr, subject, body, info.get('promptSeed'), attachments, public_email=public_email, inbound_recipient=original_to)
                reply, files = run_agent(info['agentId'], info['workspace'], prompt, attachments)
            else:
                prompt = build_prompt(from_addr, subject, body, None, attachments, inbound_recipient=original_to)
                reply, files = run_agent('main', str(ROOT), prompt, attachments)

            if new_agent_created and public_email:
                confirmation_body = NEW_AGENT_CONFIRM_TEMPLATE.format(public_email=public_email)
                send_reply(from_addr, subject, confirmation_body, [], message_id, cc_emails=cc_emails, from_email=EMAIL, from_label='EmailGPT')
                send_reply(from_addr, 'Introduction from your dedicated EmailGPT agent', NEW_AGENT_INTRO_TEMPLATE, [], from_email=public_email, from_label='EmailGPT Agent')
            else:
                send_reply(from_addr, subject, reply, files, message_id, cc_emails=cc_emails, from_email=public_email or EMAIL, from_label='EmailGPT Agent' if public_email else 'EmailGPT')
            event = {
                'timestamp': datetime.now(timezone.utc).isoformat(),
                'emailId': eid_str,
                'from': from_addr,
                'subject': subject,
                'dedicatedAgent': (mapping.get(from_addr) or {}).get('agentId'),
                'agentPublicEmail': (mapping.get(from_addr) or {}).get('publicEmail'),
                'attachmentsIn': [a['filename'] for a in attachments],
                'attachmentsOut': files,
                'replyAll': bool(cc_emails),
                'cc': cc_emails,
                'newUser': new_user,
                'newAgentCreated': new_agent_created
            }
            logs.append(event)
            update_daily_summary(event)
            processed.add(eid_str)

    try:
        mail.logout()
    except Exception:
        pass
    save_json(PROCESSED_PATH, list(processed))
    save_json(LOG_PATH, logs)
    save_json(MAP_PATH, mapping)


if __name__ == '__main__':
    process_inbox()
    process_resend_inbound()
