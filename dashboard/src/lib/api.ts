const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000'

export interface Agent {
  id: string
  email: string
  name: string | null
  created_at: string
}

export interface Email {
  id: string
  from: string
  to: string
  subject: string | null
  body: string | null
  sent_at: string
  read_at: string | null
}

export interface DashboardData {
  agent: Agent
  usage: {
    sent: number
    received: number
  }
  recentActivity: Email[]
}

export async function login(apiKey: string): Promise<{ agent: Agent; token: string }> {
  // Validate API key by fetching /agents/me
  const res = await fetch(`${API_URL}/agents/me`, {
    headers: {
      'Authorization': `Bearer ${apiKey}`,
    },
  })
  
  if (!res.ok) {
    throw new Error('Invalid API key')
  }
  
  const agent = await res.json()
  // Use the API key as the token for simplicity
  return { agent, token: apiKey }
}

export async function getDashboardData(token: string): Promise<DashboardData> {
  // Get agent info
  const agentRes = await fetch(`${API_URL}/agents/me`, {
    headers: { 'Authorization': `Bearer ${token}` },
  })
  
  if (!agentRes.ok) throw new Error('Failed to fetch agent')
  const agent = await agentRes.json()
  
  // Get inbox (received)
  const inboxRes = await fetch(`${API_URL}/emails/inbox?limit=50`, {
    headers: { 'Authorization': `Bearer ${token}` },
  })
  const inboxData = inboxRes.ok ? await inboxRes.json() : { emails: [], total: 0 }
  
  // Get sent
  const sentRes = await fetch(`${API_URL}/emails/sent?limit=50`, {
    headers: { 'Authorization': `Bearer ${token}` },
  })
  const sentData = sentRes.ok ? await sentRes.json() : { emails: [] }
  
  // Combine for recent activity
  const allEmails = [
    ...inboxData.emails.map((e: any) => ({ ...e, type: 'received' })),
    ...sentData.emails.map((e: any) => ({ ...e, type: 'sent' })),
  ].sort((a, b) => new Date(b.sent_at).getTime() - new Date(a.sent_at).getTime())
  
  return {
    agent,
    usage: {
      sent: sentData.emails?.length || 0,
      received: inboxData.total || 0,
    },
    recentActivity: allEmails.slice(0, 10),
  }
}

export async function regenerateApiKey(token: string, agentId: string): Promise<string> {
  const res = await fetch(`${API_URL}/agents/${agentId}/api-keys`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ name: 'Dashboard generated key' }),
  })
  
  if (!res.ok) throw new Error('Failed to regenerate key')
  const data = await res.json()
  return data.key
}
