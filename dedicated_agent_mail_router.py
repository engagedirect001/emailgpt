#!/usr/bin/env python3
import base64
import email
import hashlib
import hmac
import imaplib
from email.header import decode_header
import json
import os
import re
import shutil
import smtplib
import subprocess
import tempfile
import time
import uuid
import urllib.request
import urllib.parse
import signal
from datetime import datetime, timezone, timedelta
from email.header import decode_header
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import getaddresses
from pathlib import Path

OPENCLAW_CLI = shutil.which('openclaw') or '/usr/bin/openclaw'

ROOT = Path('/root/emailgpt-openclaw')
OPENCLAW_HOME = Path('/root/.openclaw-emailgpt')
AGENTS_DIR = ROOT / 'agents'
MAP_PATH = ROOT / 'dedicated_agent_map.json'
PROCESSED_PATH = ROOT / 'processed_emails_v2.json'
LOG_PATH = ROOT / 'dedicated_agent_mail_log.json'
DEBUG_LOG_PATH = ROOT / 'dedicated_agent_mail_debug.log'
DAILY_SUMMARY_PATH = ROOT / 'mailbox_daily_summary.json'
ENV_GMAIL = ROOT / '.env.gmail'
ENV_RESEND = ROOT / '.env.resend'
ENV_DB = ROOT / 'backend' / '.env'
STATE_DIR = ROOT / 'state'
RESEND_STATE_PATH = STATE_DIR / 'resend_inbound_state.json'
RESEND_PROCESS_LOCK = STATE_DIR / 'resend_process.lock'
RESEND_PROCESSED_IDS_PATH = STATE_DIR / 'resend_processed_ids.json'
RESEND_INFLIGHT_IDS_PATH = STATE_DIR / 'resend_inflight_ids.json'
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
DATABASE_URL = None
DB_CONTAINER_NAME = os.environ.get('EMAILGPT_DB_CONTAINER', 'backend-db-1')
WORKER_ID = f"router:{os.uname().nodename}:{os.getpid()}"
AGENT_RUNNING_TIMEOUT_SECONDS = 240
CLAIMED_TIMEOUT_SECONDS = 300
AGENT_CLI_TIMEOUT_SECONDS = 120
AGENT_COMMUNICATE_TIMEOUT_SECONDS = 150
AGENT_EMAIL_LOCAL_SUFFIX = '+assistant'
AGENT_PUBLIC_DOMAIN = 'hireagentops.com'
NON_OWNER_AUTO_REPLY = 'This is a dedicated agent for an active user of EmailGPT. If you want your own agent then send an email requesting an agent to request@emailgpt.io . Check out more details about dedicated agents with their mailbox at EmailGPT.io'
COPIED_PARTICIPANT_FOOTER = '\n\n---\nNote: this is a dedicated agent for another user. If you want your own dedicated agent, please email request@emailgpt.io to get your own agent.'
NEW_AGENT_CONFIRM_TEMPLATE = '''A new agent is being created. You will receive the details shortly. Your new agent will reach out to you from its own email account. Please check your spam, as the new agent's email account is relatively new.

Agent email: {public_email}'''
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
USER_FACING_EXTS = {'.txt', '.md', '.pdf', '.doc', '.docx', '.csv', '.json', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.ppt', '.pptx', '.xls', '.xlsx', '.eml'}
REVIEW_WORKFLOW_AGENT_IDS = {'user-anandglider-gmail-com'}
DIRECT_MAILBOX_MONITOR_AGENT_IDS = {'user-anandglider-gmail-com'}
REVIEW_APPROVAL_PATTERNS = [
    r'\b(send|deliver|approve|go ahead|looks good|ship it|please send)\b',
    r'\buse this draft\b',
    r'\bproceed with (the )?draft\b',
]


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
    global APP_PASSWORD, IMAP_HOST, IMAP_PORT, SMTP_HOST, SMTP_PORT, RESEND_API_KEY, RESEND_DOMAIN, RESEND_DOMAIN_ID, DATABASE_URL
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

    db_env = load_env_file(ENV_DB)
    DATABASE_URL = db_env.get('DATABASE_URL') or os.environ.get('DATABASE_URL') or 'postgresql://emailgpt:emailgpt@127.0.0.1:5432/emailgpt'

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


def debug_log(message, **fields):
    rec = {
        'ts': datetime.now(timezone.utc).isoformat(),
        'message': message,
        **fields,
    }
    DEBUG_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with DEBUG_LOG_PATH.open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, default=str) + '\n')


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
        addr = canonicalize_inbound_recipient((addr or '').strip().lower())
        if not addr or addr == EMAIL.lower():
            continue
        if addr not in seen:
            seen.add(addr)
            cleaned.append(addr)
    return cleaned


def direct_mailbox_state_path(agent_id):
    return STATE_DIR / f'direct_mailbox_state_{agent_id}.json'


def direct_mailbox_config_path(agent_id):
    return AGENTS_DIR / agent_id / 'MAILBOX_CONFIG.json'


def direct_mailbox_pending_enabled(agent_id):
    return agent_id in DIRECT_MAILBOX_MONITOR_AGENT_IDS


def fetch_direct_mailbox_events(agent_id, limit=10):
    if not direct_mailbox_pending_enabled(agent_id):
        return []
    cfg_path = direct_mailbox_config_path(agent_id)
    if not cfg_path.exists():
        return []
    cfg = load_json(cfg_path, {})
    mailbox_email = cfg.get('mailboxEmail')
    if not mailbox_email:
        return []
    state_path = direct_mailbox_state_path(agent_id)
    state = load_json(state_path, {'seen': []})
    seen = set(state.get('seen') or [])
    mail = imaplib.IMAP4_SSL(cfg['imapHost'], int(cfg['imapPort']))
    mail.login(cfg['mailboxEmail'], cfg['appPassword'])
    mail.select('INBOX')
    status, data = mail.search(None, 'ALL')
    if status != 'OK':
        mail.logout()
        return []
    ids = data[0].split()[-max(limit * 5, 20):]
    events = []
    new_seen = list(seen)
    for msg_id in reversed(ids):
        typ, msg_data = mail.fetch(msg_id, '(RFC822)')
        if typ != 'OK' or not msg_data or not msg_data[0]:
            continue
        raw = msg_data[0][1]
        msg = email.message_from_bytes(raw)
        message_id = decode_str(msg.get('Message-ID', '')).strip() or f'imap-{agent_id}-{msg_id.decode()}'
        if message_id in seen:
            continue
        sender_header = decode_str(msg.get('From', ''))
        sender = extract_email_address(sender_header)
        if not sender or sender == canonicalize_inbound_recipient(mailbox_email):
            seen.add(message_id)
            new_seen.append(message_id)
            continue
        subject = decode_str(msg.get('Subject', '')) or '(No Subject)'
        body = get_body(msg)
        attachments = get_attachments(msg)
        to_header = decode_str(msg.get('To', '')) or mailbox_email
        cc_header = decode_str(msg.get('Cc', ''))
        cc_list = [addr for _, addr in getaddresses([cc_header])]
        events.append({
            'source': 'direct-imap',
            'emailId': message_id,
            'message_id': message_id,
            'from': sender,
            'to': mailbox_email,
            'recipient': mailbox_email,
            'subject': subject,
            'text': body,
            'attachments': attachments,
            'cc': cc_list,
            'participants': cc_list,
            'headers': {'to': to_header, 'cc': cc_header},
            'receivedAt': decode_str(msg.get('Date', '')),
            '_directMailboxAgentId': agent_id,
        })
        seen.add(message_id)
        new_seen.append(message_id)
        if len(events) >= limit:
            break
    mail.logout()
    state['seen'] = new_seen[-500:]
    save_json(state_path, state)
    return list(reversed(events))


