import { useState } from 'react'
import './App.css'
import QuestionForm from './components/QuestionForm'
import QuestionDisplay from './components/QuestionDisplay'

function App() {
    const [questions, setQuestions] = useState([])
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState(null)
    const [requestInfo, setRequestInfo] = useState(null)

    const handleGenerateQuestions = async (formData) => {
        setLoading(true)
        setError(null)
        setQuestions([])

        try {
            const response = await fetch('http://localhost:8000/api/generate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData),
            })

            if (!response.ok) {
                const errorData = await response.json()
                throw new Error(errorData.detail || 'Failed to generate questions')
            }

            const data = await response.json()
            setQuestions(data.questions)
            setRequestInfo({
                role: data.role,
                skills: data.skills,
                count: data.count
            })
        } catch (err) {
            setError(err.message)
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="app">
            <header className="header">
                <div className="container">
                    <h1 className="title gradient-text">
                        🤖 AI Interview Question Generator
                    </h1>
                    <p className="subtitle">
                        Generate tailored interview questions with AI-powered answers
                    </p>
                </div>
            </header>

            <main className="main container">
                <QuestionForm
                    onSubmit={handleGenerateQuestions}
                    loading={loading}
                />

                {error && (
                    <div className="error-message fade-in">
                        <span className="error-icon">⚠️</span>
                        <p>{error}</p>
                    </div>
                )}

                {loading && (
                    <div className="loading-container fade-in">
                        <div className="spinner"></div>
                        <p>Generating your interview questions...</p>
                    </div>
                )}

                {questions.length > 0 && !loading && (
                    <QuestionDisplay
                        questions={questions}
                        requestInfo={requestInfo}
                    />
                )}
            </main>

            <footer className="footer">
                <p>Powered by Google Gemini AI</p>
            </footer>
        </div>
    )
}

export default App
