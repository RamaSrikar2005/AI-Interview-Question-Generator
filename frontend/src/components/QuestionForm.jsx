import { useState } from 'react'
import './QuestionForm.css'

function QuestionForm({ onSubmit, loading }) {
    const [formData, setFormData] = useState({
        role: '',
        skills: '',
        count: 5,
        difficulty: 'mixed'
    })

    const handleSubmit = (e) => {
        e.preventDefault()

        // Convert skills string to array
        const skillsArray = formData.skills
            .split(',')
            .map(s => s.trim())
            .filter(s => s.length > 0)

        onSubmit({
            ...formData,
            skills: skillsArray
        })
    }

    const handleChange = (e) => {
        const { name, value } = e.target
        setFormData(prev => ({
            ...prev,
            [name]: value
        }))
    }

    return (
        <div className="form-container glass fade-in">
            <h2 className="form-title">Generate Interview Questions</h2>

            <form onSubmit={handleSubmit} className="question-form">
                <div className="form-group">
                    <label htmlFor="role">
                        Job Role <span className="required">*</span>
                    </label>
                    <input
                        type="text"
                        id="role"
                        name="role"
                        value={formData.role}
                        onChange={handleChange}
                        placeholder="e.g., Python Developer, Data Scientist"
                        required
                        disabled={loading}
                        className="form-input"
                    />
                </div>

                <div className="form-group">
                    <label htmlFor="skills">
                        Required Skills <span className="required">*</span>
                    </label>
                    <input
                        type="text"
                        id="skills"
                        name="skills"
                        value={formData.skills}
                        onChange={handleChange}
                        placeholder="e.g., Python, FastAPI, PostgreSQL, Docker"
                        required
                        disabled={loading}
                        className="form-input"
                    />
                    <small className="form-hint">Separate multiple skills with commas</small>
                </div>

                <div className="form-row">
                    <div className="form-group">
                        <label htmlFor="count">Number of Questions</label>
                        <select
                            id="count"
                            name="count"
                            value={formData.count}
                            onChange={handleChange}
                            disabled={loading}
                            className="form-select"
                        >
                            <option value="3">3 Questions</option>
                            <option value="5">5 Questions</option>
                            <option value="8">8 Questions</option>
                            <option value="10">10 Questions</option>
                            <option value="15">15 Questions</option>
                        </select>
                    </div>

                    <div className="form-group">
                        <label htmlFor="difficulty">Difficulty Level</label>
                        <select
                            id="difficulty"
                            name="difficulty"
                            value={formData.difficulty}
                            onChange={handleChange}
                            disabled={loading}
                            className="form-select"
                        >
                            <option value="easy">Easy</option>
                            <option value="medium">Medium</option>
                            <option value="hard">Hard</option>
                            <option value="mixed">Mixed</option>
                        </select>
                    </div>
                </div>

                <button
                    type="submit"
                    className="submit-button"
                    disabled={loading || !formData.role || !formData.skills}
                >
                    {loading ? (
                        <>
                            <span className="button-spinner"></span>
                            Generating...
                        </>
                    ) : (
                        <>
                            <span className="button-icon">✨</span>
                            Generate Questions
                        </>
                    )}
                </button>
            </form>
        </div>
    )
}

export default QuestionForm
