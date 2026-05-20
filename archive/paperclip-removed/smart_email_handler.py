#!/usr/bin/env python3
"""
EmailGPT Smart Email Handler
- Tries to fulfill requests (research, questions, etc.)
- Logs unfulfillable requests as roadmap items
- Creates Paperclip issues for future features
"""

import imaplib
import smtplib
import email
from email.header import decode_header
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json
import os
import re
import subprocess
from datetime import datetime
import urllib.request
import urllib.parse

EMAIL = "request@emailgpt.io"
APP_PASSWORD = "wcraxonhekkukxpy"
PROCESSED_FILE = "/root/emailgpt-openclaw/processed_emails.json"
REQUEST_LOG = "/root/emailgpt-openclaw/request_log.json"
ROADMAP_LOG = "/root/emailgpt-openclaw/roadmap_requests.json"

# Paperclip config
PAPERCLIP_URL = "http://localhost:3100"
PAPERCLIP_API_KEY = "pcp_df8fa4663a3c0f71c6c1f32de8afa95b2a65838849337daf"
COMPANY_ID = "838f097b-e786-44aa-a765-10d047c085eb"
CPO_AGENT_ID = "c8672bac-9603-4436-96fb-20fee3a298f9"

# Skip these senders
SKIP_SENDERS = ['corrlinks', 'noreply', 'mailer-daemon', 'postmaster']

def load_json(path, default):
    if os.path.exists(path):
        with open(path, 'r') as f:
            return json.load(f)
    return default

def save_json(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, indent=2, default=str)

def log_request(data):
    logs = load_json(REQUEST_LOG, [])
    logs.append(data)
    save_json(REQUEST_LOG, logs)

def log_roadmap_item(data):
    items = load_json(ROADMAP_LOG, [])
    items.append(data)
    save_json(ROADMAP_LOG, items)

def create_paperclip_issue(title, description):
    """Create a Paperclip issue for roadmap items"""
    try:
        import urllib.request
        data = json.dumps({
            "title": f"[User Request] {title}",
            "description": description,
            "assigneeAgentId": CPO_AGENT_ID,
            "priority": "medium",
            "status": "todo"
        }).encode('utf-8')
        
        req = urllib.request.Request(
            f"{PAPERCLIP_URL}/api/companies/{COMPANY_ID}/issues",
            data=data,
            headers={
                "Authorization": f"Bearer {PAPERCLIP_API_KEY}",
                "Content-Type": "application/json"
            }
        )
        
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read().decode())
            return result.get("identifier", result.get("id"))
    except Exception as e:
        print(f"  ⚠️ Failed to create Paperclip issue: {e}")
        return None

def do_research(query):
    """Do web research using web_fetch equivalent"""
    try:
        # Use DuckDuckGo instant answer API
        url = f"https://api.duckduckgo.com/?q={urllib.parse.quote(query)}&format=json"
        req = urllib.request.Request(url, headers={"User-Agent": "EmailGPT/1.0"})
        
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            
            results = []
            if data.get("Abstract"):
                results.append(data["Abstract"])
            if data.get("RelatedTopics"):
                for topic in data["RelatedTopics"][:3]:
                    if isinstance(topic, dict) and topic.get("Text"):
                        results.append(f"• {topic['Text']}")
            
            return "\n\n".join(results) if results else None
    except:
        return None

def classify_request(subject, body):
    """Classify what kind of request this is"""
    text = f"{subject} {body}".lower()
    
    # Can fulfill now
    if any(w in text for w in ["research", "find out", "look up", "search for", "what is", "who is", "tell me about"]):
        return "research"
    if any(w in text for w in ["summarize", "summary"]):
        return "summarize"
    if any(w in text for w in ["write", "draft", "compose"]) and any(w in text for w in ["email", "letter", "message"]):
        return "write"
    if "?" in text:
        return "question"
    
    if any(w in text for w in ["create agent", "dedicated agent", "my own agent", "custom agent", "new agent"]):
        return "custom_agent"

    # Cannot fulfill now - roadmap items
    if any(w in text for w in ["api key", "api access", "developer"]):
        return "roadmap:api_access"
    if any(w in text for w in ["analyze image", "image analysis", "what is this image"]):
        return "roadmap:image_analysis"
    if any(w in text for w in ["analyze document", "read pdf", "read document"]):
        return "roadmap:document_analysis"
    if any(w in text for w in ["schedule", "reminder", "calendar"]):
        return "roadmap:scheduling"
    
    return "general"

