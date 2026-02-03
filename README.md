# AI Interview Question Generator

> **Status:** 🚧 In Development - API integration being finalized

A full-stack web application that generates AI-powered interview questions with detailed answers using Google Gemini API. Built with React frontend and FastAPI backend.

![AI Interview Question Generator](https://img.shields.io/badge/AI-Powered-blue) ![React](https://img.shields.io/badge/React-18.3-61dafb) ![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688) ![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

## ✨ Features

- 🤖 **AI-Powered Generation**: Uses Google Gemini API for intelligent question generation
- 🎯 **Role-Specific**: Tailored questions for specific job roles and skills
- 📊 **Difficulty Levels**: Choose from easy, medium, hard, or mixed difficulty
- 💡 **Detailed Answers**: Comprehensive answers with code examples
- 🎨 **Modern UI**: Beautiful dark theme with glassmorphism effects
- 📥 **Export Options**: Download questions as text files
- 📋 **Copy to Clipboard**: Easy copying of individual answers
- 🔄 **Real-time Generation**: Instant question generation with loading states

## 🏗️ Architecture

```
AI Interview Question Generator/
├── backend/              # FastAPI backend
│   ├── main.py          # API endpoints
│   ├── config.py        # Configuration
│   ├── services/        # Business logic
│   │   └── question_service.py
│   ├── requirements.txt
│   └── .env
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── App.jsx      # Main app
│   │   └── index.css    # Global styles
│   ├── package.json
│   └── .env
├── data/               # Data storage (optional)
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- Google Gemini API key ([Get it here](https://makersuite.google.com/app/apikey))

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   ```

5. **Run the backend**:
   ```bash
   python main.py
   # Or: uvicorn main:app --reload
   ```

   Backend will run at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Configure environment** (optional):
   ```bash
   cp .env.example .env
   ```

4. **Run the frontend**:
   ```bash
   npm run dev
   ```

   Frontend will run at `http://localhost:5173`

## 📖 Usage

1. **Start both servers** (backend and frontend)

2. **Open your browser** to `http://localhost:5173`

3. **Fill in the form**:
   - Enter the job role (e.g., "Python Developer")
   - Add required skills separated by commas (e.g., "Python, FastAPI, Docker")
   - Select number of questions (3-15)
   - Choose difficulty level

4. **Generate questions** by clicking the "Generate Questions" button

5. **View results**:
   - Click "Show Answer" to expand answers
   - Copy individual answers to clipboard
   - Download all questions as a text file

## 🔧 API Documentation

### Generate Questions

**Endpoint**: `POST /api/generate`

**Request Body**:
```json
{
  "role": "Python Developer",
  "skills": ["Python", "FastAPI", "PostgreSQL"],
  "count": 5,
  "difficulty": "mixed"
}
```

**Response**:
```json
{
  "success": true,
  "questions": [
    {
      "question": "Explain how FastAPI handles dependency injection...",
      "difficulty": "medium",
      "answer": "FastAPI uses a powerful dependency injection system..."
    }
  ],
  "count": 5,
  "role": "Python Developer",
  "skills": ["Python", "FastAPI", "PostgreSQL"]
}
```

### Health Check

**Endpoint**: `GET /health`

**Response**:
```json
{
  "status": "healthy"
}
```

## 🎨 Tech Stack

### Frontend
- **React 18.3** - UI library
- **Vite 6.0** - Build tool
- **Vanilla CSS** - Styling with custom design system

### Backend
- **FastAPI 0.115** - Web framework
- **Uvicorn** - ASGI server
- **Google Gemini API** - AI model
- **Pydantic** - Data validation

## 📁 Project Structure

### Backend Files

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app with API endpoints |
| `config.py` | Configuration and environment variables |
| `services/question_service.py` | Gemini API integration and question generation |
| `requirements.txt` | Python dependencies |

### Frontend Files

| File | Purpose |
|------|---------|
| `src/App.jsx` | Main application component |
| `src/components/QuestionForm.jsx` | Input form component |
| `src/components/QuestionDisplay.jsx` | Question display component |
| `src/index.css` | Global styles and design system |

## 🔐 Environment Variables

### Backend (.env)
```env
GEMINI_API_KEY=your_api_key_here
PORT=8000
HOST=0.0.0.0
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
```

## 🛠️ Development

### Backend Development
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --port 8000
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Build for Production

**Frontend**:
```bash
cd frontend
npm run build
```

## 🐛 Troubleshooting

### Backend Issues

**"GEMINI_API_KEY is required"**
- Make sure you've created a `.env` file in the `backend/` directory
- Add your API key: `GEMINI_API_KEY=your_actual_key`

**CORS errors**
- Ensure frontend URL is in `CORS_ORIGINS` in `backend/config.py`

### Frontend Issues

**Cannot connect to backend**
- Verify backend is running on port 8000
- Check the API URL in the fetch call

**npm install fails**
- Try deleting `node_modules` and `package-lock.json`
- Run `npm install` again

## 📝 License

This project is open source and available for personal and commercial use.

## 🙏 Acknowledgments

- Powered by [Google Gemini API](https://ai.google.dev/)
- Built with [FastAPI](https://fastapi.tiangolo.com/)
- UI built with [React](https://react.dev/)

## 📧 Support

For issues or questions, please open an issue on the repository.

---

**Made with ❤️ using AI**
