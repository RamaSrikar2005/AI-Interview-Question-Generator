"""FastAPI backend for AI Interview Question Generator."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
from typing import List, Dict
from config import settings
from services.question_service import question_service

# Create FastAPI app
app = FastAPI(
    title="AI Interview Question Generator API",
    description="Generate AI-powered interview questions with detailed answers",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response Models
class GenerateQuestionsRequest(BaseModel):
    """Request model for generating questions."""
    role: str = Field(..., min_length=1, max_length=100, description="Job role")
    skills: List[str] = Field(..., min_length=1, max_length=20, description="List of skills")
    count: int = Field(
        default=settings.DEFAULT_QUESTION_COUNT,
        ge=settings.MIN_QUESTION_COUNT,
        le=settings.MAX_QUESTION_COUNT,
        description="Number of questions to generate"
    )
    difficulty: str = Field(
        default="mixed",
        description="Difficulty level: easy, medium, hard, or mixed"
    )
    
    @field_validator('skills')
    @classmethod
    def validate_skills(cls, v):
        """Validate skills list."""
        if not v:
            raise ValueError("At least one skill is required")
        # Remove empty strings and duplicates
        skills = list(set([s.strip() for s in v if s.strip()]))
        if not skills:
            raise ValueError("At least one valid skill is required")
        return skills
    
    @field_validator('difficulty')
    @classmethod
    def validate_difficulty(cls, v):
        """Validate difficulty level."""
        if v.lower() not in settings.DIFFICULTY_LEVELS:
            raise ValueError(f"Difficulty must be one of: {', '.join(settings.DIFFICULTY_LEVELS)}")
        return v.lower()


class Question(BaseModel):
    """Question model."""
    question: str
    difficulty: str
    answer: str


class GenerateQuestionsResponse(BaseModel):
    """Response model for generated questions."""
    success: bool
    questions: List[Question]
    count: int
    role: str
    skills: List[str]


# API Endpoints
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "AI Interview Question Generator API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/api/generate", response_model=GenerateQuestionsResponse)
async def generate_questions(request: GenerateQuestionsRequest):
    """
    Generate interview questions based on role and skills.
    
    Args:
        request: GenerateQuestionsRequest with role, skills, count, and difficulty
    
    Returns:
        GenerateQuestionsResponse with generated questions
    """
    try:
        # Generate questions
        questions = question_service.generate_questions(
            role=request.role,
            skills=request.skills,
            count=request.count,
            difficulty=request.difficulty
        )
        
        if not questions:
            raise HTTPException(
                status_code=500,
                detail="Failed to generate questions. Please try again."
            )
        
        return GenerateQuestionsResponse(
            success=True,
            questions=questions,
            count=len(questions),
            role=request.role,
            skills=request.skills
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An unexpected error occurred: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True
    )