def normalize_email_list(addresses):
    cleaned = []
    seen = set()
    for addr in addresses or []:
        addr = canonicalize_inbound_recipient((addr or '').strip().lower())
        if not addr or addr == EMAIL.lower():
            continue
        if addr not in seen:
            seen.add(addr)
            cleaned.append(addr)
    return cleaned


def reply_all_recipients(owner_email, sender_email, participants):
    owner = canonicalize_inbound_recipient(owner_email)
    sender = canonicalize_inbound_recipient(sender_email)
    normalized_participants = normalize_email_list(participants or [])
    to_email = sender
    cc_emails = [addr for addr in normalized_participants if addr not in {sender, owner}]
    if sender != owner and owner not in cc_emails:
        cc_emails.append(owner)
    return to_email, cc_emails


def append_copied_footer(body, sender_email, owner_email):
    sender = canonicalize_inbound_recipient(sender_email)
    owner = canonicalize_inbound_recipient(owner_email)
    if sender == owner:
        return body
    text = (body or '').strip()
    if COPIED_PARTICIPANT_FOOTER.strip() in text:
        return text
    if not text:
        return COPIED_PARTICIPANT_FOOTER.strip()
    return text + COPIED_PARTICIPANT_FOOTER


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


def stable_message_fingerprint(sender, recipient, subject, body, attachments=None):
    attachment_bits = []
    for att in normalize_attachments(attachments or []):
        attachment_bits.append('|'.join([
            att.get('filename') or '',
            str(att.get('size') or ''),
            att.get('content_type') or '',
            att.get('id') or '',
        ]))
    normalized_body = re.sub(r'\s+', ' ', body or '').strip()
    raw = json.dumps({
        'sender': (sender or '').strip().lower(),
        'recipient': canonicalize_inbound_recipient(recipient or ''),
        'subject': (subject or '').strip(),
        'body': normalized_body,
        'attachments': attachment_bits,
    }, sort_keys=True)
    return hashlib.sha1(raw.encode('utf-8')).hexdigest()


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
        'promptSeed': make_agent_seed(addr, subject, body, public_email),
        'participants': []
    }
    save_json(MAP_PATH, mapping)
    return mapping[addr]


def normalize_attachments(attachments):
    if not attachments:
        return []
    if isinstance(attachments, dict):
        if any(k in attachments for k in ('filename', 'content', 'data', 'bytes_b64', 'id')):
            attachments = [attachments]
        else:
            attachments = list(attachments.values())
    out = []
    for item in attachments:
        if isinstance(item, dict):
            out.append(item)
    return out


def write_temp_attachments(attachments):
    files = []
    for idx, att in enumerate(normalize_attachments(attachments)):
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


def eml_safe_filename(name):
    cleaned = re.sub(r'[^A-Za-z0-9._-]+', '_', name or 'message')
    cleaned = cleaned.strip('._') or 'message'
    return cleaned[:120]


def build_eml_bytes(subject, from_email, to_emails, body, cc_emails=None, attachments=None, message_id=None, references=None):
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = ', '.join(to_emails or [])
    if cc_emails:
        msg['Cc'] = ', '.join(cc_emails)
    msg['Subject'] = subject or '(No Subject)'
    msg['Date'] = email.utils.format_datetime(datetime.now(timezone.utc))
    if message_id:
        msg['Message-ID'] = message_id
    if references:
        msg['References'] = references
        msg['In-Reply-To'] = references
    msg.attach(MIMEText(body or '', 'plain', 'utf-8'))
    for att in attachments or []:
        filename = att.get('filename') or Path(att.get('path') or 'attachment').name
        if att.get('path'):
            data = Path(att['path']).read_bytes()
        else:
            raw_b64 = att.get('bytes_b64') or att.get('content') or att.get('data')
            if not raw_b64:
                continue
            data = base64.b64decode(raw_b64)
        part = MIMEApplication(data, Name=filename)
        part['Content-Disposition'] = f'attachment; filename="{filename}"'
        msg.attach(part)
    return msg.as_bytes()


def write_review_eml(workspace, basename, eml_bytes):
    out_path = Path(workspace) / basename
    out_path.write_bytes(eml_bytes)
    return str(out_path)


def is_review_workflow_agent(agent_id):
    return agent_id in REVIEW_WORKFLOW_AGENT_IDS


def approval_requested(body, subject=''):
    text = f"{subject}\n{body or ''}".lower()
    return any(re.search(pattern, text) for pattern in REVIEW_APPROVAL_PATTERNS)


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


def collect_reply_referenced_files(workspace, reply_text):
    out = []
    root = Path(workspace).resolve()
    if not root.exists() or not reply_text:
        return out
    seen = set()
    candidates = re.findall(r'`([^`]+)`', reply_text)
    candidates += re.findall(r'(/root/[^\s)]+)', reply_text)
    for raw in candidates:
        try:
            p = Path(raw).resolve()
        except Exception:
            continue
        if not p.is_file():
            continue
        if p.suffix.lower() not in USER_FACING_EXTS:
            continue
        p_str = str(p)
        if not p_str.startswith(str(root)):
            continue
        if p_str in seen:
            continue
        seen.add(p_str)
        out.append(p_str)
    return out



def build_prompt(from_addr, subject, body, dedicated_seed=None, attachments=None, public_email=None, inbound_recipient=None, participant_context=None, extra_instructions=None):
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
    if participant_context:
        parts.append(participant_context)
    if extra_instructions:
        parts.append(extra_instructions)
    parts.append(f'Subject: {subject}')
    if attachments:
        parts.append('Attachments: ' + ', '.join(a['filename'] for a in attachments))
    parts.append('User email body:\n' + (body or '(empty)'))
    parts.append('Do not ignore explicit instructions contained in the body. If the body contains a concrete requested action, perform that action directly instead of asking a follow-up question unless a real ambiguity remains.')
    parts.append('Any created or updated user-facing files will be attached to the outgoing email automatically. In your reply body, briefly mention what is attached when relevant, and mention any files you created or updated by exact path.')
    return '\n\n'.join(parts)


