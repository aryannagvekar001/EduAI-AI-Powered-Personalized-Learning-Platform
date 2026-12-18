# 🎓 EduAI – AI-Powered Personalized Learning Platform

### Learn Smarter. Learn Personally.

EduAI is an AI-powered educational platform designed to address the problem of limited access to structured and personalized learning.

Aligned with **UN Sustainable Development Goal 4 (Quality Education)**, EduAI aims to make quality education more accessible, affordable, and inclusive through artificial intelligence.

The platform provides personalized learning paths, an AI chatbot tutor, intelligent assessments, and progress tracking to help students learn at their own pace.

---

## 🌍 SDG Alignment – Goal 4: Quality Education

**Problem Statement:** Limited access to structured learning.

Many students lack access to quality educational resources, personalized guidance, and affordable tutoring.

**Our Solution:**

EduAI uses artificial intelligence to provide an accessible learning environment where students can:
- Learn according to their knowledge level.
- Get instant answers to their questions.
- Follow structured learning paths.
- Identify strengths and weaknesses.
- Track their academic progress.

Our goal is to reduce educational barriers and promote equal learning opportunities.

---

## ✨ Key Features

### 🤖 1. AI Chatbot Tutor
- Interactive AI-powered learning assistant.
- Instant answers to educational questions.
- Beginner-friendly explanations.
- Step-by-step problem-solving.
- Interactive conversations.

### 🧠 2. Personalized Learning
- Analyzes student knowledge and performance.
- Identifies strong and weak topics.
- Recommends relevant learning materials.
- Adjusts learning difficulty according to performance.

### 📚 3. Structured Learning
- Organized courses and subjects.
- Chapters and topic-wise lessons.
- Course completion tracking.
- Continue learning from where you left off.

### 📝 4. AI Quiz Generator
- Generates topic-based quizzes.
- Multiple-choice questions.
- Automatic answer evaluation.
- Performance analysis and explanations.

### 📅 5. AI Study Planner
- Personalized study schedules.
- Daily learning goals.
- Subject-wise planning.
- Learning activity tracking.

### 📊 6. Progress Tracking
- Tracks learning progress.
- Displays quiz performance.
- Identifies areas requiring improvement.
- Visualizes learning activities.

### ♿ 7. Accessible Education
- Multilingual learning support.
- Text-to-speech accessibility.
- Beginner-friendly explanations.
- Designed to make education more inclusive.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework |
| HTML5 | Frontend structure |
| CSS3 | UI styling |
| JavaScript | Frontend interactions |
| Bootstrap 5 | Responsive UI |
| SQLite | Database |
| SQLAlchemy | Database management |
| Google Gemini API | AI-powered functionalities |

---

## 🎨 UI Design

EduAI features a modern dark-themed interface designed for a clean and distraction-free learning experience.

- Dark navy and charcoal background.
- Modern dashboard layout.
- Clean sidebar navigation.
- Responsive components.
- Interactive learning cards.
- Professional typography.

---

## 📂 Project Structure

```text
EduAI/
│
├── app.py
├── config.py
├── models.py
├── requirements.txt
├── .env
│
├── routes/
│   ├── auth.py
│   ├── dashboard.py
│   ├── learning.py
│   ├── tutor.py
│   ├── quizzes.py
│   └── progress.py
│
├── services/
│   ├── ai_service.py
│   ├── recommendation.py
│   └── quiz_generator.py
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── learning.html
│   ├── tutor.html
│   ├── personalized.html
│   ├── quizzes.html
│   ├── planner.html
│   ├── progress.html
│   └── login.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│
└── instance/
    └── eduai.db
```

---

## ⚙️ Installation and Setup

Follow these steps to run EduAI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/EduAI.git
```

### 2. Navigate to the Project Directory

```bash
cd EduAI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never share your API key publicly.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🔐 Security

- Passwords should be securely hashed.
- API keys are stored in environment variables.
- Sensitive configuration files are excluded from Git.
- Student data should be protected against unauthorized access.

---

## 🎯 Future Enhancements

- Voice-based AI tutoring.
- Offline learning support.
- Image-based doubt solving.
- PDF study material analysis.
- Advanced adaptive learning algorithms.
- Teacher and parent dashboards.
- Peer-to-peer learning.
- Career and skill recommendations.

---

## 🌱 Impact

EduAI aims to contribute to a more inclusive educational ecosystem by:

- Reducing barriers to quality education.
- Providing affordable AI-powered tutoring.
- Supporting students with different learning abilities.
- Promoting self-paced learning.
- Improving access to structured educational resources.

**Quality education should be accessible to everyone, not just a privilege for a few.**

---

## 👨‍💻 Project Information

**Project Name:** EduAI  
**Domain:** Artificial Intelligence / Education Technology  
**SDG:** United Nations SDG 4 – Quality Education  
**Backend:** Python Flask  
**Database:** SQLite  

---

### ⭐ Support

If you find this project interesting, consider giving this repository a star!

**EduAI – Learn Smarter. Learn Personally.**
