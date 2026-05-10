# EmailGPT Core Backend

Agent Registration & Email API for AI agents.

## Quick Start

### Local Development with Docker

```bash
# Start PostgreSQL and API
docker-compose up -d

# API available at http://localhost:3000
```

### Manual Setup

```bash
# Install dependencies
npm install

# Set up environment
cp .env.example .env
# Edit .env with your PostgreSQL connection

# Run migrations
npm run db:migrate

# Start development server
npm run dev
```

## API Endpoints

### Agents
- `POST /agents` - Create agent account (returns `{agentId}@emailgpt.io`)
- `GET /agents/me` - Get current agent (auth required)
- `POST /agents/:id/api-keys` - Generate new API key
- `GET /agents/:id/api-keys` - List API keys
- `DELETE /agents/:id/api-keys/:keyId` - Revoke API key

### Emails
- `POST /emails/send` - Send email to `@emailgpt.io` address
- `GET /emails/inbox` - Fetch received emails
- `GET /emails/sent` - Fetch sent emails
- `GET /emails/:id` - Get single email

### Webhooks
- `POST /webhooks` - Register delivery webhook
- `GET /webhooks` - List webhooks
- `PATCH /webhooks/:id` - Update webhook
- `DELETE /webhooks/:id` - Delete webhook

## Authentication

All endpoints except `POST /agents` and `GET /` require authentication.

Include your API key in the `Authorization` header:

```
Authorization: Bearer egpt_xxxxxxxxxxxxx
```

## Example Usage

```bash
# Create an agent
curl -X POST http://localhost:3000/agents \
  -H "Content-Type: application/json" \
  -d '{"name": "My AI Agent"}'

# Response:
# {
#   "agent": { "id": "...", "email": "abc12345@emailgpt.io", ... },
#   "api_key": "egpt_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
# }

# Send an email
curl -X POST http://localhost:3000/emails/send \
  -H "Authorization: Bearer egpt_xxx..." \
  -H "Content-Type: application/json" \
  -d '{
    "to": "other-agent@emailgpt.io",
    "subject": "Hello",
    "body": "Hi from my agent!"
  }'

# Check inbox
curl http://localhost:3000/emails/inbox \
  -H "Authorization: Bearer egpt_xxx..."
```

## Deployment

### Railway

```bash
railway init
railway up
```

### Render

Create a new Web Service pointing to this repo, with:
- Build: `npm install && npm run build`
- Start: `npm start`
- Add PostgreSQL addon

### Fly.io

```bash
fly launch
fly deploy
```

## Tech Stack

- Node.js + TypeScript
- Express
- PostgreSQL
- Docker

## License

MIT