def run_agent(agent_id, workspace, prompt, attachments):
    before = snapshot_workspace(workspace)
    root_before = snapshot_workspace(ROOT)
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
        session_id = f"emailgpt-{target_agent_id}-{uuid.uuid4()}"
        debug_log('run_agent:invoke', targetAgentId=target_agent_id, workspace=target_workspace, promptChars=len(task), attachmentCount=len(temp_attachments), sessionId=session_id)
        start = time.time()
        cmd = [OPENCLAW_CLI, 'agent', '--agent', target_agent_id, '--session-id', session_id, '--message', task, '--timeout', str(AGENT_CLI_TIMEOUT_SECONDS)]
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=target_workspace,
            start_new_session=True,
        )
        try:
            stdout, stderr = proc.communicate(timeout=AGENT_COMMUNICATE_TIMEOUT_SECONDS)
            result = subprocess.CompletedProcess(cmd, proc.returncode, stdout, stderr)
            debug_log('run_agent:result', targetAgentId=target_agent_id, returncode=result.returncode, elapsedSec=round(time.time() - start, 3), stdoutPreview=(result.stdout or '')[:400], stderrPreview=(result.stderr or '')[:400])
            return result
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            stdout, stderr = proc.communicate()
            debug_log('run_agent:timeout', targetAgentId=target_agent_id, elapsedSec=round(time.time() - start, 3), stdoutPreview=(stdout or '')[:400], stderrPreview=(stderr or '')[:400], killedProcessGroup=True)
            raise

    try:
        target_agent_id = agent_id
        target_workspace = workspace
        if agent_id != 'main':
            local_root = AGENTS_DIR / agent_id
            if local_root.exists():
                fallback_prompt = (
                    'Act as the dedicated user agent described by the workspace files in the current directory. '
                    f'The intended dedicated agent id was {agent_id}. '
                    'Use the current workspace as the full source of truth for persona and files.\n\n'
                ) + task
                task = fallback_prompt
                target_agent_id = 'main'
                target_workspace = str(local_root)
                debug_log('run_agent:direct_workspace_fallback', originalAgentId=agent_id, workspace=target_workspace)
        proc = invoke(target_agent_id, target_workspace)
        stdout = (proc.stdout or '').strip()
        stderr = (proc.stderr or '').strip()
        if proc.returncode == 0 and stdout:
            reply = stdout
        elif proc.returncode == 0 and not stdout:
            reply = 'I processed your request.'
        else:
            debug_log('run_agent:nonzero_return_suppressed', targetAgentId=target_agent_id, workspace=target_workspace, returncode=proc.returncode, stderrPreview=stderr[:400], stdoutPreview=stdout[:400])
            reply = 'I received your request, but I hit an internal processing issue before I could prepare a proper reply. Please resend the request, and if files were expected I will make sure they are attached correctly.'
    except subprocess.TimeoutExpired:
        reply = 'I received your request and I am still processing it. Please expect a follow-up reply shortly.'
    files = collect_user_files(workspace, before)
    if not files:
        root_files = collect_user_files(ROOT, root_before)
        workspace_root = str(Path(workspace).resolve())
        root_files = [p for p in root_files if str(Path(p).resolve()).startswith(workspace_root)]
        if root_files:
            debug_log('run_agent:root_workspace_file_recovery', workspace=workspace, recoveredCount=len(root_files), files=root_files)
            files = root_files
    if not files:
        referenced_files = collect_reply_referenced_files(workspace, reply)
        if referenced_files:
            debug_log('run_agent:reply_referenced_file_recovery', workspace=workspace, recoveredCount=len(referenced_files), files=referenced_files)
            files = referenced_files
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
        return {'provider': 'resend', 'accepted': False, 'reason': 'missing_api_key'}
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
    resp = resend_request('/emails', method='POST', payload=payload)
    return {'provider': 'resend', 'accepted': True, 'response': resp}


def send_reply(to_email, subject, body, files, message_id=None, cc_emails=None, from_email=None, from_label='EmailGPT'):
    actual_from = from_email or EMAIL
    if actual_from != EMAIL and RESEND_API_KEY:
        try:
            result = send_via_resend(to_email, subject, body, files, message_id=message_id, cc_emails=cc_emails, from_email=actual_from, from_label=from_label)
            if result.get('accepted'):
                return result
        except Exception as exc:
            resend_error = str(exc)
        else:
            resend_error = None
    else:
        resend_error = None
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
    return {'provider': 'smtp', 'accepted': True, 'fallbackAfterResendError': resend_error}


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


def first_non_empty(*values):
    for value in values:
        if isinstance(value, str) and value.strip():
            return value
        if value not in (None, '', [], {}):
            return value
    return None


def first_email_value(value):
    if isinstance(value, list):
        for item in value:
            if isinstance(item, str) and item.strip():
                return item
        return ''
    if isinstance(value, str):
        return value
    return ''


def download_url_bytes(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'OpenClaw/1.0'})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def enrich_received_attachments(email_id, attachments):
    enriched = []
    for att in normalize_attachments(attachments):
        att = dict(att)
        attachment_id = att.get('id')
        if attachment_id and not first_non_empty(att.get('content'), att.get('data'), att.get('bytes_b64')):
            try:
                details = resend_request(f'/emails/receiving/{email_id}/attachments/{attachment_id}')
                payload = details.get('data') if isinstance(details, dict) and isinstance(details.get('data'), dict) else details
                download_url = payload.get('download_url') if isinstance(payload, dict) else None
                if download_url:
                    raw_bytes = download_url_bytes(download_url)
                    att['content'] = base64.b64encode(raw_bytes).decode('ascii')
                    att['content_transfer_encoding'] = 'base64'
                    att['size'] = len(raw_bytes)
                    debug_log('fetch_resend_attachment:ok', emailId=email_id, attachmentId=attachment_id, filename=att.get('filename'), size=len(raw_bytes))
            except Exception as exc:
                debug_log('fetch_resend_attachment:error', emailId=email_id, attachmentId=attachment_id, filename=att.get('filename'), error=str(exc))
        enriched.append(att)
    return enriched


def fetch_resend_email_details(email_id):
    if not email_id:
        return None
    try:
        response = resend_request(f'/emails/receiving/{email_id}')
    except Exception as exc:
        debug_log('fetch_resend_email_details:error', emailId=email_id, error=str(exc))
        return None
    payload = response.get('data') if isinstance(response, dict) and isinstance(response.get('data'), dict) else response
    if not isinstance(payload, dict):
        debug_log('fetch_resend_email_details:unexpected_payload', emailId=email_id, payloadType=type(payload).__name__)
        return None
    debug_log('fetch_resend_email_details:ok', emailId=email_id, topLevelKeys=list(payload.keys())[:50])
    attachments = enrich_received_attachments(email_id, payload.get('attachments') or payload.get('files') or [])
    return {
        'text': first_non_empty(payload.get('text'), payload.get('text_body'), payload.get('body'), payload.get('content')),
        'html': first_non_empty(payload.get('html'), payload.get('html_body')),
        'attachments': attachments,
        'from': first_non_empty(payload.get('from')),
        'to': first_non_empty(payload.get('to')),
        'subject': first_non_empty(payload.get('subject')),
        'raw': payload,
    }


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


def mark_inflight_trigger(trigger_key_str, meta=None):
    inflight = load_json(RESEND_INFLIGHT_IDS_PATH, {})
    inflight[trigger_key_str] = {'at': datetime.now(timezone.utc).isoformat(), **(meta or {})}
    save_json(RESEND_INFLIGHT_IDS_PATH, inflight)


def clear_inflight_trigger(trigger_key_str):
    inflight = load_json(RESEND_INFLIGHT_IDS_PATH, {})
    if trigger_key_str in inflight:
        del inflight[trigger_key_str]
        save_json(RESEND_INFLIGHT_IDS_PATH, inflight)


