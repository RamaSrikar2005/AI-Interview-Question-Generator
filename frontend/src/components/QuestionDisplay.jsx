import { useState } from 'react'
import './QuestionDisplay.css'

function QuestionDisplay({ questions, requestInfo }) {
    const [expandedIndex, setExpandedIndex] = useState(null)

    const toggleExpand = (index) => {
        setExpandedIndex(expandedIndex === index ? null : index)
    }

    const downloadQuestions = () => {
        const content = questions.map((q, i) =>
            `QUESTION ${i + 1} [${q.difficulty.toUpperCase()}]:\n${q.question}\n\nANSWER:\n${q.answer}\n\n${'='.repeat(80)}\n`
        ).join('\n')

        const blob = new Blob([content], { type: 'text/plain' })
        const url = URL.createObjectURL(blob)
        const a = document.createElement('a')
        a.href = url
        a.download = `interview-questions-${requestInfo.role.replace(/\s+/g, '-').toLowerCase()}.txt`
        a.click()
        URL.revokeObjectURL(url)
    }

    const copyToClipboard = async (text) => {
        try {
            await navigator.clipboard.writeText(text)
            alert('Copied to clipboard!')
        } catch (err) {
            console.error('Failed to copy:', err)
        }
    }

    const getDifficultyColor = (difficulty) => {
        switch (difficulty.toLowerCase()) {
            case 'easy': return 'var(--success)'
            case 'medium': return 'var(--warning)'
            case 'hard': return 'var(--error)'
            default: return 'var(--primary)'
        }
    }

    return (
        <div className="questions-container fade-in">
            <div className="questions-header">
                <div className="header-info">
                    <h2 className="questions-title">Generated Questions</h2>
                    <div className="meta-info">
                        <span className="meta-item">
                            <strong>Role:</strong> {requestInfo.role}
                        </span>
                        <span className="meta-item">
                            <strong>Skills:</strong> {requestInfo.skills.join(', ')}
                        </span>
                        <span className="meta-item">
                            <strong>Count:</strong> {requestInfo.count}
                        </span>
                    </div>
                </div>
                <button onClick={downloadQuestions} className="download-button">
                    <span>📥</span> Download
                </button>
            </div>

            <div className="questions-list">
                {questions.map((question, index) => (
                    <div key={index} className="question-card glass card-hover">
                        <div className="question-header">
                            <div className="question-number">Question {index + 1}</div>
                            <span
                                className="difficulty-badge"
                                style={{ backgroundColor: getDifficultyColor(question.difficulty) }}
                            >
                                {question.difficulty.toUpperCase()}
                            </span>
                        </div>

                        <div className="question-content">
                            <h3 className="question-text">{question.question}</h3>

                            <button
                                onClick={() => toggleExpand(index)}
                                className="expand-button"
                            >
                                {expandedIndex === index ? '▼ Hide Answer' : '▶ Show Answer'}
                            </button>

                            {expandedIndex === index && (
                                <div className="answer-section fade-in">
                                    <div className="answer-header">
                                        <h4>Answer:</h4>
                                        <button
                                            onClick={() => copyToClipboard(question.answer)}
                                            className="copy-button"
                                            title="Copy answer"
                                        >
                                            📋 Copy
                                        </button>
                                    </div>
                                    <div className="answer-text">
                                        {question.answer.split('\n').map((line, i) => (
                                            <p key={i}>{line}</p>
                                        ))}
                                    </div>
                                </div>
                            )}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    )
}

export default QuestionDisplay
