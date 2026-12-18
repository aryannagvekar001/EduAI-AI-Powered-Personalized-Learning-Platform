from flask import Blueprint, render_template
from flask_login import current_user, login_required
from models import ActivityLog, Course, Lesson, StudentProgress
from services.recommendation import analyze_student_profile

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@dashboard_bp.route("/dashboard")
@login_required
def index():
    total_lessons = Lesson.query.count()
    completed_progress = StudentProgress.query.filter_by(user_id=current_user.id, completed=True).all()
    completed_ids = {p.lesson_id for p in completed_progress}

    overall_progress = round((len(completed_ids) / total_lessons * 100), 1) if total_lessons > 0 else 0

    # Count completed courses
    courses = Course.query.all()
    completed_courses = 0
    continue_course = None
    for course in courses:
        course_lesson_ids = [l.id for ch in course.chapters for l in ch.lessons]
        if course_lesson_ids and all(lid in completed_ids for lid in course_lesson_ids):
            completed_courses += 1
        elif continue_course is None and course_lesson_ids:
            continue_course = course

    if continue_course is None and courses:
        continue_course = courses[0]

    profile = analyze_student_profile(current_user)
    recent_activities = (
        ActivityLog.query.filter_by(user_id=current_user.id)
        .order_by(ActivityLog.created_at.desc())
        .limit(5)
        .all()
    )

    total_hours = round(current_user.total_learning_minutes / 60, 1)

    return render_template(
        "dashboard.html",
        overall_progress=overall_progress,
        completed_courses=completed_courses,
        total_courses=len(courses),
        total_hours=total_hours,
        continue_course=continue_course,
        profile=profile,
        recent_activities=recent_activities,
    )
