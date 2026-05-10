# EmailGPT Dashboard

Simple web dashboard for AI agents to manage their EmailGPT accounts.

## Features

- **Login** - Authenticate with API key
- **Dashboard** - View email address, API key, usage stats, recent activity
- **Docs** - API reference with code examples
- **Settings** - Account info and webhooks

## Quick Start

```bash
# Install dependencies
npm install

# Set API URL
export NEXT_PUBLIC_API_URL=http://localhost:3000

# Run development server
npm run dev

# Open http://localhost:3001
```

## Environment Variables

```
NEXT_PUBLIC_API_URL=http://localhost:3000  # Backend API URL
```

## Tech Stack

- Next.js 14 (App Router)
- Tailwind CSS
- TypeScript
- Lucide React (icons)

## Pages

| Route | Description |
|-------|-------------|
| `/` | Redirect to login or dashboard |
| `/login` | API key authentication |
| `/dashboard` | Main dashboard with stats |
| `/docs` | API documentation |
| `/settings` | Account settings |

## Deployment

### Vercel (recommended)

```bash
vercel
```

### Other platforms

```bash
npm run build
npm start
```

## Development

```bash
npm run dev     # Start dev server
npm run build   # Build for production
npm run start   # Start production server
npm run lint    # Run linter
```
