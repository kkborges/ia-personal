import { useState, useEffect } from 'react'
import { Mic, MicOff, Activity, Brain, Calendar, Settings } from 'lucide-react'
import './App.css'

interface AIStatus {
  status: string
  state: string
  is_listening: boolean
  is_muted: boolean
  is_offline: boolean
}

interface Routine {
  id: number
  description: string
  confidence: number
  occurrences: number
}

function App() {
  const [aiStatus, setAIStatus] = useState<AIStatus | null>(null)
  const [routines, setRoutines] = useState<Routine[]>([])
  const [isRecording, setIsRecording] = useState(false)

  // Connect to backend
  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

  useEffect(() => {
    fetchStatus()
    fetchRoutines()

    // Poll status every 5 seconds
    const interval = setInterval(fetchStatus, 5000)
    return () => clearInterval(interval)
  }, [])

  const fetchStatus = async () => {
    try {
      const response = await fetch(`${API_URL}/api/v1/status`)
      const data = await response.json()
      setAIStatus(data)
    } catch (error) {
      console.error('Error fetching status:', error)
    }
  }

  const fetchRoutines = async () => {
    try {
      const response = await fetch(`${API_URL}/api/v1/routines`)
      const data = await response.json()
      setRoutines(data)
    } catch (error) {
      console.error('Error fetching routines:', error)
    }
  }

  const toggleMute = async () => {
    try {
      const newState = aiStatus?.is_muted ? 'listening' : 'muted'
      await fetch(`${API_URL}/api/v1/state`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ state: newState })
      })
      fetchStatus()
    } catch (error) {
      console.error('Error toggling mute:', error)
    }
  }

  const getStateColor = () => {
    if (!aiStatus) return 'bg-gray-500'
    if (aiStatus.is_offline) return 'bg-red-500'
    if (aiStatus.is_listening) return 'bg-green-500'
    if (aiStatus.is_muted) return 'bg-yellow-500'
    return 'bg-blue-500'
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 text-white">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <header className="flex justify-between items-center mb-8">
          <div className="flex items-center gap-3">
            <Brain className="w-10 h-10 text-blue-400" />
            <h1 className="text-3xl font-bold">IA Personal</h1>
          </div>

          <div className="flex items-center gap-4">
            <div className="flex items-center gap-2">
              <div className={`w-3 h-3 rounded-full ${getStateColor()} animate-pulse`}></div>
              <span className="text-sm uppercase">{aiStatus?.state || 'Carregando...'}</span>
            </div>

            <Settings className="w-6 h-6 cursor-pointer hover:text-blue-400 transition" />
          </div>
        </header>

        {/* Main Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {/* Voice Control Card */}
          <div className="bg-slate-800 rounded-lg p-6 shadow-xl">
            <div className="flex items-center gap-2 mb-4">
              <Mic className="w-6 h-6 text-blue-400" />
              <h2 className="text-xl font-semibold">Controle de Voz</h2>
            </div>

            <div className="flex flex-col items-center gap-4">
              <button
                onClick={toggleMute}
                className={`w-24 h-24 rounded-full flex items-center justify-center transition-all ${
                  aiStatus?.is_listening
                    ? 'bg-green-500 hover:bg-green-600'
                    : 'bg-red-500 hover:bg-red-600'
                }`}
              >
                {aiStatus?.is_listening ? (
                  <Mic className="w-12 h-12" />
                ) : (
                  <MicOff className="w-12 h-12" />
                )}
              </button>

              <p className="text-center text-sm text-gray-400">
                {aiStatus?.is_listening ? 'Ouvindo...' : 'Modo Mudo'}
              </p>

              {aiStatus?.is_offline && (
                <div className="bg-red-500/20 border border-red-500 rounded px-4 py-2 text-sm">
                  Modo Offline - Funcionalidade Limitada
                </div>
              )}
            </div>
          </div>

          {/* Status Card */}
          <div className="bg-slate-800 rounded-lg p-6 shadow-xl">
            <div className="flex items-center gap-2 mb-4">
              <Activity className="w-6 h-6 text-green-400" />
              <h2 className="text-xl font-semibold">Status do Sistema</h2>
            </div>

            <div className="space-y-3">
              <div className="flex justify-between">
                <span className="text-gray-400">Estado:</span>
                <span className="font-semibold capitalize">{aiStatus?.state}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-400">Status:</span>
                <span className="font-semibold">{aiStatus?.status}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-400">Escuta Ativa:</span>
                <span className={aiStatus?.is_listening ? 'text-green-400' : 'text-red-400'}>
                  {aiStatus?.is_listening ? 'Sim' : 'Não'}
                </span>
              </div>
            </div>
          </div>

          {/* Routines Card */}
          <div className="bg-slate-800 rounded-lg p-6 shadow-xl">
            <div className="flex items-center gap-2 mb-4">
              <Calendar className="w-6 h-6 text-purple-400" />
              <h2 className="text-xl font-semibold">Rotinas Aprendidas</h2>
            </div>

            <div className="space-y-3 max-h-64 overflow-y-auto">
              {routines.length > 0 ? (
                routines.map((routine) => (
                  <div key={routine.id} className="bg-slate-700 rounded p-3">
                    <p className="text-sm font-medium">{routine.description}</p>
                    <div className="flex justify-between mt-2 text-xs text-gray-400">
                      <span>Confiança: {(routine.confidence * 100).toFixed(0)}%</span>
                      <span>{routine.occurrences}x detectada</span>
                    </div>
                  </div>
                ))
              ) : (
                <p className="text-sm text-gray-400 text-center py-4">
                  Nenhuma rotina detectada ainda
                </p>
              )}
            </div>
          </div>
        </div>

        {/* Conversation Area */}
        <div className="mt-8 bg-slate-800 rounded-lg p-6 shadow-xl">
          <h2 className="text-xl font-semibold mb-4">Conversas Recentes</h2>
          <div className="bg-slate-900 rounded-lg p-4 min-h-[200px]">
            <p className="text-gray-400 text-center">
              As conversas aparecerão aqui...
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