def handle_review_workflow_reply(owner_email, info, sender, subject, body, attachments, fetched, recipient, event, processing_started_at, fingerprint_key, trigger_key_str, processed_ids, job_ctx=None):
    workspace = info['workspace']
    original_subject = first_non_empty((fetched or {}).get('subject'), subject) or '(No Subject)'
    original_message_id = first_non_empty((fetched or {}).get('message_id'), (fetched or {}).get('messageId'), event.get('message_id'), event.get('messageId'))
    original_text = first_non_empty((fetched or {}).get('text'), event.get('text'))
    if original_text is None or original_text == '':
        original_text = first_non_empty((fetched or {}).get('html'), event.get('body'), event.get('html')) or ''
    review_target = canonicalize_inbound_recipient(owner_email)
    public_email = info.get('publicEmail') or EMAIL
    sender_canonical = canonicalize_inbound_recipient(sender)

    pending_path = Path(workspace) / 'pending_review.json'
    pending = load_json(pending_path, {}) if pending_path.exists() else {}

    if sender_canonical == review_target and approval_requested(body, subject):
        pending_draft = pending.get('pendingDraft')
        if pending_draft and pending_draft.get('draftEmlPath'):
            draft_path = Path(pending_draft['draftEmlPath'])
            if draft_path.exists():
                send_result = send_reply(
                    pending_draft['finalTo'],
                    pending_draft['finalSubject'],
                    pending_draft['finalBody'],
                    pending_draft.get('finalAttachmentPaths') or [],
                    message_id=pending_draft.get('originalMessageId'),
                    cc_emails=pending_draft.get('finalCc') or [],
                    from_email=pending_draft.get('mailboxFromEmail') or public_email,
                    from_label='EmailGPT Agent'
                )
                pending['lastDelivered'] = {
                    'at': datetime.now(timezone.utc).isoformat(),
                    'subject': pending_draft.get('finalSubject'),
                    'to': pending_draft.get('finalTo'),
                    'cc': pending_draft.get('finalCc') or [],
                    'sendResult': send_result,
                }
                pending['pendingDraft'] = None
                save_json(pending_path, pending)
                processed_ids[fingerprint_key] = {'status': 'approved-draft-delivered', 'subject': subject, 'at': datetime.now(timezone.utc).isoformat()}
                if trigger_key_str:
                    processed_ids[trigger_key_str] = {'status': 'approved-draft-delivered', 'subject': subject, 'at': datetime.now(timezone.utc).isoformat(), 'fingerprintKey': fingerprint_key}
                save_json(RESEND_PROCESSED_IDS_PATH, processed_ids)
                return {'type': 'approved-draft-delivered', 'to': pending_draft.get('finalTo'), 'sendResult': send_result}

    extra = (
        'This mailbox uses a review-before-send workflow. Draft the best reply for Anand to review. '
        'Do not say that you are waiting for approval. Focus on the content of the proposed response. '
        'If a supporting file is needed, create the actual file in the workspace so it can be attached.'
    )
    prompt = build_prompt(sender, original_subject, original_text, info.get('promptSeed'), attachments, public_email=public_email, inbound_recipient=recipient, extra_instructions=extra)
    reply, files = run_agent(info['agentId'], workspace, prompt, attachments)

    final_to = sender
    final_cc = []
    final_body = reply.strip()
    final_subject = original_subject
    mailbox_from_email = load_json(Path(workspace) / 'MAILBOX_CONFIG.json', {}).get('mailboxEmail') or public_email

    inbound_filename = eml_safe_filename(f'original-{original_subject}.eml')
    draft_filename = eml_safe_filename(f'draft-{original_subject}.eml')

    original_eml = build_eml_bytes(
        subject=original_subject,
        from_email=sender,
        to_emails=[mailbox_from_email],
        body=original_text,
        attachments=attachments,
        message_id=original_message_id,
    )
    draft_eml = build_eml_bytes(
        subject=('Re: ' + final_subject) if not str(final_subject).startswith('Re:') else final_subject,
        from_email=mailbox_from_email,
        to_emails=[final_to],
        body=final_body,
        cc_emails=final_cc,
        attachments=[{'filename': Path(f).name, 'path': f} for f in files],
        references=original_message_id,
    )
    inbound_eml_path = write_review_eml(workspace, inbound_filename, original_eml)
    draft_eml_path = write_review_eml(workspace, draft_filename, draft_eml)

    review_body = (
        f'An incoming email to {mailbox_from_email} has been reviewed.\n\n'
        f'Attached are two .eml files:\n'
        f'1. {Path(draft_eml_path).name} - the agent-created draft reply\n'
        f'2. {Path(inbound_eml_path).name} - the original incoming email\n\n'
        'Reply to this message and tell me to send or deliver the draft when you want me to send it from the mailbox.'
    )
    send_result = send_reply(
        review_target,
        original_subject,
        review_body,
        [draft_eml_path, inbound_eml_path],
        from_email=public_email,
        from_label='EmailGPT Agent'
    )

    pending['pendingDraft'] = {
        'savedAt': datetime.now(timezone.utc).isoformat(),
        'finalTo': final_to,
        'finalCc': final_cc,
        'finalSubject': final_subject,
        'finalBody': final_body,
        'finalAttachmentPaths': files,
        'draftEmlPath': draft_eml_path,
        'originalEmlPath': inbound_eml_path,
        'mailboxFromEmail': mailbox_from_email,
        'originalMessageId': original_message_id,
        'reviewSentResult': send_result,
        'sourceSender': sender,
    }
    save_json(pending_path, pending)
    processed_ids[fingerprint_key] = {'status': 'review-draft-sent', 'subject': subject, 'at': datetime.now(timezone.utc).isoformat(), 'sendResult': send_result}
    if trigger_key_str:
        processed_ids[trigger_key_str] = {'status': 'review-draft-sent', 'subject': subject, 'at': datetime.now(timezone.utc).isoformat(), 'sendResult': send_result, 'fingerprintKey': fingerprint_key}
    save_json(RESEND_PROCESSED_IDS_PATH, processed_ids)
    return {'type': 'review-draft-sent', 'to': review_target, 'files': [draft_eml_path, inbound_eml_path], 'sendResult': send_result}


