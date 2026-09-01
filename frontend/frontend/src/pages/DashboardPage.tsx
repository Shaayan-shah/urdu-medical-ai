import React from 'react'

export default function DashboardPage() {
  return (
    <div className="max-w-7xl mx-auto p-8">
      <h1 className="text-4xl font-bold text-white mb-8">Dashboard</h1>
      
      <div className="grid grid-cols-4 gap-4 mb-8">
        <div className="bg-slate-800 rounded-lg p-6">
          <p className="text-gray-400 text-sm">Total Chats</p>
          <p className="text-3xl font-bold text-white mt-2">156</p>
        </div>
        <div className="bg-slate-800 rounded-lg p-6">
          <p className="text-gray-400 text-sm">Images Analyzed</p>
          <p className="text-3xl font-bold text-white mt-2">42</p>
        </div>
        <div className="bg-slate-800 rounded-lg p-6">
          <p className="text-gray-400 text-sm">Health Score</p>
          <p className="text-3xl font-bold text-green-500 mt-2">85%</p>
        </div>
        <div className="bg-slate-800 rounded-lg p-6">
          <p className="text-gray-400 text-sm">Last Check</p>
          <p className="text-lg text-white mt-2">Today</p>
        </div>
      </div>

      <div className="bg-slate-800 rounded-lg p-6">
        <h2 className="text-xl font-bold text-white mb-4">Recent Activities</h2>
        <div className="space-y-3">
          <div className="flex justify-between items-center py-3 border-b border-slate-700">
            <p className="text-gray-300">Medical consultation chat</p>
            <p className="text-gray-400 text-sm">2 hours ago</p>
          </div>
          <div className="flex justify-between items-center py-3 border-b border-slate-700">
            <p className="text-gray-300">Skin condition analysis</p>
            <p className="text-gray-400 text-sm">5 hours ago</p>
          </div>
        </div>
      </div>
    </div>
  )
}
