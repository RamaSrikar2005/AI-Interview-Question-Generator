"""Question generation service using Google Gemini API."""

import google.generativeai as genai
from typing import List, Dict
from config import settings


class QuestionGeneratorService:
    """Service for generating interview questions using AI."""
    
    def __init__(self):
        """Initialize the Gemini API client."""
        settings.validate()
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('models/gemini-pro-latest')
    
    def generate_questions(
        self,
        role: str,
        skills: List[str],
        count: int = settings.DEFAULT_QUESTION_COUNT,
        difficulty: str = "mixed"
    ) -> List[Dict[str, str]]:
        """
        Generate interview questions with answers.
        
        Args:
            role: Job role (e.g., "Python Developer")
            skills: List of skills (e.g., ["FastAPI", "PostgreSQL"])
            count: Number of questions to generate
            difficulty: Difficulty level ('easy', 'medium', 'hard', 'mixed')
        
        Returns:
            List of dictionaries with 'question', 'answer', and 'difficulty' keys
        """
        prompt = self._create_prompt(role, skills, count, difficulty)
        
        try:
            # Use the stable google-generativeai API
            response = self.model.generate_content(prompt)
            
            questions = self._parse_response(response.text)
            return questions
            
        except Exception as e:
            raise RuntimeError(f"Failed to generate questions: {str(e)}")
    
    def _create_prompt(
        self,
        role: str,
        skills: List[str],
        count: int,
        difficulty: str
    ) -> str:
        """Create a detailed prompt for the AI model."""
        skills_str = ", ".join(skills)
        
        difficulty_instruction = ""
        if difficulty == "mixed":
            difficulty_instruction = "Include a mix of easy, medium, and hard questions."
        else:
            difficulty_instruction = f"All questions should be {difficulty} level."
        
        prompt = f"""You are an expert technical interviewer. Generate {count} high-quality interview questions for a {role} position.

Required Skills: {skills_str}

Requirements:
- {difficulty_instruction}
- Questions should be practical and relevant to real-world scenarios
- Include both conceptual and hands-on coding questions
- Provide detailed, comprehensive answers for each question
- For coding questions, include example code in the answer

Format your response EXACTLY as follows for each question:

QUESTION [number]:
[The interview question here]

DIFFICULTY: [easy/medium/hard]

ANSWER:
[Detailed answer here, including code examples if applicable]

---

Make sure to separate each question with "---" and follow this format precisely."""

        return prompt
    
    def _parse_response(self, response_text: str) -> List[Dict[str, str]]:
        """Parse the AI response into structured question-answer pairs."""
        questions = []
        
        # Split by separator
        sections = response_text.split('---')
        
        for section in sections:
            section = section.strip()
            if not section:
                continue
            
            try:
                # Extract question
                question_start = section.find('QUESTION')
                difficulty_start = section.find('DIFFICULTY:')
                answer_start = section.find('ANSWER:')
                
                if question_start == -1 or answer_start == -1:
                    continue
                
                # Parse question text
                question_end = difficulty_start if difficulty_start != -1 else answer_start
                question_text = section[question_start:question_end].strip()
                question_text = question_text.split('\n', 1)[1].strip() if '\n' in question_text else question_text
                
                # Parse difficulty
                difficulty = "medium"  # default
                if difficulty_start != -1:
                    difficulty_line = section[difficulty_start:answer_start].strip()
                    difficulty = difficulty_line.replace('DIFFICULTY:', '').strip().lower()
                
                # Parse answer
                answer_text = section[answer_start:].strip()
                answer_text = answer_text.replace('ANSWER:', '').strip()
                
                questions.append({
                    'question': question_text,
                    'difficulty': difficulty,
                    'answer': answer_text
                })
                
            except Exception:
                continue
        
        return questions


# Singleton instance
question_service = QuestionGeneratorService()