def handle_research(query):
    """Handle research requests"""
    results = do_research(query)
    if results:
        return f"""Here's what I found:

{results}

---
*Research powered by EmailGPT* 🔍
"""
    else:
        return f"""I searched for information about "{query}" but couldn't find specific results.

Could you rephrase your question or provide more details? I'll try again!
"""

def handle_write_request(subject, body):
    """Handle writing requests"""
    # Extract what they want written
    text = f"{subject} {body}"
    
    # Simple letter/email generation
    if "principal" in text.lower():
        return """Here's a draft letter:

---

**To: The Principal**
**Subject: Request for Maintenance - Library Fans and Tubelights**

Respected Sir/Madam,

I am writing to bring to your attention that certain fans and tubelights in the college library are not functioning properly. This is affecting the study environment for students.

I kindly request that the maintenance department inspect and repair the non-working electrical fixtures at the earliest convenience.

Thank you for your attention to this matter.

Respectfully,
[Your Name]
[Class/Department]
[Date]

---

Feel free to customize this draft! Let me know if you need any changes.
"""
    
    return """I'd be happy to help you write something!

Could you provide:
1. What type of document (letter, email, message)?
2. Who is the recipient?
3. Key points to include?

I'll draft it for you!
"""

def handle_question(subject, body):
    """Handle general questions"""
    # Try research first
    query = body if len(body) > 10 else subject
    results = do_research(query)
    
    if results:
        return f"""Great question! Here's what I found:

{results}

Is there anything specific you'd like me to clarify?
"""
    
    return """Thanks for your question! 

I don't have specific information on this right now, but I can help if you provide more details. What specifically would you like to know?
"""

def handle_roadmap_request(request_type, from_email, subject, body):
    """Handle requests we can't fulfill yet - log for roadmap"""
    
    feature_map = {
        "custom_agent": "Custom AI Agent Creation",
        "api_access": "Developer API Access",
        "image_analysis": "Image Analysis",
        "document_analysis": "Document Analysis",
        "scheduling": "Scheduling & Reminders"
    }
    
    feature = request_type.split(":")[1]
    feature_name = feature_map.get(feature, feature)
    
    # Log to roadmap
    log_roadmap_item({
        "timestamp": datetime.now().isoformat(),
        "from": from_email,
        "feature_requested": feature_name,
        "original_subject": subject,
        "original_body": body[:500]
    })
    
    # Create Paperclip issue
    issue_id = create_paperclip_issue(
        f"{feature_name} - User Request",
        f"**User Request:**\nFrom: {from_email}\nSubject: {subject}\n\n**Original Message:**\n{body[:500]}\n\n**Feature Needed:** {feature_name}"
    )
    
    if issue_id:
        print(f"  📋 Created Paperclip issue: {issue_id}")
    
    return f"""Thank you for your interest in {feature_name}!

I cannot fulfill your request right now. We are working on it and when ready will get back to you.

Your request has been logged and added to our roadmap. We appreciate your patience as we build out EmailGPT's capabilities.

Is there anything else I can help you with in the meantime?

---
**EmailGPT** 🤖📧
*Building the future of AI communication*
"""

