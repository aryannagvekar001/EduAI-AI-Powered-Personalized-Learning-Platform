from datetime import datetime
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from models import ActivityLog, Course, Lesson, StudentProgress, db

learning_bp = Blueprint("learning", __name__)


@learning_bp.route("/learning")
@login_required
def index():
    subject_filter = request.args.get("subject", "All")
    search_query = request.args.get("q", "").strip().lower()

    courses = Course.query.all()
    subjects = sorted({c.subject for c in courses})

    if subject_filter and subject_filter != "All":
        courses = [c for c in courses if c.subject == subject_filter]
    if search_query:
        courses = [
            c
            for c in courses
            if search_query in c.title.lower()
            or search_query in c.subject.lower()
            or search_query in c.description.lower()
        ]

    completed_ids = {
        p.lesson_id
        for p in StudentProgress.query.filter_by(user_id=current_user.id, completed=True).all()
    }

    course_cards = []
    for c in courses:
        all_lessons = [l for ch in c.chapters for l in ch.lessons]
        done = sum(1 for l in all_lessons if l.id in completed_ids)
        total = len(all_lessons)
        pct = round((done / total * 100), 1) if total > 0 else 0
        course_cards.append({"course": c, "done": done, "total": total, "pct": pct})

    return render_template(
        "learning.html",
        course_cards=course_cards,
        subjects=subjects,
        selected_subject=subject_filter,
        search_query=search_query,
    )


@learning_bp.route("/learning/course/<int:course_id>")
@login_required
def course_detail(course_id):
    course = Course.query.get_or_404(course_id)
    completed_ids = {
        p.lesson_id
        for p in StudentProgress.query.filter_by(user_id=current_user.id, completed=True).all()
    }

    # Determine active lesson (from query param or resume from first uncompleted)
    lesson_id = request.args.get("lesson_id", type=int)
    all_lessons = [l for ch in course.chapters for l in ch.lessons]
    active_lesson = None

    if lesson_id:
        active_lesson = Lesson.query.get(lesson_id)
    if active_lesson is None:
        for l in all_lessons:
            if l.id not in completed_ids:
                active_lesson = l
                break
    if active_lesson is None and all_lessons:
        active_lesson = all_lessons[0]

    done_count = sum(1 for l in all_lessons if l.id in completed_ids)
    total_count = len(all_lessons)
    pct = round((done_count / total_count * 100), 1) if total_count > 0 else 0

    return render_template(
        "course_detail.html",
        course=course,
        active_lesson=active_lesson,
        completed_ids=completed_ids,
        done_count=done_count,
        total_count=total_count,
        pct=pct,
    )


@learning_bp.route("/learning/complete/<int:lesson_id>", methods=["POST"])
@login_required
def complete_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    progress = StudentProgress.query.filter_by(user_id=current_user.id, lesson_id=lesson.id).first()

    if not progress:
        progress = StudentProgress(
            user_id=current_user.id,
            lesson_id=lesson.id,
            completed=True,
            completed_at=datetime.utcnow(),
            time_spent_minutes=lesson.duration_minutes,
        )
        db.session.add(progress)
        current_user.total_learning_minutes += lesson.duration_minutes
        log = ActivityLog(
            user_id=current_user.id,
            action_type="lesson",
            description=f"Completed lesson: {lesson.title}",
            minutes_spent=lesson.duration_minutes,
        )
        db.session.add(log)
        db.session.commit()
        flash(f"Lesson '{lesson.title}' marked as completed! (+{lesson.duration_minutes} min)", "success")
    elif not progress.completed:
        progress.completed = True
        progress.completed_at = datetime.utcnow()
        current_user.total_learning_minutes += lesson.duration_minutes
        db.session.commit()
        flash(f"Lesson '{lesson.title}' completed!", "success")

    return redirect(url_for("learning.course_detail", course_id=lesson.chapter.course_id, lesson_id=lesson.id))