def process_single_resend_event(event, mapping, job_ctx=None):
    def make_send_key(sender_email, subject_text, trigger_key, mode):
        return hashlib.sha1(f"{trigger_key}|{sender_email}|{subject_text}|{mode}".encode()).hexdigest()
    processed_ids = load_json(RESEND_PROCESSED_IDS_PATH, {})
    recipient = canonicalize_inbound_recipient(event.get('to') or event.get('recipient') or '')
    sender = (event.get('from') or '').strip().lower()
    subject = event.get('subject') or '(No Subject)'
    body = first_non_empty(event.get('text'), event.get('body'), event.get('html')) or ''
    attachments = normalize_attachments(event.get('attachments') or [])
    fingerprint_key = f"fingerprint:{stable_message_fingerprint(sender, recipient, subject, body, attachments)}"
    if processed_ids.get(fingerprint_key):
        debug_log('process_resend_inbound:skip_fingerprint_already_processed', subject=subject, fingerprintKey=fingerprint_key)
        return {'type': 'skipped-fingerprint-processed', 'subject': subject}
    email_id = first_non_empty(event.get('emailId'), event.get('email_id'))
    fetched = None
    if email_id:
        fetched = fetch_resend_email_details(email_id)
        if not fetched:
            debug_log('process_resend_inbound:fetch_failed_retain', emailId=email_id, subject=subject, sender=sender, recipient=recipient)
            return {'type': 'fetch-failed-retain', 'subject': subject, 'retain': True}
        recipient = canonicalize_inbound_recipient(first_email_value(first_non_empty(fetched.get('to'), recipient) or ''))
        sender = first_email_value(first_non_empty(fetched.get('from'), sender) or '').strip().lower()
        subject = first_non_empty(fetched.get('subject'), subject) or '(No Subject)'

    trigger_key_str = event.get('_triggerKey') or (first_non_empty(event.get('emailId'), event.get('email_id')) or '')
    body = first_non_empty((fetched or {}).get('text'), event.get('text'))
    if body is None or body == '':
        body = first_non_empty((fetched or {}).get('html'), event.get('body'), event.get('html')) or ''
    attachments = normalize_attachments(first_non_empty((fetched or {}).get('attachments'), event.get('attachments')) or [])
    fingerprint_key = f"fingerprint:{stable_message_fingerprint(sender, recipient, subject, body, attachments)}"
    if processed_ids.get(fingerprint_key):
        debug_log('process_resend_inbound:skip_fingerprint_already_processed', subject=subject, fingerprintKey=fingerprint_key)
        if trigger_key_str:
            processed_ids[trigger_key_str] = {'status': 'skipped-fingerprint-processed', 'subject': subject, 'at': datetime.now(timezone.utc).isoformat(), 'fingerprintKey': fingerprint_key}
            save_json(RESEND_PROCESSED_IDS_PATH, processed_ids)
        return {'type': 'skipped-fingerprint-processed', 'subject': subject}
    processing_started_at = datetime.now(timezone.utc).isoformat()
    debug_log('process_resend_inbound:event', subject=subject, sender=sender, recipient=recipient, hasAttachments=bool(attachments), bodyPreview=(body or '')[:200])

    legacy_malformed_attachments = bool(attachments) and all(
        isinstance(a, dict) and a.get('filename') and not a.get('content') and not a.get('path') and a.get('id')
        for a in attachments
    )
    trigger_key_str = event.get('_triggerKey') or (first_non_empty(event.get('emailId'), event.get('email_id')) or '')
    if not body and legacy_malformed_attachments:
        debug_log('process_resend_inbound:drop_legacy_malformed_event', subject=subject, sender=sender, recipient=recipient)
        if trigger_key_str:
            processed_ids[trigger_key_str] = {'status': 'dropped-legacy-malformed', 'subject': subject, 'at': datetime.now(timezone.utc).isoformat()}
            save_json(RESEND_PROCESSED_IDS_PATH, processed_ids)
        return {'type': 'dropped-legacy-malformed', 'subject': subject}

    target_info = None
    sender_canonical = canonicalize_inbound_recipient(sender)
    direct_agent_id = event.get('_directMailboxAgentId')
    if direct_agent_id:
        for owner_email, info in mapping.items():
            if info.get('agentId') == direct_agent_id:
                target_info = (owner_email, info)
                break
    if not target_info:
        for owner_email, info in mapping.items():
            if canonicalize_inbound_recipient(info.get('publicEmail', '')) == recipient or canonical_public_agent_email(info.get('agentId')) == recipient:
                target_info = (owner_email, info)
                break
            participants = normalize_email_list(info.get('participants') or [])
            if sender_canonical in participants and (canonicalize_inbound_recipient(info.get('publicEmail', '')) == recipient or canonical_public_agent_email(info.get('agentId')) == recipient):
                target_info = (owner_email, info)
                break
    if not target_info:
        debug_log('process_resend_inbound:no_target', subject=subject, recipient=recipient)
        return {'type': 'no-target', 'subject': subject, 'retain': True}

    owner_email, info = target_info
    participants = normalize_email_list(info.get('participants') or [])
    sender_is_owner = sender_canonical == canonicalize_inbound_recipient(owner_email)
    sender_is_known_participant = sender_canonical in participants
    if direct_agent_id:
        sender_is_known_participant = True
    if not sender_is_owner and not sender_is_known_participant:
        debug_log('process_resend_inbound:non_owner_autoreply', subject=subject, sender=sender, owner=owner_email)
        send_key = make_send_key(sender, subject, trigger_key_str or subject, 'non-owner-autoreply')
        if job_ctx:
            existing_send = db_send_record_get(send_key)
            if existing_send and existing_send.get('status') == 'sent':
                debug_log('process_resend_inbound:skip_send_db_already_sent', subject=subject, sendKey=send_key)
                return {'type': 'skipped-db-already-sent', 'subject': subject}
            db_update_job_phase(job_ctx['job_id'], 'sending')
            db_record_attempt(job_ctx['job_id'], job_ctx['attempt_number'], phase='sending', metadata={'subject': subject, 'mode': 'non-owner-autoreply', 'sendKey': send_key}, claim_token=job_ctx.get('claim_token'))
            db_send_record_start(job_ctx['job_id'], send_key, 'resend-or-smtp', sender, subject)
        latest_processed_ids = load_json(RESEND_PROCESSED_IDS_PATH, {})
        if trigger_key_str and latest_processed_ids.get(trigger_key_str):
            debug_log('process_resend_inbound:skip_send_already_processed', subject=subject, triggerKey=trigger_key_str)
            return {'type': 'skipped-already-processed-before-send', 'subject': subject}
        try:
            send_result = send_reply(sender, subject, NON_OWNER_AUTO_REPLY, [], from_email=info.get('publicEmail') or EMAIL, from_label='EmailGPT Agent')
            if job_ctx:
                db_send_record_finish(send_key, 'sent', result=send_result)
        except Exception as exc:
            if job_ctx:
                db_send_record_finish(send_key, 'failed', error=str(exc))
            raise
        reply_sent_at = datetime.now(timezone.utc).isoformat()
        log_event = {
            'timestamp': reply_sent_at,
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
            'note': 'Non-owner auto-reply sent',
            'webhookReceivedAt': event.get('receivedAt'),
            'processingStartedAt': processing_started_at,
            'replySentAt': reply_sent_at,
            'sendResult': send_result
        }
        logs = load_json(LOG_PATH, [])
        logs.append(log_event)
        save_json(LOG_PATH, logs)
        update_daily_summary(log_event)
        processed_ids[fingerprint_key] = {'status': 'non-owner-reply', 'subject': subject, 'at': reply_sent_at}
        if trigger_key_str:
            processed_ids[trigger_key_str] = {'status': 'non-owner-reply', 'subject': subject, 'at': reply_sent_at, 'fingerprintKey': fingerprint_key}
        save_json(RESEND_PROCESSED_IDS_PATH, processed_ids)
        return {'type': 'non-owner-reply', 'to': sender, 'agent': info.get('agentId')}

    inbound_participants = normalize_email_list(event.get('cc') or event.get('ccEmails') or event.get('participants') or (((event.get('headers') or {}) if isinstance(event.get('headers'), dict) else {}).get('cc')) or [])
    merged_participants = normalize_email_list(participants + inbound_participants)
    if sender_is_known_participant and sender_canonical not in merged_participants:
        merged_participants.append(sender_canonical)
    if merged_participants != participants:
        info['participants'] = merged_participants
        mapping[owner_email] = info
        save_json(MAP_PATH, mapping)

    participant_context = ''
    if merged_participants:
        participant_context = 'Other copied participants on this thread: ' + ', '.join(merged_participants)

    if is_review_workflow_agent(info.get('agentId')):
        return handle_review_workflow_reply(owner_email, info, sender, subject, body, attachments, fetched, recipient, event, processing_started_at, fingerprint_key, trigger_key_str, processed_ids, job_ctx=job_ctx)

    if job_ctx:
        db_update_job_phase(job_ctx['job_id'], 'agent_running')
        db_record_attempt(job_ctx['job_id'], job_ctx['attempt_number'], phase='agent_running', metadata={'subject': subject, 'agentId': info.get('agentId')}, claim_token=job_ctx.get('claim_token'))
    debug_log('process_resend_inbound:run_agent_start', subject=subject, agentId=info.get('agentId'), workspace=info.get('workspace'))
    prompt = build_prompt(sender, subject, body, info.get('promptSeed'), attachments, public_email=info.get('publicEmail'), inbound_recipient=recipient, participant_context=participant_context)
    reply, files = run_agent(info['agentId'], info['workspace'], prompt, attachments)
    reply = append_copied_footer(reply, sender, owner_email)
    debug_log('process_resend_inbound:run_agent_done', subject=subject, replyPreview=(reply or '')[:200], fileCount=len(files))
    latest_processed_ids = load_json(RESEND_PROCESSED_IDS_PATH, {})
    if trigger_key_str and latest_processed_ids.get(trigger_key_str):
        debug_log('process_resend_inbound:skip_send_already_processed', subject=subject, triggerKey=trigger_key_str)
        return {'type': 'skipped-already-processed-before-send', 'subject': subject, 'files': files}
    send_key = make_send_key(sender, subject, trigger_key_str or subject, 'owner-reply')
    if job_ctx:
        existing_send = db_send_record_get(send_key)
        if existing_send and existing_send.get('status') == 'sent':
            debug_log('process_resend_inbound:skip_send_db_already_sent', subject=subject, sendKey=send_key)
            return {'type': 'skipped-db-already-sent', 'subject': subject, 'files': files}
        db_update_job_phase(job_ctx['job_id'], 'sending')
        db_record_attempt(job_ctx['job_id'], job_ctx['attempt_number'], phase='sending', metadata={'subject': subject, 'fileCount': len(files), 'sendKey': send_key}, claim_token=job_ctx.get('claim_token'))
        db_send_record_start(job_ctx['job_id'], send_key, 'resend-or-smtp', sender, subject)
    to_email, cc_emails = reply_all_recipients(owner_email, sender, merged_participants)
    try:
        send_result = send_reply(to_email, subject, reply, files, cc_emails=cc_emails, from_email=info.get('publicEmail') or EMAIL, from_label='EmailGPT Agent')
        if job_ctx:
            db_send_record_finish(send_key, 'sent', result=send_result)
    except Exception as exc:
        if job_ctx:
            db_send_record_finish(send_key, 'failed', error=str(exc))
        raise
    debug_log('process_resend_inbound:send_done', subject=subject, sendResult=send_result)
    reply_sent_at = datetime.now(timezone.utc).isoformat()
    log_event = {
        'timestamp': reply_sent_at,
        'emailId': f"resend:{hashlib.sha1((sender + recipient + subject).encode()).hexdigest()[:12]}",
        'from': sender,
        'subject': subject,
        'dedicatedAgent': info.get('agentId'),
        'agentPublicEmail': info.get('publicEmail'),
        'attachmentsIn': [a.get('filename') for a in attachments],
        'attachmentsOut': files,
        'replyAll': bool(cc_emails),
        'cc': cc_emails,
        'newUser': False,
        'newAgentCreated': False,
        'inboundRecipient': recipient,
        'provider': 'resend',
        'webhookReceivedAt': event.get('receivedAt'),
        'processingStartedAt': processing_started_at,
        'replySentAt': reply_sent_at,
        'sendResult': send_result
    }
    logs = load_json(LOG_PATH, [])
    logs.append(log_event)
    save_json(LOG_PATH, logs)
    update_daily_summary(log_event)
    processed_ids[fingerprint_key] = {'status': 'owner-reply', 'subject': subject, 'at': reply_sent_at, 'sendResult': send_result}
    if trigger_key_str:
        processed_ids[trigger_key_str] = {'status': 'owner-reply', 'subject': subject, 'at': reply_sent_at, 'sendResult': send_result, 'fingerprintKey': fingerprint_key}
    save_json(RESEND_PROCESSED_IDS_PATH, processed_ids)
    return {'type': 'owner-reply', 'to': sender, 'agent': info.get('agentId'), 'files': files}