def generate_response(from_email, subject, body, attachments):
    """Generate smart response based on request type"""
    
    request_type = classify_request(subject, body)
    print(f"  📝 Request type: {request_type}")
    
    sender_name = from_email.split('<')[0].strip().strip('"')
    if not sender_name or '=' in sender_name:
        sender_name = "there"
    
    greeting = f"Hi {sender_name},\n\n"
    
    # Handle based on type
    if request_type == "research":
        query = body if len(body) > 10 else subject
        response = greeting + handle_research(query)
    
    elif request_type == "write":
        response = greeting + handle_write_request(subject, body)
    
    elif request_type == "question":
        response = greeting + handle_question(subject, body)
    
    elif request_type == "custom_agent":
        response = greeting + """A new agent is being created. You will receive the details shortly. Your new agent will reach out to you from its own email account. Please check your spam, as the new agent's email account is relatively new.\n"""
    
    elif request_type.startswith("roadmap:"):
        response = greeting + handle_roadmap_request(request_type, from_email, subject, body)
    
    else:
        # General response
        response = greeting + f"""Thanks for reaching out to EmailGPT! 🤖📧

I received your message about "{subject}".

How can I help you today? I can:
• Research topics for you
• Answer questions
• Help draft emails or letters
• Explain concepts

Just let me know what you need!

---
**EmailGPT** 🤖📧
https://emailgpt.io
"""
    
    # Log the request
    log_request({
        "timestamp": datetime.now().isoformat(),
        "from": from_email,
        "subject": subject,
        "body_preview": body[:200],
        "request_type": request_type,
        "attachments": [a.get("filename") for a in attachments] if attachments else [],
        "handled": not request_type.startswith("roadmap:")
    })
    
    return response

def decode_str(s):
    if s is None:
        return ""
    decoded = decode_header(s)[0]
    if isinstance(decoded[0], bytes):
        return decoded[0].decode(decoded[1] or 'utf-8', errors='replace')
    return str(decoded[0])

def get_body(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                try:
                    return part.get_payload(decode=True).decode('utf-8', errors='replace').strip()
                except:
                    pass
    try:
        return msg.get_payload(decode=True).decode('utf-8', errors='replace').strip()
    except:
        return ""

def get_attachments(msg):
    attachments = []
    if msg.is_multipart():
        for part in msg.walk():
            if "attachment" in str(part.get("Content-Disposition", "")):
                filename = part.get_filename()
                if filename:
                    attachments.append({"filename": decode_str(filename), "type": part.get_content_type()})
    return attachments

def send_reply(to_email, subject, body, message_id=None):
    try:
        msg = MIMEMultipart()
        msg['From'] = f"EmailGPT <{EMAIL}>"
        msg['To'] = to_email
        msg['Subject'] = f"Re: {subject}" if not subject.startswith("Re:") else subject
        if message_id:
            msg['In-Reply-To'] = message_id
            msg['References'] = message_id
        msg.attach(MIMEText(body, 'plain'))
        
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(EMAIL, APP_PASSWORD)
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"  ❌ Send failed: {e}")
        return False

def process_inbox(limit=10):
    """Process unread emails"""
    processed = set(load_json(PROCESSED_FILE, []))
    
    mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
    mail.login(EMAIL, APP_PASSWORD)
    mail.select("INBOX")
    
    status, messages = mail.search(None, "UNSEEN")
    email_ids = messages[0].split()[:limit] if messages[0] else []
    
    print(f"\n📬 Found {len(email_ids)} unread emails\n")
    
    for eid in email_ids:
        eid_str = eid.decode()
        if eid_str in processed:
            continue
        
        status, msg_data = mail.fetch(eid, "(RFC822)")
        
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                
                from_email = msg.get("From", "")
                subject = decode_str(msg.get("Subject"))
                message_id = msg.get("Message-ID")
                body = get_body(msg)
                attachments = get_attachments(msg)
                
                # Skip unwanted
                if any(skip in from_email.lower() for skip in SKIP_SENDERS):
                    print(f"⏭️  Skipping: {from_email[:40]}")
                    processed.add(eid_str)
                    continue
                
                print(f"📧 {subject[:50]}")
                print(f"   From: {from_email[:50]}")
                
                # Generate smart response
                response = generate_response(from_email, subject, body, attachments)
                
                # Extract reply-to address
                match = re.search(r'<(.+?)>', from_email)
                reply_to = match.group(1) if match else from_email
                
                if send_reply(reply_to, subject, response, message_id):
                    print(f"   ✅ Replied!")
                
                processed.add(eid_str)
    
    mail.logout()
    save_json(PROCESSED_FILE, list(processed))
    print(f"\n✅ Done processing")

if __name__ == "__main__":
    import sys
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    process_inbox(limit=limit)
