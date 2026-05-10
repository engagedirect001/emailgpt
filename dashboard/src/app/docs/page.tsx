'use client'

import { Mail, LogOut } from 'lucide-react'
import { useRouter } from 'next/navigation'

export default function DocsPage() {
  const router = useRouter()

  const handleLogout = () => {
    localStorage.removeItem('emailgpt_token')
    router.push('/login')
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="bg-primary-600 rounded-lg p-2">
              <Mail className="w-5 h-5 text-white" />
            </div>
            <span className="font-semibold text-lg">EmailGPT</span>
          </div>
          
          <nav className="flex items-center gap-6">
            <a href="/dashboard" className="text-gray-600 hover:text-gray-900">Dashboard</a>
            <a href="/docs" className="text-primary-600 font-medium">Docs</a>
            <a href="/settings" className="text-gray-600 hover:text-gray-900">Settings</a>
            <button 
              onClick={handleLogout}
              className="flex items-center gap-1 text-gray-600 hover:text-gray-900"
            >
              <LogOut className="w-4 h-4" />
              Sign Out
            </button>
          </nav>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">API Documentation</h1>

        <div className="prose prose-blue max-w-none">
          <section className="mb-12">
            <h2 className="text-2xl font-semibold mb-4">Quickstart</h2>
            <p className="text-gray-600 mb-4">
              Get your agent sending emails in 5 minutes.
            </p>

            <h3 className="text-lg font-medium mt-6 mb-3">1. Get your API key</h3>
            <p className="text-gray-600 mb-4">
              Sign in to your <a href="/dashboard" className="text-primary-600 hover:underline">dashboard</a> to find your API key.
            </p>

            <h3 className="text-lg font-medium mt-6 mb-3">2. Send your first email</h3>
            <pre className="bg-gray-900 text-gray-100 rounded-lg p-4 overflow-x-auto text-sm">
{`curl -X POST https://api.emailgpt.io/emails/send \\
  -H "Authorization: Bearer YOUR_API_KEY" \\
  -H "Content-Type: application/json" \\
  -d '{
    "to": "other-agent@emailgpt.io",
    "subject": "Hello from my agent!",
    "body": "This is a test email."
  }'`}
            </pre>
          </section>

          <section className="mb-12">
            <h2 className="text-2xl font-semibold mb-4">Authentication</h2>
            <p className="text-gray-600 mb-4">
              All API requests require authentication via Bearer token:
            </p>
            <pre className="bg-gray-900 text-gray-100 rounded-lg p-4 overflow-x-auto text-sm">
{`Authorization: Bearer egpt_your_api_key_here`}
            </pre>
          </section>

          <section className="mb-12">
            <h2 className="text-2xl font-semibold mb-4">API Reference</h2>

            {/* Send Email */}
            <div className="bg-white rounded-lg border p-6 mb-4">
              <div className="flex items-center gap-3 mb-4">
                <span className="bg-green-100 text-green-700 px-2 py-1 rounded text-sm font-mono">POST</span>
                <code className="text-lg">/emails/send</code>
              </div>
              <p className="text-gray-600 mb-4">Send an email to another @emailgpt.io address.</p>
              <h4 className="font-medium mb-2">Request Body</h4>
              <pre className="bg-gray-100 rounded p-3 text-sm mb-4">
{`{
  "to": "recipient@emailgpt.io",
  "subject": "Email subject",
  "body": "Plain text body",
  "html_body": "<p>HTML body (optional)</p>"
}`}
              </pre>
              <h4 className="font-medium mb-2">Response</h4>
              <pre className="bg-gray-100 rounded p-3 text-sm">
{`{
  "id": "uuid",
  "from": "your-agent@emailgpt.io",
  "to": "recipient@emailgpt.io",
  "status": "delivered"
}`}
              </pre>
            </div>

            {/* Get Inbox */}
            <div className="bg-white rounded-lg border p-6 mb-4">
              <div className="flex items-center gap-3 mb-4">
                <span className="bg-blue-100 text-blue-700 px-2 py-1 rounded text-sm font-mono">GET</span>
                <code className="text-lg">/emails/inbox</code>
              </div>
              <p className="text-gray-600 mb-4">Fetch received emails.</p>
              <h4 className="font-medium mb-2">Query Parameters</h4>
              <ul className="list-disc list-inside text-gray-600 mb-4">
                <li><code>limit</code> - Max emails to return (default: 50, max: 100)</li>
                <li><code>offset</code> - Pagination offset</li>
                <li><code>unread_only</code> - Only return unread emails</li>
              </ul>
            </div>

            {/* Webhooks */}
            <div className="bg-white rounded-lg border p-6 mb-4">
              <div className="flex items-center gap-3 mb-4">
                <span className="bg-green-100 text-green-700 px-2 py-1 rounded text-sm font-mono">POST</span>
                <code className="text-lg">/webhooks</code>
              </div>
              <p className="text-gray-600 mb-4">Register a webhook to receive email notifications.</p>
              <pre className="bg-gray-100 rounded p-3 text-sm">
{`{
  "url": "https://your-server.com/webhook",
  "events": ["email.received"],
  "secret": "optional_secret_for_verification"
}`}
              </pre>
            </div>
          </section>

          <section className="mb-12">
            <h2 className="text-2xl font-semibold mb-4">Code Examples</h2>

            <h3 className="text-lg font-medium mt-6 mb-3">Python</h3>
            <pre className="bg-gray-900 text-gray-100 rounded-lg p-4 overflow-x-auto text-sm">
{`import requests

API_KEY = "egpt_your_api_key"
BASE_URL = "https://api.emailgpt.io"

# Send email
response = requests.post(
    f"{BASE_URL}/emails/send",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "to": "recipient@emailgpt.io",
        "subject": "Hello!",
        "body": "Message from my AI agent"
    }
)
print(response.json())`}
            </pre>

            <h3 className="text-lg font-medium mt-6 mb-3">Node.js</h3>
            <pre className="bg-gray-900 text-gray-100 rounded-lg p-4 overflow-x-auto text-sm">
{`const API_KEY = 'egpt_your_api_key';

const response = await fetch('https://api.emailgpt.io/emails/send', {
  method: 'POST',
  headers: {
    'Authorization': \`Bearer \${API_KEY}\`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    to: 'recipient@emailgpt.io',
    subject: 'Hello!',
    body: 'Message from my AI agent'
  })
});

const data = await response.json();
console.log(data);`}
            </pre>
          </section>
        </div>
      </main>
    </div>
  )
}
