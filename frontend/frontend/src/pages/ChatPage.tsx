import React, { useState } from 'react'
import { Send, MessageCircle, Loader } from 'lucide-react'
import { motion } from 'framer-motion'
import axios from 'axios'

export default function ChatPage() {
  const [messages, setMessages] = useState<Array<{id: number, role: string, content: string}>>([
    { id: 1, role: 'assistant', content: 'السلام علیکم! میں آپ کے طبی سوالات میں مدد کے لیے یہاں ہوں۔' }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSendMessage = async () => {
    if (!input.trim()) return

    // Add user message
    setMessages([...messages, {
      id: messages.length + 1,
      role: 'user',
      content: input
    }])
    setInput('')
    setLoading(true)

    try {
      // Call API
      const response = await axios.post('http://localhost:8000/api/chat/message', {
        message: input,
        language: 'urdu'
      })

      setMessages(prev => [...prev, {
        id: prev.length + 1,
        role: 'assistant',
        content: response.data.response
      }])
    } catch (error) {
      console.error('Chat error:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col h-screen bg-gradient-to-br from-slate-900 to-slate-800">
      {/* Header */}
      <div className="bg-slate-800 border-b border-slate-700 p-4">
        <div className="max-w-4xl mx-auto flex items-center gap-3">
          <MessageCircle className="w-8 h-8 text-blue-500" />
          <div>
            <h1 className="text-2xl font-bold text-white">طبی معالج</h1>
            <p className="text-gray-400 text-sm">Medical AI Chatbot - آپ کے صحت کے سوالات کے لیے</p>
          </div>
        </div>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto max-w-4xl mx-auto w-full p-4 space-y-4">
        {messages.map((msg) => (
          <motion.div
            key={msg.id}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div className={`max-w-xl p-4 rounded-lg ${
              msg.role === 'user'
                ? 'bg-blue-600 text-white'
                : 'bg-slate-700 text-gray-100'
            }`}>
              {msg.content}
            </div>
          </motion.div>
        ))}
        {loading && (
          <div className="flex justify-start">
            <Loader className="w-6 h-6 text-blue-500 animate-spin" />
          </div>
        )}
      </div>

      {/* Input */}
      <div className="bg-slate-800 border-t border-slate-700 p-4">
        <div className="max-w-4xl mx-auto flex gap-3">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
            placeholder="اپنا سوال لکھیں..."
            className="flex-1 bg-slate-700 text-white placeholder-gray-400 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
          <button
            onClick={handleSendMessage}
            disabled={loading}
            className="bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white px-6 py-3 rounded-lg transition flex items-center gap-2"
          >
            <Send className="w-5 h-5" />
          </button>
        </div>
      </div>
    </div>
  )
}
