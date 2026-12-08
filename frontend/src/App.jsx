
import { useEffect, useState } from 'react'
import './App.css'

const API_URL = (import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000').replace(/\/$/, '') + '/api'

function App() {
  const [languages, setLanguages] = useState([])
  const [source, setSource] = useState('en')
  const [target, setTarget] = useState('te')
  const [input, setInput] = useState('')
  const [output, setOutput] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [copied, setCopied] = useState(false)

  useEffect(() => {
    fetch(`${API_URL}/languages`)
      .then(res => {
        if (!res.ok) throw new Error('Could not load languages')
        return res.json()
      })
      .then(data => setLanguages(data))
      .catch(() => setError('Unable to connect to the backend. Please start the server.'))
  }, [])

  const translate = async () => {
    if (!input.trim()) {
      setError('Please enter some text to translate.')
      return
    }

    if (source === target) {
      setError('Please select two different languages.')
      return
    }

    setLoading(true)
    setError('')
    setOutput('')
    setCopied(false)

    try {
     
const response = await fetch(`${API_URL}/translate/stream`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    text: input,
    source_language: source,
    target_language: target
  })
})

if (!response.ok) {
  const data = await response.json()
  throw new Error(data.detail || 'Translation failed.')
}

if (!response.body) {
  throw new Error('Streaming is not supported by this browser.')
}

const reader = response.body.getReader()
const decoder = new TextDecoder()

let translatedText = ''

while (true) {
  const { done, value } = await reader.read()

  if (done) break

  translatedText += decoder.decode(value, { stream: true })
  setOutput(translatedText)
}

translatedText += decoder.decode()

if (translatedText.includes('[TRANSLATION_ERROR]')) {
  throw new Error('Translation interrupted. Please try again.')
}

setOutput(translatedText.trim())

    } catch (err) {
      setError(err.message || 'Something went wrong. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const swapLanguages = () => {
    setSource(target)
    setTarget(source)
    setInput(output)
    setOutput(input)
    setError('')
  }

  const copyTranslation = async () => {
    try {
      await navigator.clipboard.writeText(output)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    } catch {
      setError('Unable to copy. Please select and copy the text manually.')
    }
  }

  const clearAll = () => {
    setInput('')
    setOutput('')
    setError('')
    setCopied(false)
  }

  return (
    <div className="app">
      <header className="navbar">
        <a href="/" className="brand">
          <span className="brand-icon">文</span>
          <span>LinguaFlow<span className="brand-ai"> AI</span></span>
        </a>
        <span className="nav-tag">SMART LANGUAGE TRANSLATOR</span>
      </header>

      <main className="main">
        <section className="hero-section">
          <span className="eyebrow">✦ BREAK LANGUAGE BARRIERS</span>
          <h1>Every language.<br /><span>One connection.</span></h1>
          <p>Translate your thoughts into any language with speed and simplicity.</p>
        </section>

        <section className="translator-card">
          <div className="language-bar">
            <div className="language-select">
              <label htmlFor="source">FROM</label>
              <select
                id="source"
                value={source}
                onChange={e => setSource(e.target.value)}
              >
                {languages.map(lang => (
                  <option key={lang.code} value={lang.code}>
                    {lang.name}
                  </option>
                ))}
                {languages.length === 0 && <option value="en">English</option>}
              </select>
            </div>

            <button
              className="swap-button"
              onClick={swapLanguages}
              title="Swap languages"
              type="button"
            >
              ⇄
            </button>

            <div className="language-select">
              <label htmlFor="target">TO</label>
              <select
                id="target"
                value={target}
                onChange={e => setTarget(e.target.value)}
              >
                {languages.map(lang => (
                  <option key={lang.code} value={lang.code}>
                    {lang.name}
                  </option>
                ))}
                {languages.length === 0 && <option value="te">Telugu</option>}
              </select>
            </div>
          </div>

          <div className="translation-panels">
            <div className="text-panel">
              <div className="panel-heading">
                <span>Your text</span>
                <span>{input.length}/5000</span>
              </div>
              <textarea
                placeholder="Enter the text you want to translate..."
                value={input}
                maxLength={5000}
                onChange={e => setInput(e.target.value)}
              />
              <button className="clear-button" onClick={clearAll} type="button">
                Clear text
              </button>
            </div>

            <div className="text-panel result-panel">
              <div className="panel-heading">
                <span>Translation</span>
                <span>✦ AI powered</span>
              </div>
              <div className="output-area" aria-live="polite">
                {loading ? (
                  <span className="loading-text">Translating your text...</span>
                ) : output ? (
                  output
                ) : (
                  <span className="placeholder">
                    Your translated text will appear here...
                  </span>
                )}
              </div>
              {output && (
                <button className="clear-button" onClick={copyTranslation} type="button">
                  {copied ? '✓ Copied!' : 'Copy translation'}
                </button>
              )}
            </div>
          </div>

          {error && <div className="error-message" role="alert">{error}</div>}

          <button
            className="translate-button"
            onClick={translate}
            disabled={loading || languages.length === 0}
            type="button"
          >
            {loading ? 'Translating...' : '✦  Translate Now'}
          </button>

          <p className="privacy-note">Simple. Fast. Connected across languages.</p>
        </section>

        <section className="features">
          <div className="feature">
            <span>🌍</span>
            <h3>Multiple Languages</h3>
            <p>Translate between supported languages.</p>
          </div>
          <div className="feature">
            <span>⚡</span>
            <h3>Quick Translation</h3>
            <p>Get translations with a single click.</p>
          </div>
          <div className="feature">
            <span>📋</span>
            <h3>Easy Copy</h3>
            <p>Copy your translated text instantly.</p>
          </div>
        </section>
      </main>

      <footer>
        <p>© 2026 LinguaFlow AI. Connecting the world, one word at a time.</p>
      </footer>
    </div>
  )
}

export default App
