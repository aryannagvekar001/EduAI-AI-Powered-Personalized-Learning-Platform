import json
import google.generativeai as genai
from flask import current_app
from services.ai_service import is_ai_configured


def generate_ai_quiz(subject: str, topic: str, difficulty: str = "Beginner", num_questions: int = 5) -> dict:
    """
    Generate multiple-choice questions using Gemini API.
    Returns dict: {success, configured, questions, error}
    """
    if not is_ai_configured():
        return {
            "success": False,
            "configured": False,
            "questions": [],
            "error": (
                "Gemini API key is not configured. Please set GEMINI_API_KEY in your .env file "
                "to generate custom AI quizzes, or use our built-in practice questions below."
            ),
        }

    try:
        genai.configure(api_key=current_app.config["GEMINI_API_KEY"])
        model = genai.GenerativeModel("gemini-3.8-flash")
        prompt = (
            f"Generate {num_questions} multiple-choice questions on Subject: '{subject}', "
            f"Topic: '{topic}', Difficulty: '{difficulty}'. "
            "Return ONLY a valid JSON array of objects with exact keys: "
            '"question_text", "option_a", "option_b", "option_c", "option_d", '
            '"correct_option" (one of "A", "B", "C", "D"), "explanation". '
            "Do not include markdown code fences."
        )
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
                max_output_tokens=1200,
                temperature=0.5,
            ),
        )
        questions = json.loads(response.text.strip())
        return {"success": True, "configured": True, "questions": questions, "error": None}
    except Exception as exc:
        return {"success": False, "configured": True, "questions": [], "error": str(exc)}
