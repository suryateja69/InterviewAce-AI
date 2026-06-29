import re
import streamlit as st

from gemini_client import generate_response
from prompts import create_questions_prompt, create_evaluation_prompt
from history import save_history, load_history
from reports import create_download_report


st.set_page_config(
    page_title="InterviewAce AI",
    page_icon="🎯",
    layout="wide"
)

SKILLS = [
    "Python", "Java", "C++", "SQL", "Machine Learning", "Deep Learning",
    "Data Analysis", "Statistics", "DSA", "DBMS", "OOP",
    "HTML/CSS", "JavaScript", "React", "Git", "Docker",
    "Prompt Engineering", "Cloud Computing"
]

CAREER_GOALS = [
    "Not Sure", "AI/ML Engineer", "Data Scientist", "Data Analyst",
    "Python Developer", "Backend Developer", "Software Engineer",
    "Full Stack Developer", "Prompt Engineer", "LLM Developer"
]


def load_css():
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%);
    }

    .hero-box {
        padding: 45px;
        border-radius: 24px;
        background: linear-gradient(135deg, #2563eb 0%, #4f46e5 100%);
        color: white;
        text-align: center;
        box-shadow: 0 12px 30px rgba(37, 99, 235, 0.25);
    }

    .hero-title {
        font-size: 52px;
        font-weight: 800;
        margin-bottom: 10px;
    }

    .hero-subtitle {
        font-size: 22px;
        margin-bottom: 20px;
        opacity: 0.95;
    }

    .feature-card {
        padding: 25px;
        border-radius: 18px;
        background: white;
        border: 1px solid #e5e7eb;
        box-shadow: 0 6px 18px rgba(0,0,0,0.05);
        min-height: 170px;
    }

    .feature-card h3 {
        color: #111827;
        margin-bottom: 10px;
    }

    .feature-card p {
        color: #4b5563;
        font-size: 15px;
        line-height: 1.6;
    }

    .section-heading {
        font-size: 28px;
        font-weight: 700;
        margin-top: 30px;
        margin-bottom: 15px;
        color: #111827;
    }

    div.stButton > button {
        background-color: #2563eb;
        color: white;
        border-radius: 12px;
        padding: 0.7rem 1.3rem;
        font-weight: 700;
        border: none;
    }

    div.stButton > button:hover {
        background-color: #1d4ed8;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

def init_state():
    defaults = {
        "page": "Home",
        "candidate": None,
        "questions": [],
        "answers": [],
        "current_question": 0,
        "report": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def parse_questions(text):
    questions = []
    for line in text.split("\n"):
        line = line.strip()
        if line:
            line = re.sub(r"^\d+[\).\-\s]+", "", line)
            questions.append(line)
    return questions


def navbar():
    st.markdown("## 🎯 InterviewAce AI")
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state.page = "Home"

    with c2:
        if st.button("👤 Setup", use_container_width=True):
            st.session_state.page = "Setup"

    with c3:
        if st.button("💬 Interview", use_container_width=True):
            st.session_state.page = "Interview"

    with c4:
        if st.button("📊 Career Insights", use_container_width=True):
            st.session_state.page = "Career"

    st.markdown("---")


def home_page():
    st.markdown("""
    <div class="hero-box">
        <div class="hero-title">🎯 InterviewAce AI</div>
        <div class="hero-subtitle">Ace Your Interview with Smart Career Insights</div>
        <p>
            Practice interviews, receive performance feedback, and discover the career roles
            that best match your skills and answers.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    if st.button("🚀 Start Interview Setup", use_container_width=True):
        st.session_state.page = "Setup"
        st.rerun()

    st.markdown('<div class="section-heading">Core Features</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="feature-card">
            <h3>🎤 Mock Interview</h3>
            <p>Generate personalized interview questions based on your selected skills, goal, and difficulty level.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature-card">
            <h3>📊 Career Insights</h3>
            <p>Receive a structured evaluation with scores, strengths, weaknesses, and practical suggestions.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="feature-card">
            <h3>🎯 Role Matching</h3>
            <p>Discover suitable career roles based on your interview answers and self-rated skills.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-heading">How It Works</div>', unsafe_allow_html=True)

    st.success("1. Complete your interview setup")
    st.success("2. Select skills and rate your confidence")
    st.success("3. Answer generated interview questions")
    st.success("4. Download your Career Insights report")


def setup_page():
    st.title("👤 Interview Setup")
    st.write("Enter your details and skills to generate a personalized interview.")

    st.markdown('<div class="section-heading">👤 Candidate Details</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        name = st.text_input("Full Name")

    with c2:
        status = st.selectbox(
            "Current Status",
            ["Student", "Fresher", "Working Professional"]
        )

    with c3:
        experience = st.selectbox(
            "Experience",
            ["No Experience", "0-1 Year", "1-2 Years", "3+ Years"]
        )

    st.markdown('<div class="section-heading">🎯 Interview Settings</div>', unsafe_allow_html=True)

    c4, c5, c6, c7 = st.columns(4)

    with c4:
        career_goal = st.selectbox("Career Goal", CAREER_GOALS)

    with c5:
        interview_type = st.selectbox("Interview Type", ["HR", "Technical", "Mixed"])

    with c6:
        difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

    with c7:
        question_count = st.selectbox("Questions", [3, 5, 10])

    st.markdown('<div class="section-heading">💻 Skills</div>', unsafe_allow_html=True)

    selected_skills = st.multiselect(
        "Select the skills you want to be interviewed on",
        SKILLS
    )

    ratings = {}

    if selected_skills:
        st.markdown('<div class="section-heading">⭐ Self Confidence</div>', unsafe_allow_html=True)

        for skill in selected_skills:
            ratings[skill] = st.slider(
                f"{skill}",
                1,
                5,
                3,
                help="1 = Beginner, 5 = Very Confident"
            )

    st.markdown("---")

    if st.button("🚀 Generate Interview", use_container_width=True):
        if not name.strip():
            st.error("Please enter your name.")
            return

        if not selected_skills:
            st.error("Please select at least one skill.")
            return

        candidate = {
            "name": name.strip(),
            "status": status,
            "experience": experience,
            "career_goal": career_goal,
            "skills": selected_skills,
            "ratings": ratings,
            "interview_type": interview_type,
            "difficulty": difficulty,
            "question_count": question_count,
        }

        with st.spinner("Generating interview questions..."):
            response = generate_response(create_questions_prompt(candidate))
            questions = parse_questions(response)

        if not questions or response.startswith("Error"):
            st.error(response)
            return

        st.session_state.candidate = candidate
        st.session_state.questions = questions[:question_count]
        st.session_state.answers = []
        st.session_state.current_question = 0
        st.session_state.report = None
        st.session_state.page = "Interview"
        st.rerun()


def interview_page():
    st.title("💬 AI Mock Interview")

    if not st.session_state.candidate:
        st.warning("Please complete the interview setup first.")
        return

    candidate = st.session_state.candidate
    questions = st.session_state.questions
    current = st.session_state.current_question
    total = len(questions)

    if current >= total:
        st.session_state.page = "Career"
        st.rerun()

    # Candidate Summary
    st.info(
        f"👤 **{candidate['name']}** | "
        f"🎯 **Goal:** {candidate['career_goal']} | "
        f"📝 **Interview:** {candidate['interview_type']} | "
        f"⭐ **Difficulty:** {candidate['difficulty']}"
    )

    # Progress
    progress = current / total
    st.progress(progress)

    c1, c2 = st.columns([3, 1])

    with c1:
        st.markdown(f"### Question {current + 1} of {total}")

    with c2:
        st.metric("Completed", f"{current}/{total}")

    st.markdown("---")

    st.markdown("### 📌 Interview Question")

    st.warning(questions[current])

    answer = st.text_area(
        "Type your answer below",
        height=220,
        placeholder="Write your answer here...",
        key=f"answer_{current}"
    )

    st.markdown("")

    if st.button("✅ Submit Answer", use_container_width=True):

        if answer.strip() == "":
            st.error("Please answer the question before continuing.")
            return

        st.session_state.answers.append({
            "question": questions[current],
            "answer": answer.strip()
        })

        st.session_state.current_question += 1

        if st.session_state.current_question < total:
            st.success("Answer saved. Loading next question...")
        else:
            st.success("Interview completed! Preparing your Career Insights...")

        st.rerun()


def career_page():
    st.title("📊 Career Insights")

    if not st.session_state.candidate or not st.session_state.answers:
        st.warning("No completed interview found.")
        return

    candidate = st.session_state.candidate

    if st.session_state.report is None:
        with st.spinner("Generating final report..."):
            report = generate_response(
                create_evaluation_prompt(candidate, st.session_state.answers)
            )
            st.session_state.report = report
            save_history(candidate, report)

    st.success("Interview completed successfully.")
    st.balloons()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Candidate", candidate["name"])

    with c2:
        st.metric("Career Goal", candidate["career_goal"])

    with c3:
        st.metric("Questions Answered", len(st.session_state.answers))

    st.markdown("---")

    st.markdown("### 📄 Final Evaluation Report")
    st.markdown(st.session_state.report)

    report_text = create_download_report(candidate, st.session_state.report)

    st.download_button(
        "📥 Download Career Report",
        data=report_text,
        file_name="interviewace_career_report.md",
        mime="text/markdown",
        use_container_width=True
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Start New Interview", use_container_width=True):
            st.session_state.page = "Setup"
            st.session_state.candidate = None
            st.session_state.questions = []
            st.session_state.answers = []
            st.session_state.current_question = 0
            st.session_state.report = None
            st.rerun()

    with col2:
        with st.expander("💾 Interview History"):
            history = load_history()

    if not history:
        st.info("No saved interviews yet.")
    else:
        st.write(f"Total saved interviews: {len(history)}")

        for i, item in enumerate(reversed(history[-5:]), start=1):
            st.markdown("---")
            st.write(f"**Interview {i}**")
            st.write(f"**Name:** {item.get('name', 'N/A')}")
            st.write(f"**Career Goal:** {item.get('career_goal', 'N/A')}")
            st.write(f"**Date:** {item.get('date', 'N/A')}")


init_state()
load_css()
navbar()

if st.session_state.page == "Home":
    home_page()
elif st.session_state.page == "Setup":
    setup_page()
elif st.session_state.page == "Interview":
    interview_page()
elif st.session_state.page == "Career":
    career_page()
st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:gray; padding:15px;">
        <b>InterviewAce AI v1.0</b><br>
        Built with ❤️ using <b>Python</b>, <b>Streamlit</b> and <b>Google Gemini API</b>
    </div>
    """,
    unsafe_allow_html=True
)