def db_fetch_json_rows(sql, params=None):
    payload = json.dumps(params or []).replace("'", "''")
    query = f"WITH args AS (SELECT '{payload}'::jsonb AS p) {sql}"
    proc = subprocess.run(
        [
            'docker', 'exec', '-i', DB_CONTAINER_NAME,
            'psql', '-U', 'emailgpt', '-d', 'emailgpt',
            '-X', '-A', '-t', '-F', '\t', '-f', '-'
        ],
        input=query,
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"psql query failed: {proc.stderr.strip()}")
    rows = []
    for line in (proc.stdout or '').splitlines():
        line = line.strip()
        if not line:
            continue
        if not (line.startswith('{') or line.startswith('[') or line.startswith('"')):
            continue
        rows.append(json.loads(line))
    return rows


def db_exec(sql, params=None):
    payload = json.dumps(params or []).replace("'", "''")
    query = f"WITH args AS (SELECT '{payload}'::jsonb AS p) {sql}"
    proc = subprocess.run(
        [
            'docker', 'exec', '-i', DB_CONTAINER_NAME,
            'psql', '-U', 'emailgpt', '-d', 'emailgpt',
            '-X', '-v', 'ON_ERROR_STOP=1', '-f', '-'
        ],
        input=query,
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"psql exec failed: {proc.stderr.strip()}")
    return proc.stdout


def sql_text_literal(value):
    if value is None:
        return 'NULL'
    return "'" + str(value).replace("'", "''") + "'"


def sql_jsonb_literal(value):
    return "'" + json.dumps(value).replace("'", "''") + "'::jsonb"


def resend_trigger_key_for_event(event):
    trigger_key = first_non_empty(event.get('emailId'), event.get('email_id'))
    if trigger_key:
        return trigger_key if isinstance(trigger_key, str) else json.dumps(trigger_key, sort_keys=True)
    fingerprint = stable_message_fingerprint(
        event.get('from') or '',
        event.get('to') or event.get('recipient') or '',
        event.get('subject') or '(No Subject)',
        first_non_empty(event.get('text'), event.get('body'), event.get('html')) or '',
        event.get('attachments') or [],
    )
    return f"fingerprint:{fingerprint}"


def prune_resend_queue(events, processed_ids=None):
    processed_ids = processed_ids or load_json(RESEND_PROCESSED_IDS_PATH, {})
    kept = []
    seen_trigger_keys = set()
    dropped = []
    for event in events:
        trigger_key_str = resend_trigger_key_for_event(event)
        if processed_ids.get(trigger_key_str):
            dropped.append({'reason': 'already-processed', 'subject': event.get('subject') or '(No Subject)', 'triggerKey': trigger_key_str})
            continue
        if trigger_key_str in seen_trigger_keys:
            dropped.append({'reason': 'duplicate', 'subject': event.get('subject') or '(No Subject)', 'triggerKey': trigger_key_str})
            continue
        seen_trigger_keys.add(trigger_key_str)
        event['_triggerKey'] = trigger_key_str
        kept.append(event)
    return kept, dropped


