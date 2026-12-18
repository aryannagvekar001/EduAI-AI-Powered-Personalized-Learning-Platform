import json
import google.generativeai as genai
from flask import current_app


def is_ai_configured() -> bool:
    api_key = current_app.config.get("GEMINI_API_KEY", "")
    return bool(api_key and len(api_key.strip()) > 5)


def get_tutor_response(user_message: str, history: list[dict], student_level: str = "Beginner") -> dict:
    """
    Generate an educational response from Gemini API.
    Returns dict with keys: success (bool), reply (str), configured (bool).
    """
    if not is_ai_configured():
        return {
            "success": False,
            "configured": False,
            "reply": (
                "⚠️ Gemini API is not configured. To enable the AI Tutor, please add your "
                "`GEMINI_API_KEY` to the `.env` file in the project root and restart the application."
            ),
        }

    try:
        genai.configure(api_key=current_app.config["GEMINI_API_KEY"])
        model = genai.GenerativeModel(
            model_name="gemini-3.8-flash",
            system_instruction=(
                f"You are EduAI, a supportive, patient, and knowledgeable AI tutor aligned with UN SDG 4 "
                f"(Quality Education). The student's current level is {student_level}. "
                "Provide clear, structured, beginner-friendly explanations with examples. "
                "Use bullet points and short code blocks or formulas where helpful. "
                "Encourage follow-up questions."
            ),
        )

        formatted_history = []
        for item in history[-10:]:
            role = "user" if item["role"] == "user" else "model"
            formatted_history.append({"role": role, "parts": [item["message"]]})

        chat = model.start_chat(history=formatted_history)
        response = chat.send_message(
            user_message,
            generation_config=genai.GenerationConfig(max_output_tokens=600, temperature=0.7),
        )
        return {"success": True, "configured": True, "reply": response.text}
    except Exception as exc:
        return {
            "success": False,
            "configured": True,
            "reply": f"Unable to reach Gemini API right now: {str(exc)}",
        }


def generate_study_plan_ai(goal: str, daily_minutes: int, subjects: list[str]) -> dict:
    """Generate a 5-day personalized study timetable using Gemini API."""
    if not is_ai_configured():
        return {
            "success": False,
            "configured": False,
            "error": "Gemini API key is not configured. Add GEMINI_API_KEY to .env to use AI Study Plan generation.",
        }

    try:
        genai.configure(api_key=current_app.config["GEMINI_API_KEY"])
        model = genai.GenerativeModel("gemini-3.8-flash")
        prompt = (
            f"Create a 5-day study plan for a student whose goal is: '{goal}'. "
            f"Daily study time: {daily_minutes} minutes. Subjects: {', '.join(subjects)}. "
            "Return ONLY a valid JSON array of objects, each with keys: "
            '"day_label" (e.g. "Day 1"), "subject", "topic", "duration_minutes" (integer). '
            "Create 1-2 tasks per day totaling roughly the daily study time. No markdown fences."
        )
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
                temperature=0.5,
            ),
        )
        tasks = json.loads(response.text.strip())
        return {"success": True, "configured": True, "tasks": tasks}
    except Exception as exc:
        return {"success": False, "configured": True, "error": str(exc)}
