import streamlit as st

from config.settings import CAREER_DOMAINS
from services.career_analyzer import analyze_student_profile
from utils.validators import validate_profile


# ==========================================
# Page Setup & Session State
# ==========================================
st.set_page_config(
    page_title="Student Career & Placement Readiness Analyzer",
    page_icon="🎓",
    layout="wide",
)

# Remember current screen and analysis report across clicks
if "page" not in st.session_state:
    st.session_state.page = "Home"

if "report" not in st.session_state:
    st.session_state.report = None


# ==========================================
# Screen 1: Home Page
# ==========================================
def show_home_page():
    st.title("🎓 AI-Powered Student Career & Placement Readiness Analyzer")
    st.write(
        "Evaluate your academic background, technical skills, and projects against "
        "your target tech job role using Groq and LangChain."
    )

    st.subheader("Main Features")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
            - **Profile & Skill Evaluation:** Checks claimed skills vs. project evidence.
            - **Skill Gap Analysis:** Highlights missing skills for your target role.
            - **Placement Readiness Score:** Weighted educational self-assessment (0–100).
            """
        )
    with col2:
        st.markdown(
            """
            - **Job Role Recommendations:** Suggests realistic roles matching your profile.
            - **Personalized Learning Roadmap:** Week-by-week action plan.
            - **Interview Preparation:** Technical, Coding, Project, and HR questions.
            """
        )

    st.info(
        "Note: This tool provides educational career guidance only. "
        "It is not a guaranteed hiring prediction."
    )

    if st.button("Start Analysis →", type="primary"):
        st.session_state.page = "Student Profile Form"
        st.rerun()


# ==========================================
# Screen 2: Student Profile Form
# ==========================================
def show_profile_form():
    st.title("📝 Student Profile Form")
    st.write("Fill in your details below. Fields marked with * are required.")

    programming_options = [
        "Python", "Java", "C", "C++", "JavaScript", "R", "SQL", "TypeScript", "Go"
    ]
    technical_options = [
        "SQL", "Excel", "Pandas", "NumPy", "Data Visualization", "Power BI", "Tableau",
        "Statistics", "Machine Learning", "Deep Learning", "NLP", "Computer Vision",
        "Generative AI", "LangChain", "Streamlit", "FastAPI", "Git & GitHub", "Docker", "Cloud (AWS/GCP/Azure)"
    ]

    with st.form("student_profile_form", enter_to_submit=False):
        # Section 1: Personal and Academic Details
        st.subheader("1. Personal & Academic Details")
        col1, col2 = st.columns(2)
        with col1:
            student_name = st.text_input("Student Name *", placeholder="e.g., Rahul Sharma")
            qualification = st.selectbox(
                "Qualification *",
                ["B.Tech", "B.E.", "B.Sc", "BCA", "M.Tech", "MCA", "M.Sc", "Other"],
            )
            graduation_year = st.number_input(
                "Graduation Year *", min_value=2000, max_value=2035, value=2026, step=1
            )
        with col2:
            email = st.text_input("Email (Optional)", placeholder="e.g., rahul@example.com")
            branch = st.text_input("Branch / Specialization *", placeholder="e.g., CSE, Data Science, IT, ECE")
            academic_scale = st.selectbox(
                "Academic Score Scale *",
                ["CGPA (out of 10)", "Percentage (%)", "GPA (out of 4)"],
            )
            academic_score_value = st.number_input(
                "Academic Score *", min_value=0.0, max_value=100.0, value=8.0, step=0.1
            )

        # Section 2: Technical Skills
        st.subheader("2. Technical Skills")
        programming_skills = st.multiselect("Programming Skills", programming_options)
        other_programming = st.text_input(
            "Other Programming Skills (comma-separated, optional)", placeholder="e.g., Scala, Rust"
        )

        technical_skills = st.multiselect("Technical Skills & Tools", technical_options)
        other_technical = st.text_input(
            "Other Technical Skills (comma-separated, optional)", placeholder="e.g., PySpark, Airflow"
        )

        # Section 3: Project & Internship Experience
        st.subheader("3. Project & Internship Experience")
        projects = st.text_area(
            "Projects (Describe what you built and tools used)",
            placeholder="e.g., Built a Credit Card Default Prediction app using Python, XGBoost, and Streamlit.",
            height=110,
        )
        internships = st.text_area(
            "Internship Experience (Optional)",
            placeholder="e.g., 2-month Data Science Intern working on EDA and dashboards.",
            height=80,
        )
        certifications = st.text_area(
            "Certifications (Optional)",
            placeholder="e.g., Python for Data Science, SQL Basics.",
            height=70,
        )

        # Section 4: Career Preferences
        st.subheader("4. Career Preferences")
        col3, col4 = st.columns(2)
        with col3:
            career_interest = st.selectbox("Career Interest Domain *", CAREER_DOMAINS)
        with col4:
            target_role = st.selectbox("Preferred Target Job Role *", CAREER_DOMAINS)

        submitted = st.form_submit_button(
            "Analyze My Profile",
            type="primary",
            shortcut="Ctrl+Enter",
        )

    if submitted:
        # Combine selected skills with any extra comma-separated skills
        all_programming = programming_skills + [s.strip() for s in other_programming.split(",") if s.strip()]
        all_technical = technical_skills + [s.strip() for s in other_technical.split(",") if s.strip()]

        profile = {
            "student_name": student_name,
            "email": email,
            "qualification": qualification,
            "branch": branch,
            "graduation_year": int(graduation_year),
            "academic_score_value": float(academic_score_value),
            "academic_scale": academic_scale,
            "programming_skills": all_programming,
            "technical_skills": all_technical,
            "projects": projects,
            "internships": internships,
            "certifications": certifications,
            "career_interest": career_interest,
            "target_role": target_role,
        }

        # Validate inputs before calling Gemini
        errors = validate_profile(profile)
        if errors:
            for err in errors:
                st.error(err)
            return

        # Run the LangChain + Gemini analysis
        with st.spinner("Analyzing your profile with Groq... This takes about 15–25 seconds."):
            try:
                report = analyze_student_profile(profile)
                st.session_state.report = report
                st.session_state.page = "Analysis Dashboard"
                st.rerun()
            except Exception as e:
                st.error(
                    "Could not complete the analysis. Please verify your API key, "
                    "internet connection, and try again."
                )
                with st.expander("Technical Error Details"):
                    st.write(str(e))


# ==========================================
# Screen 3: Analysis Dashboard
# ==========================================
def show_analysis_dashboard():
    st.title("📊 Career Analysis Dashboard")

    report = st.session_state.report
    if report is None:
        st.warning("No analysis found yet. Please fill out the Student Profile Form first.")
        return

    # Top metrics row
    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric("Target Role", report.target_role)
        st.metric("Placement Readiness Score", f"{report.readiness_score:.1f} / 100")
        st.progress(int(report.readiness_score))
    with col2:
        st.subheader("Profile Summary")
        st.write(report.student_summary)
        st.caption(f"**Score Explanation:** {report.score_explanation}")

    st.divider()

    # Strengths & Limitations
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("✅ Identified Strengths")
        for strength in report.strengths:
            st.markdown(f"- {strength}")
    with col4:
        st.subheader("⚠️ Missing Evidence / Limitations")
        if report.limitations:
            for item in report.limitations:
                st.markdown(f"- {item}")
        else:
            st.write("No major evidence gaps noted.")

    st.divider()

    # Skill Gap Table
    st.subheader("🎯 Skill Gap Analysis")
    gap_rows = [
        {
            "Skill": gap.skill,
            "Current Evidence": gap.current_evidence,
            "Importance": gap.importance,
            "Recommendation": gap.recommendation,
        }
        for gap in report.skill_gaps
    ]
    st.dataframe(gap_rows, hide_index=True)

    st.divider()

    # Recommended Job Roles
    st.subheader("💼 Recommended Job Roles")
    for role in report.recommended_roles:
        with st.container(border=True):
            st.markdown(f"### {role.job_title}")
            st.write(f"**Why it fits:** {role.reason}")
            st.write(f"**Existing Skills:** {', '.join(role.existing_skills)}")
            missing = ", ".join(role.missing_skills) if role.missing_skills else "None"
            st.write(f"**Missing Skills:** {missing}")
            st.write(f"**Suggested Preparation:** {role.preparation}")

    st.info(
        "Disclaimer: This readiness score and career report are advisory educational "
        "self-assessments and should not be treated as a hiring guarantee."
    )


# ==========================================
# Screen 4: Learning Roadmap
# ==========================================
def show_roadmap_page():
    st.title("🗺️ Personalized Learning Roadmap")

    report = st.session_state.report
    if report is None:
        st.warning("No roadmap available yet. Please submit the Student Profile Form first.")
        return

    st.write(f"Step-by-step preparation plan for **{report.target_role}**:")

    # Overview table
    roadmap_rows = [
        {
            "Timeline": step.week,
            "Skill / Topic": step.skill,
            "Priority": step.priority,
            "Activity": step.activity,
            "Expected Outcome": step.expected_outcome,
        }
        for step in report.learning_roadmap
    ]
    st.dataframe(roadmap_rows, hide_index=True)

    # Detailed cards per week
    st.subheader("Detailed Action Plan")
    for step in report.learning_roadmap:
        with st.container(border=True):
            st.markdown(f"#### {step.week}: {step.skill} (`{step.priority}` Priority)")
            st.write(f"**Why it matters:** {step.why_important}")
            st.write(f"**Activity:** {step.activity}")
            st.write(f"**Expected Outcome:** {step.expected_outcome}")


# ==========================================
# Screen 5: Interview Preparation
# ==========================================
def show_interview_page():
    st.title("🎤 Interview Preparation")

    report = st.session_state.report
    if report is None:
        st.warning("No interview questions available yet. Please submit the Student Profile Form first.")
        return

    st.write(f"Tailored interview preparation for **{report.target_role}**:")

    categories = ["Technical", "Coding", "Project", "HR"]
    tabs = st.tabs(categories)

    for tab, category in zip(tabs, categories):
        with tab:
            questions = [q for q in report.interview_questions if q.category == category]
            if not questions:
                st.write(f"No {category} questions were generated for this profile.")
            else:
                for i, q in enumerate(questions, start=1):
                    with st.container(border=True):
                        st.markdown(f"**Q{i}. {q.question}**")
                        st.caption(f"Revision Topic: {q.topic}")


# ==========================================
# Sidebar Navigation
# ==========================================
PAGES = [
    "Home",
    "Student Profile Form",
    "Analysis Dashboard",
    "Learning Roadmap",
    "Interview Preparation",
]

st.sidebar.title("Navigation")
selected_page = st.sidebar.radio(
    "Go to screen:",
    PAGES,
    index=PAGES.index(st.session_state.page),
)

if selected_page != st.session_state.page:
    st.session_state.page = selected_page
    st.rerun()

# Render the active screen
if st.session_state.page == "Home":
    show_home_page()
elif st.session_state.page == "Student Profile Form":
    show_profile_form()
elif st.session_state.page == "Analysis Dashboard":
    show_analysis_dashboard()
elif st.session_state.page == "Learning Roadmap":
    show_roadmap_page()
elif st.session_state.page == "Interview Preparation":
    show_interview_page()