from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from models import ActivityLog, db
from services.recommendation import analyze_student_profile

personalized_bp = Blueprint("personalized", __name__)


@personalized_bp.route("/personalized", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        # Initial Knowledge Assessment submission
        q1 = request.form.get("q1")  # Python
        q2 = request.form.get("q2")  # Math
        q3 = request.form.get("q3")  # AI

        score = 0
        if q1 == "B":
            score += 1
        if q2 == "A":
            score += 1
        if q3 == "C":
            score += 1

        if score == 3:
            current_user.knowledge_level = "Advanced"
        elif score >= 1:
            current_user.knowledge_level = "Intermediate"
        else:
            current_user.knowledge_level = "Beginner"

        current_user.assessment_completed = True
        db.session.add(
            ActivityLog(
                user_id=current_user.id,
                action_type="assessment",
                description=f"Completed Knowledge Assessment (Level: {current_user.knowledge_level})",
                minutes_spent=5,
            )
        )
        db.session.commit()
        flash(
            f"Assessment complete! Your current learning level is set to {current_user.knowledge_level}.",
            "success",
        )
        return redirect(url_for("personalized.index"))

    profile = analyze_student_profile(current_user)
    return render_template("personalized.html", profile=profile)
