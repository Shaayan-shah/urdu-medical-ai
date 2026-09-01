import React, { useState } from 'react'
import { Upload, Image as ImageIcon, Loader } from 'lucide-react'
import axios from 'axios'

export default function MedicalAnalysisPage() {
  const [image, setImage] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const [analysis, setAnalysis] = useState<any>(null)

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) {
      const reader = new FileReader()
      reader.onload = (event) => {
        setImage(event.target?.result as string)
      }
      reader.readAsDataURL(file)
    }
  }

  const handleAnalyze = async () => {
    if (!image) return
    setLoading(true)

    try {
      const response = await axios.post('http://localhost:8000/api/medical/analyze-image', {
        image_url: image,
        analysis_type: 'dermatology'
      })
      setAnalysis(response.data)
    } catch (error) {
      console.error('Analysis error:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-4xl mx-auto p-8">
      <h1 className="text-4xl font-bold text-white mb-8">Medical Image Analysis</h1>

      <div className="grid grid-cols-2 gap-8">
        {/* Upload Section */}
        <div className="bg-slate-800 rounded-lg p-8">
          <label className="block">
            <div className="border-2 border-dashed border-slate-600 rounded-lg p-8 text-center cursor-pointer hover:border-blue-500 transition">
              <ImageIcon className="w-12 h-12 text-gray-400 mx-auto mb-3" />
              <p className="text-gray-300">Click or drag image here</p>
              <input
                type="file"
                accept="image/*"
                onChange={handleImageUpload}
                className="hidden"
              />
            </div>
          </label>

          {image && (
            <div className="mt-4">
              <img src={image} alt="Preview" className="w-full rounded-lg" />
              <button
                onClick={handleAnalyze}
                disabled={loading}
                className="w-full mt-4 bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white py-3 rounded-lg transition flex items-center justify-center gap-2"
              >
                {loading ? <Loader className="w-5 h-5 animate-spin" /> : <Upload className="w-5 h-5" />}
                {loading ? 'Analyzing...' : 'Analyze Image'}
              </button>
            </div>
          )}
        </div>

        {/* Results Section */}
        {analysis && (
          <div className="bg-slate-800 rounded-lg p-8 text-white">
            <h2 className="text-2xl font-bold mb-4">Analysis Results</h2>
            <div className="space-y-4">
              <div>
                <p className="text-gray-400 text-sm">Confidence Score</p>
                <p className="text-2xl font-bold text-green-500">{(analysis.confidence_score * 100).toFixed(1)}%</p>
              </div>
              <div>
                <p className="text-gray-400 text-sm">Findings</p>
                <p className="text-white">{analysis.findings}</p>
              </div>
              <div>
                <p className="text-gray-400 text-sm mb-2">Recommendations</p>
                <ul className="space-y-1">
                  {analysis.recommendations.map((rec: string, i: number) => (
                    <li key={i} className="flex items-center gap-2">
                      <span className="w-2 h-2 bg-blue-500 rounded-full"></span>
                      {rec}
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
