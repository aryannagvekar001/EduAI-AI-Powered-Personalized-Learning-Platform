from collections import defaultdict
from models import Course, Lesson, QuizResult, StudentProgress


def analyze_student_profile(user) -> dict:
    """
    Analyze student's quiz performance and lesson progress to determine:
    - current learning level
    - strong topics & weak topics
    - recommended next lessons
    - learning improvement metric
    - recommended difficulty
    """
    quiz_results = QuizResult.query.filter_by(user_id=user.id).order_by(QuizResult.created_at.asc()).all()
    completed_progress = StudentProgress.query.filter_by(user_id=user.id, completed=True).all()
    completed_lesson_ids = {p.lesson_id for p in completed_progress}

    subject_scores = defaultdict(list)
    for qr in quiz_results:
        pct = (qr.score / qr.total_questions * 100) if qr.total_questions > 0 else 0
        subject_scores[qr.subject].append(pct)

    strong_topics = []
    weak_topics = []
    for subj, scores in subject_scores.items():
        avg = sum(scores) / len(scores)
        if avg >= 75:
            strong_topics.append({"subject": subj, "average": round(avg, 1)})
        else:
            weak_topics.append({"subject": subj, "average": round(avg, 1)})

    # Determine adaptive difficulty & improvement
    if len(quiz_results) >= 2:
        first_pct = quiz_results[0].score / max(quiz_results[0].total_questions, 1) * 100
        last_pct = quiz_results[-1].score / max(quiz_results[-1].total_questions, 1) * 100
        improvement = round(last_pct - first_pct, 1)
    else:
        improvement = 0.0

    overall_avg = (
        sum(sum(v) for v in subject_scores.values()) / sum(len(v) for v in subject_scores.values())
        if subject_scores
        else 0
    )

    if overall_avg >= 80 and len(completed_lesson_ids) >= 4:
        recommended_difficulty = "Advanced"
    elif overall_avg >= 55 or len(completed_lesson_ids) >= 2:
        recommended_difficulty = "Intermediate"
    else:
        recommended_difficulty = "Beginner"

    # Recommend next lessons prioritizing weak topics, then uncompleted lessons
    weak_subjects = {w["subject"] for w in weak_topics}
    all_lessons = Lesson.query.all()
    recommended_lessons = []

    for lesson in all_lessons:
        if lesson.id not in completed_lesson_ids:
            course = lesson.chapter.course
            priority = 0 if course.subject in weak_subjects else 1
            recommended_lessons.append((priority, lesson))

    recommended_lessons.sort(key=lambda x: x[0])
    next_lessons = [item[1] for item in recommended_lessons[:4]]

    return {
        "level": user.knowledge_level,
        "recommended_difficulty": recommended_difficulty,
        "strong_topics": strong_topics,
        "weak_topics": weak_topics,
        "next_lessons": next_lessons,
        "improvement": improvement,
        "overall_avg": round(overall_avg, 1),
        "completed_count": len(completed_lesson_ids),
    }
