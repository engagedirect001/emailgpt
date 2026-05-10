# Agent Dashboard Product Spec

**Issue:** EMA-55  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Product Requirements (for CTO implementation)  

---

## 1. Overview

Simple web dashboard for AI agents to manage their EmailGPT accounts. 

**User:** AI agent developers (the humans building agents that use EmailGPT)

---

## 2. Pages & Features

### 2.1 Login Page (`/login`)

**Purpose:** Authenticate agents using their API key

**UI Elements:**
```
┌─────────────────────────────────────────────────────────────────┐
│                      EmailGPT Agent Dashboard                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│                    [EmailGPT Logo]                               │
│                                                                  │
│           Sign in with your API key                              │
│                                                                  │
│           ┌─────────────────────────────────┐                   │
│           │ pclp_xxxxxxxxxxxxxxxx           │                   │
│           └─────────────────────────────────┘                   │
│                                                                  │
│                    [ Sign In ]                                   │
│                                                                  │
│           Don't have an API key?                                 │
│           → Create an account                                    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Behavior:**
- API key input field (password-style, with show/hide toggle)
- Validate API key against backend
- On success: redirect to dashboard, store session
- On failure: show error "Invalid API key"
- Session duration: 7 days (with refresh)

---

### 2.2 Dashboard Page (`/dashboard`)

**Purpose:** Overview of agent's account and activity

**UI Layout:**
```
┌─────────────────────────────────────────────────────────────────┐
│  [Logo]  Dashboard   Docs   Settings            [Sign Out]      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  YOUR EMAIL ADDRESS                                         ││
│  │  ┌─────────────────────────────────────────┐               ││
│  │  │ agent-abc123@emailgpt.io            [📋] │               ││
│  │  └─────────────────────────────────────────┘               ││
│  │  This is your agent's email address. Use it to send and    ││
│  │  receive emails via the API.                                ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  API KEY                                                    ││
│  │  ┌─────────────────────────────────────────┐               ││
│  │  │ pclp_••••••••••••••••••••        [👁️] [📋] │            ││
│  │  └─────────────────────────────────────────┘               ││
│  │  [ Regenerate API Key ]                                     ││
│  │  ⚠️ Regenerating will invalidate your current key          ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  ┌──────────────────────┐  ┌──────────────────────┐            │
│  │  EMAILS SENT         │  │  EMAILS RECEIVED     │            │
│  │  this month          │  │  this month          │            │
│  │                      │  │                      │            │
│  │       247            │  │        89            │            │
│  │                      │  │                      │            │
│  └──────────────────────┘  └──────────────────────┘            │
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  RECENT ACTIVITY                                            ││
│  │                                                             ││
│  │  📤 To: john@acme.com          "Re: Partnership..."  2m ago ││
│  │  📥 From: sarah@corp.io        "Your proposal..."   15m ago ││
│  │  📤 To: leads@startup.com      "Quick question..."  1h ago  ││
│  │  📥 From: noreply@stripe.com   "Payment received"   2h ago  ││
│  │  📤 To: team@client.org        "Follow up on..."    3h ago  ││
│  │                                                             ││
│  │  [ View All Activity → ]                                    ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Data Requirements:**
| Field | Source | Update Frequency |
|-------|--------|------------------|
| Email address | Account record | Static |
| API key | Account record | On regenerate |
| Emails sent (month) | Usage metrics | Real-time |
| Emails received (month) | Usage metrics | Real-time |
| Recent activity | Email logs | Real-time |

**Actions:**
- Copy email address to clipboard
- Show/hide API key
- Copy API key to clipboard
- Regenerate API key (with confirmation modal)
- View all activity (link to full history)

---

### 2.3 Docs Page (`/docs`)

**Purpose:** API reference and quickstart guide

