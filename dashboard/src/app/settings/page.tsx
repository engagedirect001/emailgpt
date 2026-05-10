'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { Mail, LogOut, Loader2, Trash2 } from 'lucide-react'

export default function SettingsPage() {
  const router = useRouter()
  const [agent, setAgent] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem('emailgpt_token')
    const agentData = localStorage.getItem('emailgpt_agent')
    
    if (!token) {
      router.push('/login')
      return
    }
    
    if (agentData) {
      setAgent(JSON.parse(agentData))
    }
    setLoading(false)
  }, [router])

  const handleLogout = () => {
    localStorage.removeItem('emailgpt_token')
    localStorage.removeItem('emailgpt_agent')
    router.push('/login')
  }

  const handleDeleteAccount = () => {
    if (!confirm('Are you sure you want to delete your account? This action cannot be undone.')) {
      return
    }
    if (!confirm('Really delete? All your emails and data will be permanently lost.')) {
      return
    }
    alert('Account deletion is not yet implemented. Contact support.')
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <Loader2 className="w-8 h-8 animate-spin text-primary-600" />
      </div>
    )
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
            <a href="/docs" className="text-gray-600 hover:text-gray-900">Docs</a>
            <a href="/settings" className="text-primary-600 font-medium">Settings</a>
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

      <main className="max-w-2xl mx-auto px-4 py-8">
        <h1 className="text-2xl font-bold text-gray-900 mb-8">Settings</h1>

        <div className="space-y-6">
          {/* Account Info */}
          <div className="bg-white rounded-xl shadow-sm border p-6">
            <h2 className="text-lg font-semibold mb-4">Account Information</h2>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-500">Email Address</label>
                <p className="text-gray-900 font-mono">{agent?.email}</p>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-500">Agent ID</label>
                <p className="text-gray-900 font-mono">{agent?.id}</p>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-500">Created</label>
                <p className="text-gray-900">
                  {agent?.created_at ? new Date(agent.created_at).toLocaleDateString() : '-'}
                </p>
              </div>
            </div>
          </div>

          {/* Webhooks */}
          <div className="bg-white rounded-xl shadow-sm border p-6">
            <h2 className="text-lg font-semibold mb-4">Webhooks</h2>
            <p className="text-gray-600 mb-4">
              Configure webhooks to receive notifications when emails arrive.
            </p>
            <a 
              href="/docs#webhooks" 
              className="text-primary-600 hover:underline text-sm"
            >
              Learn more about webhooks →
            </a>
          </div>

          {/* Danger Zone */}
          <div className="bg-white rounded-xl shadow-sm border border-red-200 p-6">
            <h2 className="text-lg font-semibold text-red-600 mb-4">Danger Zone</h2>
            <p className="text-gray-600 mb-4">
              Once you delete your account, there is no going back. Please be certain.
            </p>
            <button
              onClick={handleDeleteAccount}
              className="flex items-center gap-2 px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700"
            >
              <Trash2 className="w-4 h-4" />
              Delete Account
            </button>
          </div>
        </div>
      </main>
    </div>
  )
}
