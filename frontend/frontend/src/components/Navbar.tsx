import React from 'react'
import { Link } from 'react-router-dom'
import { MessageCircle, Image, LogOut, User } from 'lucide-react'

export default function Navbar() {
  return (
    <nav className="bg-slate-800 border-b border-slate-700 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <Link to="/" className="flex items-center gap-2">
            <MessageCircle className="w-8 h-8 text-blue-500" />
            <span className="text-xl font-bold text-white">Urdu Medical AI</span>
          </Link>

          {/* Navigation */}
          <div className="flex items-center gap-6">
            <Link
              to="/chat"
              className="flex items-center gap-2 text-gray-300 hover:text-white transition"
            >
              <MessageCircle className="w-5 h-5" />
              Chat
            </Link>
            <Link
              to="/analysis"
              className="flex items-center gap-2 text-gray-300 hover:text-white transition"
            >
              <Image className="w-5 h-5" />
              Analysis
            </Link>
            <Link
              to="/dashboard"
              className="flex items-center gap-2 text-gray-300 hover:text-white transition"
            >
              <User className="w-5 h-5" />
              Dashboard
            </Link>
            <button className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg transition">
              <LogOut className="w-5 h-5" />
            </button>
          </div>
        </div>
      </div>
    </nav>
  )
}
