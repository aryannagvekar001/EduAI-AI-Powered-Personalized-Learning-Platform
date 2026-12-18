from models import Chapter, Course, Lesson, QuizQuestion, db


def seed_database():
    """Populate initial courses, chapters, lessons, and sample quiz questions if empty."""
    if Course.query.first() is not None:
        return

    courses_data = [
        {
            "title": "Python Programming Fundamentals",
            "subject": "Python Programming",
            "description": "Master Python from scratch: variables, control flow, functions, and object-oriented programming.",
            "difficulty": "Beginner",
            "icon": "bi-code-slash",
            "estimated_hours": 6.0,
            "chapters": [
                {
                    "title": "Getting Started with Python",
                    "lessons": [
                        {
                            "title": "Variables and Data Types",
                            "description": "Learn how Python stores numbers, strings, and booleans in memory.",
                            "duration_minutes": 15,
                            "difficulty": "Beginner",
                            "content": (
                                "In Python, variables are created when you assign a value to them. "
                                "You do not need to declare their type explicitly.\n\n"
                                "Common built-in data types:\n"
                                "- int: Whole numbers like 42, -7\n"
                                "- float: Decimal numbers like 3.14, 0.5\n"
                                "- str: Text wrapped in quotes, e.g., 'EduAI'\n"
                                "- bool: True or False\n\n"
                                "Example:\n"
                                "name = 'Aryan'\n"
                                "age = 20\n"
                                "is_student = True\n"
                                "print(f'{name} is {age} years old.')"
                            ),
                        },
                        {
                            "title": "Control Flow: If, Elif, Else",
                            "description": "Make decisions in your code using conditional statements.",
                            "duration_minutes": 20,
                            "difficulty": "Beginner",
                            "content": (
                                "Conditional statements allow your program to execute different code blocks "
                                "depending on whether a condition evaluates to True or False.\n\n"
                                "Example:\n"
                                "score = 85\n"
                                "if score >= 90:\n"
                                "    print('Grade: A')\n"
                                "elif score >= 75:\n"
                                "    print('Grade: B')\n"
                                "else:\n"
                                "    print('Keep practicing!')"
                            ),
                        },
                    ],
                },
                {
                    "title": "Functions and Loops",
                    "lessons": [
                        {
                            "title": "For and While Loops",
                            "description": "Automate repetitive tasks using Python loops.",
                            "duration_minutes": 20,
                            "difficulty": "Beginner",
                            "content": (
                                "Loops let you repeat a block of code multiple times.\n\n"
                                "A 'for' loop iterates over a sequence (like a list or range):\n"
                                "for i in range(5):\n"
                                "    print('Step', i)\n\n"
                                "A 'while' loop runs as long as a condition is True:\n"
                                "count = 3\n"
                                "while count > 0:\n"
                                "    print(count)\n"
                                "    count -= 1"
                            ),
                        },
                        {
                            "title": "Defining Reusable Functions",
                            "description": "Write modular, reusable code with def, parameters, and return values.",
                            "duration_minutes": 25,
                            "difficulty": "Intermediate",
                            "content": (
                                "Functions group related statements together to perform a specific task.\n\n"
                                "Example:\n"
                                "def calculate_average(numbers):\n"
                                "    return sum(numbers) / len(numbers)\n\n"
                                "avg = calculate_average([80, 90, 100])\n"
                                "print('Average:', avg)"
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "title": "Essential Mathematics for Problem Solving",
            "subject": "Mathematics",
            "description": "Build a strong foundation in algebra, linear equations, functions, and probability.",
            "difficulty": "Beginner",
            "icon": "bi-calculator",
            "estimated_hours": 5.0,
            "chapters": [
                {
                    "title": "Algebra & Linear Equations",
                    "lessons": [
                        {
                            "title": "Solving Linear Equations",
                            "description": "Understand variables, constants, and balancing equations.",
                            "duration_minutes": 20,
                            "difficulty": "Beginner",
                            "content": (
                                "A linear equation has the form ax + b = c, where x is the unknown variable.\n\n"
                                "To solve 2x + 4 = 12:\n"
                                "1. Subtract 4 from both sides: 2x = 8\n"
                                "2. Divide both sides by 2: x = 4\n\n"
                                "Always perform the same operation on both sides to keep the equation balanced."
                            ),
                        },
                        {
                            "title": "Quadratic Equations & Factoring",
                            "description": "Solve second-degree equations using factoring and the quadratic formula.",
                            "duration_minutes": 25,
                            "difficulty": "Intermediate",
                            "content": (
                                "A quadratic equation has the form ax² + bx + c = 0.\n\n"
                                "The quadratic formula is:\n"
                                "x = (-b ± √(b² - 4ac)) / (2a)\n\n"
                                "The term (b² - 4ac) is called the discriminant and tells you how many real solutions exist."
                            ),
                        },
                    ],
                },
                {
                    "title": "Probability & Statistics",
                    "lessons": [
                        {
                            "title": "Introduction to Probability",
                            "description": "Calculate the likelihood of events occurring.",
                            "duration_minutes": 20,
                            "difficulty": "Beginner",
                            "content": (
                                "Probability measures how likely an event is to happen, on a scale from 0 to 1.\n\n"
                                "Formula:\n"
                                "P(Event) = (Number of favorable outcomes) / (Total number of possible outcomes)\n\n"
                                "For example, rolling a 3 on a fair 6-sided die has P(3) = 1/6."
                            ),
                        }
                    ],
                },
            ],
        },
        {
            "title": "Foundations of Natural Science",
            "subject": "Science",
            "description": "Explore physics, chemistry, and biology concepts that explain how the world works.",
            "difficulty": "Beginner",
            "icon": "bi-atom",
            "estimated_hours": 4.5,
            "chapters": [
                {
                    "title": "Physics: Motion & Energy",
                    "lessons": [
                        {
                            "title": "Newton's Laws of Motion",
                            "description": "Understand inertia, force, mass, acceleration, and action-reaction.",
                            "duration_minutes": 20,
                            "difficulty": "Beginner",
                            "content": (
                                "1. First Law (Inertia): An object at rest stays at rest, and an object in motion "
                                "stays in motion unless acted upon by an external force.\n"
                                "2. Second Law: Force equals mass times acceleration (F = m × a).\n"
                                "3. Third Law: For every action, there is an equal and opposite reaction."
                            ),
                        },
                        {
                            "title": "Conservation of Energy",
                            "description": "Learn how kinetic and potential energy transform.",
                            "duration_minutes": 18,
                            "difficulty": "Intermediate",
                            "content": (
                                "Energy cannot be created or destroyed; it only transforms from one form to another.\n\n"
                                "Kinetic Energy (KE) = ½mv²\n"
                                "Potential Energy (PE) = mgh\n\n"
                                "At the top of a hill, a roller coaster has maximum potential energy. As it descends, "
                                "potential energy converts into kinetic energy."
                            ),
                        },
                    ],
                }
            ],
        },
        {
            "title": "Artificial Intelligence & Machine Learning",
            "subject": "Artificial Intelligence",
            "description": "Understand how AI systems learn from data, neural networks, and ethical AI.",
            "difficulty": "Intermediate",
            "icon": "bi-cpu",
            "estimated_hours": 6.5,
            "chapters": [
                {
                    "title": "Core AI Concepts",
                    "lessons": [
                        {
                            "title": "What is Machine Learning?",
                            "description": "Supervised, unsupervised, and reinforcement learning explained simply.",
                            "duration_minutes": 20,
                            "difficulty": "Beginner",
                            "content": (
                                "Machine Learning (ML) is a subset of AI where computers learn patterns from data "
                                "instead of being explicitly programmed.\n\n"
                                "Three main paradigms:\n"
                                "- Supervised Learning: Learning from labeled examples (e.g., spam detection).\n"
                                "- Unsupervised Learning: Finding hidden patterns in unlabeled data (e.g., customer segmentation).\n"
                                "- Reinforcement Learning: Learning through trial and error with rewards."
                            ),
                        },
                        {
                            "title": "Neural Networks & Deep Learning",
                            "description": "How artificial neurons, layers, and weights work together.",
                            "duration_minutes": 25,
                            "difficulty": "Intermediate",
                            "content": (
                                "Artificial Neural Networks are inspired by the human brain. They consist of:\n"
                                "- Input Layer: Receives raw features\n"
                                "- Hidden Layers: Extract patterns using weights and activation functions\n"
                                "- Output Layer: Produces the final prediction\n\n"
                                "Training adjusts the weights using backpropagation to minimize prediction error."
                            ),
                        },
                    ],
                }
            ],
        },
        {
            "title": "Data Structures & Algorithms",
            "subject": "Data Structures",
            "description": "Learn arrays, linked lists, stacks, queues, trees, and Big-O complexity.",
            "difficulty": "Intermediate",
            "icon": "bi-diagram-3",
            "estimated_hours": 7.0,
            "chapters": [
                {
                    "title": "Linear Data Structures",
                    "lessons": [
                        {
                            "title": "Arrays and Time Complexity",
                            "description": "Understand contiguous memory and Big-O notation.",
                            "duration_minutes": 20,
                            "difficulty": "Beginner",
                            "content": (
                                "An array stores elements in contiguous memory locations, allowing O(1) instant access by index.\n\n"
                                "Common operations:\n"
                                "- Access by index: O(1)\n"
                                "- Search (unsorted): O(n)\n"
                                "- Insert/Delete at end: O(1) amortized"
                            ),
                        },
                        {
                            "title": "Stacks and Queues",
                            "description": "Master LIFO (Last-In, First-Out) and FIFO (First-In, First-Out) structures.",
                            "duration_minutes": 22,
                            "difficulty": "Intermediate",
                            "content": (
                                "Stack (LIFO): Like a stack of plates. Push adds to the top, Pop removes from the top.\n"
                                "Used in: Undo/Redo, browser history, function call stacks.\n\n"
                                "Queue (FIFO): Like a line at a ticket counter. Enqueue adds to the back, Dequeue removes from the front.\n"
                                "Used in: Task scheduling, print queues, BFS."
                            ),
                        },
                    ],
                }
            ],
        },
    ]

    for c_data in courses_data:
        course = Course(
            title=c_data["title"],
            subject=c_data["subject"],
            description=c_data["description"],
            difficulty=c_data["difficulty"],
            icon=c_data["icon"],
            estimated_hours=c_data["estimated_hours"],
        )
        db.session.add(course)
        db.session.flush()

        for ch_idx, ch_data in enumerate(c_data["chapters"], start=1):
            chapter = Chapter(course_id=course.id, title=ch_data["title"], order_index=ch_idx)
            db.session.add(chapter)
            db.session.flush()

            for l_idx, l_data in enumerate(ch_data["lessons"], start=1):
                lesson = Lesson(
                    chapter_id=chapter.id,
                    title=l_data["title"],
                    description=l_data["description"],
                    content=l_data["content"],
                    duration_minutes=l_data["duration_minutes"],
                    order_index=l_idx,
                    difficulty=l_data["difficulty"],
                )
                db.session.add(lesson)

    sample_questions = [
        QuizQuestion(
            subject="Python Programming",
            topic="Variables and Data Types",
            difficulty="Beginner",
            question_text="Which data type in Python is used to store True or False values?",
            option_a="int",
            option_b="str",
            option_c="bool",
            option_d="float",
            correct_option="C",
            explanation="In Python, 'bool' (boolean) represents truth values: True or False.",
        ),
        QuizQuestion(
            subject="Python Programming",
            topic="Functions and Loops",
            difficulty="Beginner",
            question_text="Which keyword is used to define a function in Python?",
            option_a="func",
            option_b="def",
            option_c="function",
            option_d="define",
            correct_option="B",
            explanation="Python uses the 'def' keyword followed by the function name and parentheses.",
        ),
        QuizQuestion(
            subject="Mathematics",
            topic="Linear Equations",
            difficulty="Beginner",
            question_text="Solve for x: 3x + 6 = 21",
            option_a="x = 3",
            option_b="x = 5",
            option_c="x = 7",
            option_d="x = 9",
            correct_option="B",
            explanation="Subtract 6 from both sides: 3x = 15. Divide by 3: x = 5.",
        ),
        QuizQuestion(
            subject="Science",
            topic="Newton's Laws",
            difficulty="Beginner",
            question_text="According to Newton's Second Law, Force equals:",
            option_a="Mass × Velocity",
            option_b="Mass ÷ Acceleration",
            option_c="Mass × Acceleration",
            option_d="Weight × Height",
            correct_option="C",
            explanation="Newton's Second Law states that F = m × a (Force = Mass × Acceleration).",
        ),
        QuizQuestion(
            subject="Artificial Intelligence",
            topic="Machine Learning",
            difficulty="Beginner",
            question_text="Which type of Machine Learning uses labeled training data?",
            option_a="Unsupervised Learning",
            option_b="Supervised Learning",
            option_c="Reinforcement Learning",
            option_d="Clustering",
            correct_option="B",
            explanation="Supervised Learning trains models on input-output pairs where the correct answer (label) is known.",
        ),
        QuizQuestion(
            subject="Data Structures",
            topic="Stacks and Queues",
            difficulty="Intermediate",
            question_text="Which principle does a Stack data structure follow?",
            option_a="FIFO (First-In, First-Out)",
            option_b="LIFO (Last-In, First-Out)",
            option_c="Random Access",
            option_d="Priority Order",
            correct_option="B",
            explanation="A Stack follows LIFO: the last element pushed onto the stack is the first one popped off.",
        ),
    ]
    db.session.add_all(sample_questions)
    db.session.commit()