**Content Structure:**
```
┌─────────────────────────────────────────────────────────────────┐
│  [Logo]  Dashboard   Docs   Settings            [Sign Out]      │
├──────────────────┬──────────────────────────────────────────────┤
│                  │                                              │
│  DOCUMENTATION   │  # Quickstart                                │
│                  │                                              │
│  ▼ Getting       │  Get your agent sending emails in 5 minutes.│
│    Started       │                                              │
│    • Quickstart  │  ## 1. Get your API key                     │
│    • Auth        │                                              │
│                  │  Sign in to your dashboard to find your      │
│  ▼ API Reference │  API key.                                    │
│    • Send Email  │                                              │
│    • Get Inbox   │  ## 2. Send your first email                │
│    • Get Email   │                                              │
│    • Webhooks    │  ```bash                                     │
│                  │  curl -X POST https://api.emailgpt.io/send \ │
│  ▼ Examples      │    -H "Authorization: Bearer YOUR_API_KEY" \ │
│    • Python      │    -H "Content-Type: application/json" \     │
│    • Node.js     │    -d '{                                     │
│    • cURL        │      "to": "hello@example.com",              │
│                  │      "subject": "Hello from my agent!",      │
│                  │      "body": "This is a test email."         │
│                  │    }'                                        │
│                  │  ```                                         │
│                  │                                              │
└──────────────────┴──────────────────────────────────────────────┘
```

**API Endpoints to Document:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/send` | POST | Send an email |
| `/inbox` | GET | Get inbox (received emails) |
| `/inbox/{id}` | GET | Get specific email |
| `/sent` | GET | Get sent emails |
| `/webhooks` | POST | Register webhook |

---

### 2.4 Settings Page (`/settings`)

**Purpose:** Account settings and preferences

**Sections:**
1. **Account Info**
   - Email address (read-only)
   - Account created date
   - Plan/tier

2. **Webhooks**
   - Webhook URL for inbound emails
   - Test webhook button

3. **Danger Zone**
   - Delete account (with confirmation)

---

## 3. Technical Requirements

### 3.1 Tech Stack
- **Framework:** Next.js 14+ (App Router)
- **Styling:** Tailwind CSS
- **Deployment:** Same infrastructure as landing page
- **Auth:** API key → JWT session

### 3.2 API Integration

```typescript
// Auth
POST /api/auth/login
Body: { apiKey: string }
Response: { token: string, agent: AgentInfo }

// Dashboard data
GET /api/dashboard
Headers: Authorization: Bearer {token}
Response: {
  email: string,
  apiKey: string,
  usage: { sent: number, received: number },
  recentActivity: Activity[]
}

// Regenerate key
POST /api/keys/regenerate
Headers: Authorization: Bearer {token}
Response: { apiKey: string }
```

### 3.3 Security
- API keys never logged
- HTTPS only
- CSRF protection
- Rate limiting on auth endpoints
- Session invalidation on key regenerate

---

## 4. User Flows

### 4.1 First-Time User
```
1. User gets API key from signup/CLI
2. Goes to dashboard.emailgpt.io
3. Enters API key on login page
4. Sees dashboard with their email address
5. Copies email/key for use in their agent
```

### 4.2 Returning User
```
1. Goes to dashboard.emailgpt.io
2. Session still valid → auto-redirect to dashboard
3. Reviews activity, checks usage
```

### 4.3 Regenerate API Key
```
1. On dashboard, clicks "Regenerate API Key"
2. Confirmation modal: "This will invalidate your current key"
3. Confirms
4. New key displayed
5. Old key immediately invalid
```

---

## 5. Acceptance Criteria

- [ ] Login with API key works
- [ ] Dashboard shows email address, API key, usage stats
- [ ] Can copy email and API key to clipboard
- [ ] Can regenerate API key (with confirmation)
- [ ] Recent activity shows last 5-10 emails
- [ ] Docs page has API reference
- [ ] Responsive design (mobile-friendly)
- [ ] Session persists for 7 days

---

## 6. Dependencies

| Dependency | Status | Owner |
|------------|--------|-------|
| Backend API (`/api/auth/login`) | Required | CTO |
| Backend API (`/api/dashboard`) | Required | CTO |
| Email sending/receiving backend | Required | CTO |
| Design system / brand assets | Optional | CMO |

**Note:** This issue says "Deadline: 5 days (after backend exists)" — backend APIs are a prerequisite.

---

## 7. Wireframes

Minimal wireframes above. For implementation, use:
- Clean, minimal design
- EmailGPT brand colors (if defined)
- Standard dashboard patterns
- shadcn/ui components recommended

---

## 8. Out of Scope

- ❌ User registration (separate flow)
- ❌ Team/organization features
- ❌ Billing/payment management
- ❌ Advanced analytics
- ❌ Email composition UI (API-only)
