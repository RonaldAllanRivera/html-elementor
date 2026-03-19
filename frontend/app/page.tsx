'use client'

import { useState } from 'react'
import axios from 'axios'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export default function Home() {
  const [htmlContent, setHtmlContent] = useState('')
  const [filename, setFilename] = useState('converted.html')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<any>(null)
  const [error, setError] = useState('')

  const handleConvert = async () => {
    if (!htmlContent.trim()) {
      setError('Please enter HTML content')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await axios.post(`${API_URL}/api/convert/`, {
        html_content: htmlContent,
        filename: filename
      })

      setResult(response.data)
    } catch (err: any) {
      setError(err.response?.data?.error || 'Conversion failed')
    } finally {
      setLoading(false)
    }
  }

  const handleDownload = () => {
    if (!result?.elementor_json) return

    const blob = new Blob([JSON.stringify(result.elementor_json, null, 2)], {
      type: 'application/json'
    })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = result.filename || 'elementor.json'
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  }

  const loadSample = () => {
    setHtmlContent(`<!DOCTYPE html>
<html>
<head>
    <title>Sample Page</title>
</head>
<body>
    <section class="hero" style="background:#1A1D3A">
        <h1>Welcome to Our Platform</h1>
        <p>Transform your HTML into beautiful Elementor templates</p>
        <a href="/get-started" class="btn">Get Started</a>
        <a href="/learn-more" class="btn">Learn More</a>
    </section>
    
    <section class="features">
        <h2>Our Features</h2>
        <div class="card-grid">
            <div class="card">
                <h3>Fast Conversion</h3>
                <p>Convert HTML to Elementor JSON in seconds</p>
            </div>
            <div class="card">
                <h3>Accurate Parsing</h3>
                <p>Maintains your design and structure</p>
            </div>
            <div class="card">
                <h3>Easy to Use</h3>
                <p>Simple interface, no complex setup required</p>
            </div>
        </div>
    </section>
</body>
</html>`)
    setFilename('sample-page.html')
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            HTML to Elementor Converter
          </h1>
          <p className="text-gray-600">
            Convert your HTML code to Elementor JSON templates instantly
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Input Section */}
          <div className="bg-white rounded-lg shadow-lg p-6">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-semibold text-gray-800">HTML Input</h2>
              <button
                onClick={loadSample}
                className="text-sm text-blue-600 hover:text-blue-800 underline"
              >
                Load Sample
              </button>
            </div>

            <div className="mb-4">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Filename (optional)
              </label>
              <input
                type="text"
                value={filename}
                onChange={(e) => setFilename(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="my-page.html"
              />
            </div>

            <div className="mb-4">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                HTML Content
              </label>
              <textarea
                value={htmlContent}
                onChange={(e) => setHtmlContent(e.target.value)}
                className="w-full h-96 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 font-mono text-sm"
                placeholder="Paste your HTML here..."
              />
            </div>

            <button
              onClick={handleConvert}
              disabled={loading || !htmlContent.trim()}
              className="w-full bg-blue-600 text-white py-3 px-4 rounded-md hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed font-semibold transition-colors"
            >
              {loading ? 'Converting...' : 'Convert to Elementor JSON'}
            </button>

            {error && (
              <div className="mt-4 p-3 bg-red-50 border border-red-200 rounded-md">
                <p className="text-red-800 text-sm">{error}</p>
              </div>
            )}
          </div>

          {/* Output Section */}
          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-xl font-semibold text-gray-800 mb-4">
              Elementor JSON Output
            </h2>

            {result ? (
              <>
                <div className="mb-4 p-4 bg-green-50 border border-green-200 rounded-md">
                  <p className="text-green-800 font-semibold mb-2">
                    ✅ Conversion Successful!
                  </p>
                  <div className="text-sm text-gray-700 space-y-1">
                    <p>📄 File: {result.filename}</p>
                    <p>🎨 Widgets: {result.stats.widget_count}</p>
                    <p>📦 Sections: {result.stats.section_count}</p>
                  </div>
                </div>

                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    JSON Preview
                  </label>
                  <pre className="w-full h-64 px-3 py-2 border border-gray-300 rounded-md overflow-auto bg-gray-50 text-xs font-mono">
                    {JSON.stringify(result.elementor_json, null, 2)}
                  </pre>
                </div>

                <button
                  onClick={handleDownload}
                  className="w-full bg-green-600 text-white py-3 px-4 rounded-md hover:bg-green-700 font-semibold transition-colors"
                >
                  📥 Download JSON File
                </button>

                <div className="mt-4 p-3 bg-blue-50 border border-blue-200 rounded-md">
                  <p className="text-blue-800 text-sm font-semibold mb-1">
                    Next Steps:
                  </p>
                  <ol className="text-sm text-gray-700 list-decimal list-inside space-y-1">
                    <li>Download the JSON file</li>
                    <li>Go to WordPress → Elementor → Templates</li>
                    <li>Click "Import Templates"</li>
                    <li>Upload the JSON file</li>
                    <li>Edit and customize in Elementor</li>
                  </ol>
                </div>
              </>
            ) : (
              <div className="h-96 flex items-center justify-center text-gray-400">
                <div className="text-center">
                  <svg
                    className="mx-auto h-12 w-12 mb-4"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                    />
                  </svg>
                  <p>Your converted JSON will appear here</p>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Info Section */}
        <div className="mt-8 bg-white rounded-lg shadow-lg p-6">
          <h3 className="text-lg font-semibold text-gray-800 mb-3">
            Supported HTML Patterns
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 text-sm">
            <div className="p-3 bg-blue-50 rounded-md">
              <p className="font-semibold text-blue-900">✅ Hero Sections</p>
              <p className="text-gray-600">With headings, text, and buttons</p>
            </div>
            <div className="p-3 bg-blue-50 rounded-md">
              <p className="font-semibold text-blue-900">✅ Card Grids</p>
              <p className="text-gray-600">Responsive multi-column layouts</p>
            </div>
            <div className="p-3 bg-blue-50 rounded-md">
              <p className="font-semibold text-blue-900">✅ Tables</p>
              <p className="text-gray-600">Mobile-responsive tables</p>
            </div>
            <div className="p-3 bg-blue-50 rounded-md">
              <p className="font-semibold text-blue-900">✅ Text Sections</p>
              <p className="text-gray-600">Headings, paragraphs, lists</p>
            </div>
          </div>
        </div>
      </div>
    </main>
  )
}
