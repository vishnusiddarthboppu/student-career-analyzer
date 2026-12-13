# 🎓 AI-Powered Student Career & Placement Readiness Analyzer

An end-to-end Generative AI web application built with **Python**, **LangChain**, **Groq**, **Pydantic**, and **Streamlit**. It analyzes a student's academic background, technical skills, projects, and internship experience against a selected target job role and generates a structured career readiness report, personalized learning roadmap, and tailored interview preparation questions.

## 🚀 Live Demo

> **Streamlit App URL:** *(Paste your deployed Streamlit Community Cloud URL here)*

## 📌 Problem Statement & Objective

Students often complete courses in Python, Data Science, Machine Learning, and Generative AI without knowing whether they are genuinely ready for technical interviews or placement drives.

Instead of acting as a generic chatbot, this application uses **LangChain Prompt Templates**, a **Groq Chat Model**, and **Output Parsers (`StrOutputParser` & `PydanticOutputParser`)** to return a structured, evidence-based career assessment that:

* Distinguishes between claimed skills and project-backed evidence.
* Identifies concrete skill gaps for a target job role.
* Calculates a weighted Placement Readiness Score (0–100) with transparent limitations.
* Recommends realistic job roles, a week-by-week learning roadmap, and targeted interview questions.

## ✨ Key Features

1. **5-Screen Interactive Streamlit Interface**
   * **Home Page:** Project overview, key features, and advisory disclaimer.
   * **Student Profile Form:** Structured input form with field validations (supports CGPA, Percentage, and 4-point GPA scales).
   * **Analysis Dashboard:** Profile summary, Placement Readiness Score with progress bar, identified strengths, missing evidence/limitations, Skill Gap table, and Recommended Job Roles.
   * **Learning Roadmap:** Week-by-week action plan displayed as both an overview table and detailed cards.
   * **Interview Preparation:** Role-specific questions organized into **Technical**, **Coding**, **Project**, and **HR** tabs.

2. **8 Supported Career Domains**
   * Data Analyst, Data Scientist, Machine Learning Engineer, AI Engineer, Generative AI Engineer, Python Developer, Business Intelligence Analyst, and Data Engineer.

3. **Modular LangChain Architecture**
   * Uses **5 reusable `ChatPromptTemplate` workflows** (`profile_prompt`, `skill_prompt`, `career_prompt`, `roadmap_prompt`, and `interview_prompt`) instead of a single monolithic prompt.
   * Uses `StrOutputParser` for the plain-text profile summary and `PydanticOutputParser` with strict nested **Pydantic** models (`SkillGap`, `RecommendedRole`, `RoadmapStep`, `InterviewQuestion`, and `CareerAnalysisReport`) for structured analysis.

4. **Robust Validation & Error Handling**
   * Validates required fields, graduation year, email format, and academic score bounds before invoking the LLM.
   * Includes automatic parser retry handling and safe, user-friendly error messages without exposing API keys.

## 🏗️ System Architecture

```text
Student Input (Streamlit Form)
        │
        ▼
Input Validation & Cleaning (utils/validators.py)
        │
        ▼
Backend Orchestrator (services/career_analyzer.py)
        │
        ▼
5 Modular Prompt Templates (prompts/prompt_templates.py)
        │
        ▼
Groq Chat Model - openai/gpt-oss-120b (models/llm_config.py)
        │
        ▼
Output Parsers & Pydantic Validation (parsers/output_schemas.py)
        │
        ▼
Streamlit Multi-Screen Dashboard (app.py)
```

## 🛠️ Technology Stack

| Component | Technology | Purpose |
| ----- | ----- | ----- |
| Language | Python | Core application development |
| GenAI Framework | LangChain (`langchain`, `langchain-groq`) | Prompt templates, LLM integration, and output parsing |
| Chat Model | Groq (`openai/gpt-oss-120b`) | Fast LLM reasoning for career analysis |
| Data Validation | Pydantic | Strict nested schemas and score/type constraints |
| Frontend UI | Streamlit | Interactive 5-screen web interface |
| Secrets Management | `python-dotenv` & Streamlit Secrets | Secure API key handling |

## 📂 Project Folder Structure

```text
student-career-analyzer/
├── app.py                        # 5-screen Streamlit frontend
├── config/
│   ├── __init__.py
│   └── settings.py               # Environment & Streamlit Secrets loader + constants
├── models/
│   ├── __init__.py
│   └── llm_config.py             # Groq Chat Model configuration
├── prompts/
│   ├── __init__.py
│   └── prompt_templates.py       # 5 reusable LangChain ChatPromptTemplates
├── parsers/
│   ├── __init__.py
│   └── output_schemas.py         # Nested Pydantic schemas & final report model
├── services/
│   ├── __init__.py
│   └── career_analyzer.py        # End-to-end LangChain analysis pipeline
├── utils/
│   ├── __init__.py
│   └── validators.py             # Form input validation & data formatting
├── .env.example                  # Safe environment variable template
├── .gitignore                    # Excludes .env, venv/, and cache files
├── requirements.txt              # Project dependencies
└── README.md                     # Project documentation
```

## ⚙️ Local Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/vishnusiddarthboppu/student-career-analyzer.git
cd student-career-analyzer
```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory (using `.env.example` as a reference) and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL_NAME=openai/gpt-oss-120b
```

*(Never commit your `.env` file to GitHub.)*

### 5. Run the Application

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## ☁️ Deployment (Streamlit Community Cloud)

1. Push the repository to GitHub (confirming `.env` and `venv/` are ignored).
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your GitHub repository.
3. Set the main file path to `app.py`.
4. Open **Advanced settings → Secrets** and add:

   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   GROQ_MODEL_NAME = "openai/gpt-oss-120b"
   ```

5. Click **Deploy**.

## 🧪 Testing Coverage

The application is designed and tested across five core scenarios:

* **Beginner Profile:** Basic Python, no projects/internships → recommends foundational skills and starter projects.
* **Intermediate Profile:** Python, SQL, and 2 projects → highlights strengths and intermediate gaps.
* **Advanced Profile:** Multiple projects + internship → recommends advanced architecture and portfolio polish.
* **Incomplete Profile:** Missing projects or skills → explicitly flags missing evidence under *Limitations* without hallucinating qualifications.
* **Invalid Inputs:** Negative scores, out-of-range CGPA/Percentage, or empty required fields → blocked cleanly with form validation errors.

## ⚠️ Ethical Disclaimer

The Placement Readiness Score and career recommendations generated by this application are **advisory educational self-assessments**. They do not guarantee job placement and should not be used as the sole basis for hiring or recruitment decisions.