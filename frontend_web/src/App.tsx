import React, { useState } from 'react'
import { Calendar } from './components/Calendar'
import { Mic, Send } from 'lucide-react'

function App() {
  const [taskText, setTaskText] = useState('')

  const handleCreateTask = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!taskText.trim()) return;

    // In prod: Post to our /api/parse-text FastAPI backend
    console.log("Creating task via AI:", taskText)
    alert("This would send '" + taskText + "' to the AI microservice.")
    setTaskText('')
  }

  return (
    <>
      <header style={{ marginBottom: '2rem', textAlign: 'center' }}>
        <h1 className="text-gradient" style={{ fontSize: '3rem', fontWeight: 700, marginBottom: '0.5rem' }}>SUB_Tracker</h1>
        <p style={{ color: 'var(--text-secondary)' }}>Zero-Click Calendar MVP</p>
      </header>

      <main style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: '2rem', alignItems: 'center' }}>

        {/* Magic Input Box */}
        <div className="glass-panel" style={{ padding: '16px', maxWidth: '600px', width: '100%', display: 'flex', gap: '12px' }}>
          <form onSubmit={handleCreateTask} style={{ display: 'flex', width: '100%', gap: '12px' }}>
            <input
              type="text"
              className="glass-input"
              placeholder="e.g. Погулять с собакой завтра в 18:00..."
              value={taskText}
              onChange={e => setTaskText(e.target.value)}
            />
            <button type="button" className="ghost-button" title="Voice Input" style={{
              background: 'rgba(99, 102, 241, 0.1)',
              color: 'var(--accent-primary)'
            }}>
              <Mic size={20} />
            </button>
            <button type="submit" className="glass-button" title="Send">
              <Send size={20} />
            </button>
          </form>
        </div>

        {/* Calendar Grid View */}
        <Calendar />
      </main>
    </>
  )
}

export default App