def merge_queue_with_disk(inbox_path, desired_events, processed_ids=None):
    processed_ids = processed_ids or load_json(RESEND_PROCESSED_IDS_PATH, {})
    disk_events = load_json(inbox_path, [])
    desired_keys = {resend_trigger_key_for_event(event) for event in desired_events}
    merged = list(desired_events)
    for event in disk_events:
        key = resend_trigger_key_for_event(event)
        if processed_ids.get(key):
            continue
        if key in desired_keys:
            continue
        merged.append(event)
        desired_keys.add(key)
    latest_processed_ids = load_json(RESEND_PROCESSED_IDS_PATH, processed_ids)
    pruned, _ = prune_resend_queue(merged, processed_ids=latest_processed_ids)
    save_json(inbox_path, pruned)
    return pruned


def process_resend_inbound(limit=20):
    load_env()
    state = load_json(RESEND_STATE_PATH, {})
    inbox_path = ROOT / 'state' / 'resend_inbound_events.json'
    mapping = load_json(MAP_PATH, {})
    direct_events = []
    for owner_email, info in mapping.items():
        agent_id = info.get('agentId')
        if agent_id in DIRECT_MAILBOX_MONITOR_AGENT_IDS:
            try:
                direct_events.extend(fetch_direct_mailbox_events(agent_id, limit=limit))
            except Exception as exc:
                debug_log('direct_mailbox:fetch_failed', agentId=agent_id, error=str(exc))
    queued_events = load_json(inbox_path, [])
    events = direct_events + queued_events
    debug_log('process_resend_inbound:start', limit=limit, queued=len(queued_events), directQueued=len(direct_events), total=len(events))
    if not events:
        return []
    processed = []
    remaining = []
    processed_ids = load_json(RESEND_PROCESSED_IDS_PATH, {})

    deduped_events, dropped = prune_resend_queue(events, processed_ids=processed_ids)
    for item in dropped:
        if item['reason'] == 'already-processed':
            debug_log('process_resend_inbound:drop_already_processed_trigger', subject=item['subject'], triggerKey=item['triggerKey'])
            processed.append({'type': 'dropped-already-processed-trigger', 'subject': item['subject']})
        else:
            debug_log('process_resend_inbound:drop_duplicate_trigger', subject=item['subject'], triggerKey=item['triggerKey'])
            processed.append({'type': 'dropped-duplicate-trigger', 'subject': item['subject']})

    if len(deduped_events) != len(events):
        merge_queue_with_disk(inbox_path, deduped_events, processed_ids=processed_ids)
        events = load_json(inbox_path, [])

    batch_events = events[:limit]
    tail_events = events[limit:]
    for idx, event in enumerate(batch_events):
        trigger_key_str = event.get('_triggerKey') or ''
        if trigger_key_str:
            mark_inflight_trigger(trigger_key_str, {'subject': event.get('subject') or '(No Subject)'})
        try:
            result = process_single_resend_event(event, mapping)
        finally:
            if trigger_key_str:
                clear_inflight_trigger(trigger_key_str)
        if result.get('retain'):
            remaining.append(event)
        else:
            merge_queue_with_disk(inbox_path, remaining + batch_events[idx + 1:] + tail_events, processed_ids=processed_ids)
        processed.append(result)
        current_queue = remaining + batch_events[idx + 1:] + tail_events
        merge_queue_with_disk(inbox_path, current_queue, processed_ids=processed_ids)
    merge_queue_with_disk(inbox_path, remaining + tail_events, processed_ids=processed_ids)
    debug_log('process_resend_inbound:done', processedCount=len(processed), remainingCount=len(remaining))
    return processed


def db_recover_stale_jobs():
    recover_sql = f"""
    UPDATE inbound_jobs
    SET status = 'retry',
        phase = 'recovered_stale',
        phase_started_at = NOW(),
        last_error = 'stale job recovered for retry',
        available_at = NOW(),
        claim_token = NULL,
        claimed_by = NULL,
        updated_at = NOW()
    WHERE (
        status = 'claimed' AND claimed_at < NOW() - INTERVAL '{CLAIMED_TIMEOUT_SECONDS} seconds'
    ) OR (
        phase = 'agent_running' AND phase_started_at < NOW() - INTERVAL '{AGENT_RUNNING_TIMEOUT_SECONDS} seconds'
    )
    RETURNING row_to_json(inbound_jobs.*)::text;
    """
    rows = db_fetch_json_rows(recover_sql)
    recovered = [json.loads(row) if isinstance(row, str) else row for row in rows]
    for job in recovered:
        attempt_number = job.get('attempts_count') or 0
        db_record_attempt(
            job.get('id'),
            attempt_number,
            phase='interrupted',
            metadata={'recoveredAt': datetime.now(timezone.utc).isoformat(), 'reason': 'stale timeout recovery'},
            success=False,
            error='stale timeout recovery',
            finished=True,
            claim_token=None,
        )
        debug_log('db_recover_stale_jobs:requeued', jobId=job.get('id'), subject=job.get('subject'), providerEmailId=job.get('provider_email_id'), previousAttempt=attempt_number)
    return recovered


def db_claim_inbound_jobs(limit=10):
    db_recover_stale_jobs()
    claim_token = str(uuid.uuid4())
    sql = f"""
    , claimed AS (
      SELECT id
      FROM inbound_jobs
      WHERE status IN ('queued', 'retry')
        AND available_at <= NOW()
      ORDER BY created_at
      LIMIT {int(limit)}
      FOR UPDATE SKIP LOCKED
    ), updated AS (
      UPDATE inbound_jobs j
      SET status = 'claimed',
          claimed_at = NOW(),
          claim_token = '{claim_token}'::uuid,
          claimed_by = '{WORKER_ID.replace("'", "''")}',
          phase = 'claimed',
          phase_started_at = NOW(),
          attempts_count = attempts_count + 1,
          updated_at = NOW()
      FROM claimed
      WHERE j.id = claimed.id
      RETURNING row_to_json(j.*)::text
    )
    SELECT * FROM updated;
    """
    rows = db_fetch_json_rows(sql)
    normalized = [json.loads(row) if isinstance(row, str) else row for row in rows]
    for job in normalized:
        db_record_attempt(job.get('id'), job.get('attempts_count') or 0, phase='claimed', metadata={'claimedBy': WORKER_ID, 'claimToken': job.get('claim_token')})
    return normalized


def db_record_attempt(job_id, attempt_number, phase=None, metadata=None, success=None, error=None, finished=False, claim_token=None):
    phase_sql = 'NULL' if phase is None else f"'{phase.replace("'", "''")}'"
    success_sql = 'NULL' if success is None else ('TRUE' if success else 'FALSE')
    error_sql = 'NULL' if error is None else sql_text_literal(error)
    claim_sql = 'NULL' if not claim_token else f"'{claim_token}'::uuid"
    finished_sql = 'NOW()' if finished else 'NULL'
    db_exec(f"""
      INSERT INTO inbound_job_attempts (job_id, attempt_number, worker_id, claim_token, phase, success, error, metadata, finished_at)
      VALUES ('{job_id}'::uuid, {int(attempt_number)}, '{WORKER_ID.replace("'", "''")}', {claim_sql}, {phase_sql}, {success_sql}, {error_sql}, {sql_jsonb_literal(metadata or {})}, {finished_sql})
      ON CONFLICT (job_id, attempt_number)
      DO UPDATE SET
        worker_id = EXCLUDED.worker_id,
        claim_token = COALESCE(EXCLUDED.claim_token, inbound_job_attempts.claim_token),
        phase = COALESCE(EXCLUDED.phase, inbound_job_attempts.phase),
        success = COALESCE(EXCLUDED.success, inbound_job_attempts.success),
        error = COALESCE(EXCLUDED.error, inbound_job_attempts.error),
        metadata = inbound_job_attempts.metadata || EXCLUDED.metadata,
        finished_at = COALESCE(EXCLUDED.finished_at, inbound_job_attempts.finished_at);
    """)


