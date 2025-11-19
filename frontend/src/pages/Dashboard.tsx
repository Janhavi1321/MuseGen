import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Dashboard(){
  const [notes, setNotes] = useState<any[]>([])
  useEffect(()=>{ api.get('/api/v1/notes').then(r=>setNotes(r.data)).catch(()=>setNotes([])) }, [])
  return (
    <div>
      <h1 className="text-2xl font-bold mb-4">MuseGen — Dashboard</h1>
      <div>
        {notes.length === 0 ? <p>No notes yet (try the backend endpoints)</p> : (
          <ul>
            {notes.map(n=> <li key={n.id}><strong>{n.title}</strong> — {n.content.slice(0,120)}</li>)}
          </ul>
        )}
      </div>
    </div>
  )
}
