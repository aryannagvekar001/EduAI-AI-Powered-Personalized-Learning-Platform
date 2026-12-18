from collections import defaultdict
from flask import Blueprint, render_template
from flask_login import current_user, login_required
from models import ActivityLog, Course, Lesson, QuizResult, StudentProgress

progress_bp = Blueprint("progress", __name__)


@progress_bp.route("/progress")
@login_required
def index():
    total_lessons = Lesson.query.count()
    completed_progress = StudentProgress.query.filter_by(user_id=current_user.id, completed=True).all()
    completed_ids = {p.lesson_id for p in completed_progress}
    overall_pct = round((len(completed_ids) / total_lessons * 100), 1) if total_lessons > 0 else 0

    # Subject-wise course progress
    courses = Course.query.all()
    subject_labels = []
    subject_completion = []
    for c in courses:
        c_lessons = [l.id for ch in c.chapters for l in ch.lessons]
        done = sum(1 for lid in c_lessons if lid in completed_ids)
        pct = round((done / len(c_lessons) * 100), 1) if c_lessons else 0
        subject_labels.append(c.subject)
        subject_completion.append(pct)

    # Quiz scores over time
    quiz_results = (
        QuizResult.query.filter_by(user_id=current_user.id)
        .order_by(QuizResult.created_at.asc())
        .all()
    )
    quiz_labels = [f"{q.subject[:10]} ({q.created_at.strftime('%m/%d')})" for q in quiz_results]
    quiz_scores = [
        round((q.score / q.total_questions * 100), 1) if q.total_questions > 0 else 0
        for q in quiz_results
    ]

    # Weekly activity (minutes by action type)
    activities = ActivityLog.query.filter_by(user_id=current_user.id).all()
    activity_by_type = defaultdict(int)
    for act in activities:
        activity_by_type[act.action_type.capitalize()] += act.minutes_spent

    return render_template(
        "progress.html",
        overall_pct=overall_pct,
        completed_lessons=len(completed_ids),
        total_lessons=total_lessons,
        total_hours=round(current_user.total_learning_minutes / 60, 1),
        quiz_count=len(quiz_results),
        subject_labels=subject_labels,
        subject_completion=subject_completion,
        quiz_labels=quiz_labels,
        quiz_scores=quiz_scores,
        activity_labels=list(activity_by_type.keys()) or ["No Activity Yet"],
        activity_minutes=list(activity_by_type.values()) or [0],
    )
