import json
from flask import Blueprint, flash, render_template, request, session
from flask_login import current_user, login_required
from models import ActivityLog, QuizQuestion, QuizResult, db
from services.ai_service import is_ai_configured
from services.quiz_generator import generate_ai_quiz

quizzes_bp = Blueprint("quizzes", __name__)

SUBJECTS = [
    "Python Programming",
    "Mathematics",
    "Science",
    "Artificial Intelligence",
    "Data Structures",
]


@quizzes_bp.route("/quizzes", methods=["GET", "POST"])
@login_required
def index():
    generated_questions = session.get("active_quiz_questions")
    quiz_meta = session.get("active_quiz_meta")
    evaluation = None
    ai_notice = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "generate":
            subject = request.form.get("subject", "Python Programming")
            topic = request.form.get("topic", "General Concepts").strip() or "General Concepts"
            difficulty = request.form.get("difficulty", "Beginner")
            num_q = request.form.get("num_questions", type=int) or 5

            ai_res = generate_ai_quiz(subject, topic, difficulty, num_q)
            if ai_res["success"] and ai_res["questions"]:
                generated_questions = ai_res["questions"]
            else:
                ai_notice = ai_res.get("error")
                # Fallback to curated DB questions for that subject
                db_qs = QuizQuestion.query.filter_by(subject=subject).limit(num_q).all()
                if not db_qs:
                    db_qs = QuizQuestion.query.limit(num_q).all()
                generated_questions = [
                    {
                        "question_text": q.question_text,
                        "option_a": q.option_a,
                        "option_b": q.option_b,
                        "option_c": q.option_c,
                        "option_d": q.option_d,
                        "correct_option": q.correct_option,
                        "explanation": q.explanation,
                    }
                    for q in db_qs
                ]

            quiz_meta = {"subject": subject, "topic": topic, "difficulty": difficulty}
            session["active_quiz_questions"] = generated_questions
            session["active_quiz_meta"] = quiz_meta

        elif action == "submit" and generated_questions:
            score = 0
            details = []
            for idx, q in enumerate(generated_questions):
                user_ans = request.form.get(f"q_{idx}", "")
                is_correct = user_ans == q["correct_option"]
                if is_correct:
                    score += 1
                details.append(
                    {
                        "question": q["question_text"],
                        "user_answer": user_ans or "Not answered",
                        "correct_option": q["correct_option"],
                        "is_correct": is_correct,
                        "explanation": q["explanation"],
                    }
                )

            total = len(generated_questions)
            meta = quiz_meta or {"subject": "General", "topic": "Practice", "difficulty": "Beginner"}

            qr = QuizResult(
                user_id=current_user.id,
                subject=meta["subject"],
                topic=meta["topic"],
                score=score,
                total_questions=total,
                difficulty=meta["difficulty"],
                details_json=json.dumps(details),
            )
            db.session.add(qr)
            db.session.add(
                ActivityLog(
                    user_id=current_user.id,
                    action_type="quiz",
                    description=f"Scored {score}/{total} on {meta['subject']} ({meta['topic']})",
                    minutes_spent=10,
                )
            )
            current_user.total_learning_minutes += 10
            db.session.commit()

            evaluation = {"score": score, "total": total, "details": details, "meta": meta}
            session.pop("active_quiz_questions", None)
            session.pop("active_quiz_meta", None)
            generated_questions = None
            flash(f"Quiz submitted! You scored {score}/{total}.", "success")

    past_results = (
        QuizResult.query.filter_by(user_id=current_user.id)
        .order_by(QuizResult.created_at.desc())
        .limit(8)
        .all()
    )

    return render_template(
        "quizzes.html",
        subjects=SUBJECTS,
        questions=generated_questions,
        quiz_meta=quiz_meta,
        evaluation=evaluation,
        past_results=past_results,
        ai_configured=is_ai_configured(),
        ai_notice=ai_notice,
    )