def db_update_job_phase(job_id, phase, extra_result=None, status=None, last_error=None, available_delay_seconds=None):
    assignments = [
        f"phase = '{phase.replace("'", "''")}'",
        "phase_started_at = NOW()",
        "updated_at = NOW()",
    ]
    if status:
        assignments.append(f"status = {sql_text_literal(status)}")
    if last_error is not None:
        assignments.append(f"last_error = {sql_text_literal(last_error)}")
    if extra_result is not None:
        assignments.append(f"result = {sql_jsonb_literal(extra_result)}")
    if available_delay_seconds is not None:
        assignments.append(f"available_at = NOW() + INTERVAL '{int(available_delay_seconds)} seconds'")
    db_exec(f"UPDATE inbound_jobs SET {', '.join(assignments)} WHERE id = '{job_id}'::uuid;")


def db_send_record_get(send_key):
    rows = db_fetch_json_rows(f"SELECT row_to_json(t)::text FROM (SELECT * FROM outbound_send_records WHERE send_key = '{send_key.replace("'", "''")}' LIMIT 1) t;")
    if not rows:
        return None
    row = rows[0]
    return json.loads(row) if isinstance(row, str) else row


def db_send_record_start(job_id, send_key, provider, recipient_email, subject):
    db_exec(f"""
      INSERT INTO outbound_send_records (inbound_job_id, send_key, provider, status, recipient_email, subject)
      VALUES ('{job_id}'::uuid, {sql_text_literal(send_key)}, {sql_text_literal(provider)}, 'sending', {sql_text_literal(recipient_email)}, {sql_text_literal(subject)})
      ON CONFLICT (send_key) DO NOTHING;
    """)
    return db_send_record_get(send_key)


def db_send_record_finish(send_key, status, result=None, error=None):
    assignments = [
        f"status = {sql_text_literal(status)}",
        "updated_at = NOW()",
    ]
    if status == 'sent':
        assignments.append('sent_at = NOW()')
    if result is not None:
        assignments.append(f"result = {sql_jsonb_literal(result)}")
    if error is not None:
        assignments.append(f"error = {sql_text_literal(error)}")
    db_exec(f"UPDATE outbound_send_records SET {', '.join(assignments)} WHERE send_key = {sql_text_literal(send_key)}")


def db_process_resend_jobs(limit=10):
    load_env()
    jobs = db_claim_inbound_jobs(limit=limit)
    if not jobs:
        return []
    mapping = load_json(MAP_PATH, {})
    processed = []
    for job in jobs:
        payload = job.get('payload') or {}
        event = payload if isinstance(payload, dict) else {}
        event['_triggerKey'] = first_non_empty(event.get('emailId'), event.get('email_id')) or (job.get('provider_email_id') or '')
        job_id = job.get('id')
        attempt_number = job.get('attempts_count') or 0
        claim_token = job.get('claim_token')
        try:
            db_update_job_phase(job_id, 'fetching')
            db_record_attempt(job_id, attempt_number, phase='fetching', metadata={'subject': job.get('subject')}, claim_token=claim_token)
            result = process_single_resend_event(event, mapping, job_ctx={'job_id': job_id, 'attempt_number': attempt_number, 'claim_token': claim_token})
            if result.get('retain'):
                db_update_job_phase(job_id, 'retry_wait', status='retry', last_error=result.get('type'), available_delay_seconds=120)
                db_record_attempt(job_id, attempt_number, phase='retry_wait', metadata={'resultType': result.get('type')}, success=False, error=result.get('type'), finished=True, claim_token=claim_token)
            else:
                db_update_job_phase(job_id, 'sent', extra_result=result)
                db_record_attempt(job_id, attempt_number, phase='sent', metadata={'resultType': result.get('type')}, success=True, claim_token=claim_token)
                db_update_job_phase(job_id, 'completed', status='completed', extra_result=result)
                db_record_attempt(job_id, attempt_number, phase='completed', metadata={'resultType': result.get('type')}, success=True, finished=True, claim_token=claim_token)
            processed.append(result)
        except Exception as exc:
            debug_log('db_process_resend_jobs:error', jobId=job_id, error=str(exc), subject=job.get('subject'))
            db_update_job_phase(job_id, 'failed', status='retry', last_error=str(exc), available_delay_seconds=300)
            db_record_attempt(job_id, attempt_number, phase='failed', metadata={'subject': job.get('subject')}, success=False, error=str(exc), finished=True, claim_token=claim_token)
            processed.append({'type': 'error', 'subject': job.get('subject'), 'error': str(exc), 'retain': True})
    return processed


def process_resend_inbound_with_lock(limit=20):
    RESEND_PROCESS_LOCK.parent.mkdir(parents=True, exist_ok=True)
    lock_fd = os.open(str(RESEND_PROCESS_LOCK), os.O_CREAT | os.O_RDWR, 0o644)
    try:
        import fcntl
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        os.close(lock_fd)
        return {'status': 'busy', 'processed': []}
    try:
        processed = process_resend_inbound(limit=limit)
        return {'status': 'ok', 'processed': processed}
    finally:
        try:
            import fcntl
            fcntl.flock(lock_fd, fcntl.LOCK_UN)
        finally:
            os.close(lock_fd)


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
                existing_participants = normalize_email_list((info or {}).get('participants') or [])
                merged_participants = normalize_email_list(existing_participants + cc_emails)
                if merged_participants != existing_participants:
                    info['participants'] = merged_participants
                    mapping[from_addr] = info
                participant_context = ''
                if merged_participants:
                    participant_context = 'Other copied participants on this thread: ' + ', '.join(merged_participants)
                prompt = build_prompt(from_addr, subject, body, info.get('promptSeed'), attachments, public_email=public_email, inbound_recipient=original_to, participant_context=participant_context)
                reply, files = run_agent(info['agentId'], info['workspace'], prompt, attachments)
            else:
                prompt = build_prompt(from_addr, subject, body, None, attachments, inbound_recipient=original_to)
                reply, files = run_agent('main', str(ROOT), prompt, attachments)

            if new_agent_created and public_email:
                confirmation_body = NEW_AGENT_CONFIRM_TEMPLATE.format(public_email=public_email)
                send_reply(from_addr, subject, confirmation_body, [], message_id, cc_emails=cc_emails, from_email=EMAIL, from_label='EmailGPT')
                intro_body = append_copied_footer(NEW_AGENT_INTRO_TEMPLATE, from_addr, from_addr)
                send_reply(from_addr, 'Introduction from your dedicated EmailGPT agent', intro_body, [], cc_emails=cc_emails, from_email=public_email, from_label='EmailGPT Agent')
            else:
                reply = append_copied_footer(reply, from_addr, from_addr)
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
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'resend-only':
        db_process_resend_jobs(limit=10)
        legacy_queue = load_json(ROOT / 'state' / 'resend_inbound_events.json', [])
        if legacy_queue:
            process_resend_inbound_with_lock()
    else:
        process_inbox()
        db_process_resend_jobs(limit=10)
        legacy_queue = load_json(ROOT / 'state' / 'resend_inbound_events.json', [])
        if legacy_queue:
            process_resend_inbound()
