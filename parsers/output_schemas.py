from typing import Literal
from pydantic import BaseModel, Field


# ==========================================
# 1. Small Item Models (used inside lists)
# ==========================================

class SkillGap(BaseModel):
    skill: str = Field(description="Name of the missing or weak skill")
    current_evidence: str = Field(description="What the student profile currently shows (e.g., Basic projects, Not mentioned)")
    importance: Literal["High", "Medium", "Low"] = Field(description="Importance for the target job role")
    recommendation: str = Field(description="Actionable advice to close this skill gap")


class RecommendedRole(BaseModel):
    job_title: str = Field(description="Recommended job role title")
    reason: str = Field(description="Why this role fits the student's profile")
    existing_skills: list[str] = Field(min_length=1, description="Relevant skills the student already has")
    missing_skills: list[str] = Field(description="Skills the student still needs for this role")
    preparation: str = Field(description="Suggested preparation steps")


class RoadmapStep(BaseModel):
    week: str = Field(description="Suggested duration or week (e.g., Week 1, Weeks 2-3)")
    skill: str = Field(description="Skill or topic to learn")
    why_important: str = Field(description="Why this skill matters for the target role")
    activity: str = Field(description="Hands-on learning activity or project")
    expected_outcome: str = Field(description="What the student will achieve")
    priority: Literal["High", "Medium", "Low"] = Field(description="Priority level")


class InterviewQuestion(BaseModel):
    category: Literal["Technical", "Coding", "Project", "HR"] = Field(description="Type of interview question")
    question: str = Field(description="The interview question or coding exercise")
    topic: str = Field(description="Related skill or revision topic")


# ==========================================
# 2. Task Output Models (one per AI task)
# ==========================================

class SkillAnalysisOutput(BaseModel):
    strengths: list[str] = Field(min_length=1, description="Student strengths backed by profile evidence")
    skill_gaps: list[SkillGap] = Field(min_length=1, description="Missing or weak skills for the target role")
    readiness_score: float = Field(ge=0, le=100, description="Placement readiness score from 0 to 100")
    score_explanation: str = Field(description="Clear explanation of how the score was determined")
    limitations: list[str] = Field(description="Missing evidence or unassessed areas in the student profile")


class CareerRecommendationOutput(BaseModel):
    recommended_roles: list[RecommendedRole] = Field(min_length=1, description="List of suitable job roles")


class RoadmapOutput(BaseModel):
    learning_roadmap: list[RoadmapStep] = Field(min_length=1, description="Step-by-step personalized learning plan")


class InterviewPrepOutput(BaseModel):
    interview_questions: list[InterviewQuestion] = Field(min_length=1, description="Role-specific interview questions")


# ==========================================
# 3. Final Combined Career Analysis Report
# ==========================================

class CareerAnalysisReport(BaseModel):
    student_summary: str
    target_role: str
    strengths: list[str]
    skill_gaps: list[SkillGap]
    recommended_roles: list[RecommendedRole]
    readiness_score: float = Field(ge=0, le=100)
    score_explanation: str
    learning_roadmap: list[RoadmapStep]
    interview_questions: list[InterviewQuestion]
    limitations: list[str]

