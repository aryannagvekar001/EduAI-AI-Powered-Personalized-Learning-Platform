from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from models import ActivityLog, StudyPlan, StudyTask, db
from services.ai_service import generate_study_plan_ai, is_ai_configured

planner_bp = Blueprint("planner", __name__)

AVAILABLE_SUBJECTS = [
    "Python Programming",
    "Mathematics",
    "Science",
    "Artificial Intelligence",
    "Data Structures",
]


@planner_bp.route("/planner", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        goal = request.form.get("goal", "").strip()
        daily_minutes = request.form.get("daily_minutes", type=int) or 45
        subjects = request.form.getlist("subjects")

        if not goal or not subjects:
            flash("Please enter a learning goal and select at least one subject.", "danger")
            return redirect(url_for("planner.index"))

        plan = StudyPlan(
            user_id=current_user.id,
            goal=goal,
            daily_minutes=daily_minutes,
            subjects=", ".join(subjects),
        )
        db.session.add(plan)
        db.session.flush()

        ai_res = generate_study_plan_ai(goal, daily_minutes, subjects)
        if ai_res["success"] and ai_res.get("tasks"):
            for t in ai_res["tasks"]:
                db.session.add(
                    StudyTask(
                        plan_id=plan.id,
                        day_label=str(t.get("day_label", "Day 1")),
                        subject=str(t.get("subject", subjects[0])),
                        topic=str(t.get("topic", "Core Practice")),
                        duration_minutes=int(t.get("duration_minutes", daily_minutes)),
                    )
                )
            flash("AI Study Plan generated successfully!", "success")
        else:
            # Structured fallback timetable if Gemini API key is not configured
            for day_idx in range(1, 6):
                subj = subjects[(day_idx - 1) % len(subjects)]
                db.session.add(
                    StudyTask(
                        plan_id=plan.id,
                        day_label=f"Day {day_idx}",
                        subject=subj,
                        topic=f"{subj} – Focused Practice & Review",
                        duration_minutes=daily_minutes,
                    )
                )
            if not is_ai_configured():
                flash("Study plan created using standard schedule (configure GEMINI_API_KEY for AI-tailored plans).", "info")
            else:
                flash("Study plan created!", "success")

        db.session.add(
            ActivityLog(
                user_id=current_user.id,
                action_type="planner",
                description=f"Created study plan: {goal}",
                minutes_spent=5,
            )
        )
        db.session.commit()
        return redirect(url_for("planner.index"))

    plans = (
        StudyPlan.query.filter_by(user_id=current_user.id)
        .order_by(StudyPlan.created_at.desc())
        .all()
    )
    return render_template(
        "planner.html",
        plans=plans,
        available_subjects=AVAILABLE_SUBJECTS,
        ai_configured=is_ai_configured(),
    )


@planner_bp.route("/planner/toggle/<int:task_id>", methods=["POST"])
@login_required
def toggle_task(task_id):
    task = StudyTask.query.get_or_404(task_id)
    if task.plan.user_id == current_user.id:
        task.completed = not task.completed
        db.session.commit()
    return redirect(url_for("planner.index"))
