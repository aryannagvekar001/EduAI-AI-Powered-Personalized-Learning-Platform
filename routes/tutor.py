from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from models import ActivityLog, ChatHistory, db
from services.ai_service import get_tutor_response, is_ai_configured

tutor_bp = Blueprint("tutor", __name__)


@tutor_bp.route("/tutor")
@login_required
def index():
    messages = (
        ChatHistory.query.filter_by(user_id=current_user.id)
        .order_by(ChatHistory.created_at.asc())
        .all()
    )
    return render_template("tutor.html", messages=messages, ai_configured=is_ai_configured())


@tutor_bp.route("/tutor/ask", methods=["POST"])
@login_required
def ask():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()
    if not user_message:
        return jsonify({"success": False, "reply": "Please enter a question."}), 400

    history_rows = (
        ChatHistory.query.filter_by(user_id=current_user.id)
        .order_by(ChatHistory.created_at.asc())
        .all()
    )
    history = [{"role": m.role, "message": m.message} for m in history_rows]

    result = get_tutor_response(user_message, history, student_level=current_user.knowledge_level)

    if result["configured"] and result["success"]:
        db.session.add(ChatHistory(user_id=current_user.id, role="user", message=user_message))
        db.session.add(ChatHistory(user_id=current_user.id, role="assistant", message=result["reply"]))
        db.session.add(
            ActivityLog(
                user_id=current_user.id,
                action_type="tutor",
                description=f"Asked AI Tutor: {user_message[:60]}...",
                minutes_spent=5,
            )
        )
        current_user.total_learning_minutes += 5
        db.session.commit()

    return jsonify(result)


@tutor_bp.route("/tutor/clear", methods=["POST"])
@login_required
def clear():
    ChatHistory.query.filter_by(user_id=current_user.id).delete()
    db.session.commit()
    return redirect(url_for("tutor.index"))
