'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { 
  Mail, Copy, Eye, EyeOff, RefreshCw, LogOut, 
  Send, Inbox, FileText, Settings, Check, Loader2 
} from 'lucide-react'
import { getDashboardData, regenerateApiKey, type DashboardData } from '@/lib/api'
import { formatTimeAgo, truncate, copyToClipboard } from '@/lib/utils'

export default function DashboardPage() {
  const router = useRouter()
  const [data, setData] = useState<DashboardData | null>(null)
  const [loading, setLoading] = useState(true)
  const [showKey, setShowKey] = useState(false)
  const [copied, setCopied] = useState<string | null>(null)
  const [regenerating, setRegenerating] = useState(false)

  useEffect(() => {
    const token = localStorage.getItem('emailgpt_token')
    if (!token) {
      router.push('/login')
      return
    }
    
    getDashboardData(token)
      .then(setData)
      .catch(() => {
        localStorage.removeItem('emailgpt_token')
        router.push('/login')
      })
      .finally(() => setLoading(false))
  }, [router])

  const handleCopy = async (text: string, type: string) => {
    const success = await copyToClipboard(text)
    if (success) {
      setCopied(type)
      setTimeout(() => setCopied(null), 2000)
    }
  }

  const handleRegenerate = async () => {
    if (!confirm('Are you sure? This will invalidate your current API key.')) return
    
    setRegenerating(true)
    try {
      const token = localStorage.getItem('emailgpt_token')!
      const newKey = await regenerateApiKey(token, data!.agent.id)
      localStorage.setItem('emailgpt_token', newKey)
      // Refresh data
      const newData = await getDashboardData(newKey)
      setData(newData)
      alert('New API key generated! Make sure to update your applications.')
    } catch {
      alert('Failed to regenerate API key')
    } finally {
      setRegenerating(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('emailgpt_token')
    localStorage.removeItem('emailgpt_agent')
    router.push('/login')
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <Loader2 className="w-8 h-8 animate-spin text-primary-600" />
      </div>
    )
  }

  if (!data) return null

  const token = localStorage.getItem('emailgpt_token') || ''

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
            <a href="/dashboard" className="text-primary-600 font-medium">Dashboard</a>
            <a href="/docs" className="text-gray-600 hover:text-gray-900">Docs</a>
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

      <main className="max-w-6xl mx-auto px-4 py-8">
        <h1 className="text-2xl font-bold text-gray-900 mb-8">Dashboard</h1>

        <div className="grid gap-6">
          {/* Email Address Card */}
          <div className="bg-white rounded-xl shadow-sm border p-6">
            <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-3">
              Your Email Address
            </h2>
            <div className="flex items-center gap-3">
              <div className="flex-1 bg-gray-100 rounded-lg px-4 py-3 font-mono text-lg">
                {data.agent.email}
              </div>
              <button
                onClick={() => handleCopy(data.agent.email, 'email')}
                className="p-3 rounded-lg bg-gray-100 hover:bg-gray-200 transition-colors"
              >
                {copied === 'email' ? <Check className="w-5 h-5 text-green-600" /> : <Copy className="w-5 h-5" />}
              </button>
            </div>
            <p className="text-sm text-gray-500 mt-2">
              This is your agent's email address. Use it to send and receive emails via the API.
            </p>
          </div>

          {/* API Key Card */}
          <div className="bg-white rounded-xl shadow-sm border p-6">
            <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-3">
              API Key
            </h2>
            <div className="flex items-center gap-3 mb-4">
              <div className="flex-1 bg-gray-100 rounded-lg px-4 py-3 font-mono">
                {showKey ? token : '••••••••••••••••••••••••'}
              </div>
              <button
                onClick={() => setShowKey(!showKey)}
                className="p-3 rounded-lg bg-gray-100 hover:bg-gray-200 transition-colors"
              >
                {showKey ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
              </button>
              <button
                onClick={() => handleCopy(token, 'key')}
                className="p-3 rounded-lg bg-gray-100 hover:bg-gray-200 transition-colors"
              >
                {copied === 'key' ? <Check className="w-5 h-5 text-green-600" /> : <Copy className="w-5 h-5" />}
              </button>
            </div>
            <button
              onClick={handleRegenerate}
              disabled={regenerating}
              className="flex items-center gap-2 text-sm text-red-600 hover:text-red-700"
            >
              <RefreshCw className={`w-4 h-4 ${regenerating ? 'animate-spin' : ''}`} />
              {regenerating ? 'Regenerating...' : 'Regenerate API Key'}
            </button>
            <p className="text-sm text-gray-500 mt-2">
              ⚠️ Regenerating will invalidate your current key
            </p>
          </div>

          {/* Stats */}
          <div className="grid grid-cols-2 gap-6">
            <div className="bg-white rounded-xl shadow-sm border p-6">
              <div className="flex items-center gap-3 mb-2">
                <Send className="w-5 h-5 text-primary-600" />
                <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide">
                  Emails Sent
                </h2>
              </div>
              <p className="text-4xl font-bold text-gray-900">{data.usage.sent}</p>
              <p className="text-sm text-gray-500">this month</p>
            </div>
            <div className="bg-white rounded-xl shadow-sm border p-6">
              <div className="flex items-center gap-3 mb-2">
                <Inbox className="w-5 h-5 text-primary-600" />
                <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide">
                  Emails Received
                </h2>
              </div>
              <p className="text-4xl font-bold text-gray-900">{data.usage.received}</p>
              <p className="text-sm text-gray-500">this month</p>
            </div>
          </div>

          {/* Recent Activity */}
          <div className="bg-white rounded-xl shadow-sm border p-6">
            <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-4">
              Recent Activity
            </h2>
            {data.recentActivity.length === 0 ? (
              <p className="text-gray-500 text-center py-8">No emails yet. Send your first email!</p>
            ) : (
              <div className="space-y-3">
                {data.recentActivity.map((email: any) => (
                  <div key={email.id} className="flex items-center gap-4 py-3 border-b last:border-0">
                    <div className={`p-2 rounded-lg ${email.type === 'sent' ? 'bg-blue-100' : 'bg-green-100'}`}>
                      {email.type === 'sent' ? (
                        <Send className="w-4 h-4 text-blue-600" />
                      ) : (
                        <Inbox className="w-4 h-4 text-green-600" />
                      )}
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-gray-900">
                        {email.type === 'sent' ? `To: ${email.to}` : `From: ${email.from}`}
                      </p>
                      <p className="text-sm text-gray-500 truncate">
                        {truncate(email.subject || '(no subject)', 50)}
                      </p>
                    </div>
                    <span className="text-xs text-gray-400 whitespace-nowrap">
                      {formatTimeAgo(email.sent_at)}
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  )
}
