from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser

from models.llm_config import get_llm
from parsers.output_schemas import (
    CareerAnalysisReport,
    CareerRecommendationOutput,
    InterviewPrepOutput,
    RoadmapOutput,
    SkillAnalysisOutput,
)

from prompts.prompt_templates import (
    career_prompt,
    interview_prompt,
    profile_prompt,
    roadmap_prompt,
    skill_prompt,
)
from utils.validators import format_profile_for_llm


def run_text_task(prompt, llm, data):
    """Run a prompt and parse the response as plain text."""
    parser = StrOutputParser()
    messages = prompt.format_messages(**data)
    response = llm.invoke(messages)
    return parser.parse(response.text)


def run_structured_task(prompt, llm, schema, data):
    """Run a prompt and parse the response into a Pydantic model (with 1 retry)."""
    parser = PydanticOutputParser(pydantic_object=schema)
    prompt_data = {**data, "format_instructions": parser.get_format_instructions()}

    for attempt in range(2):
        try:
            messages = prompt.format_messages(**prompt_data)
            response = llm.invoke(messages)
            return parser.parse(response.text)
        except Exception as error:
            if attempt == 1:
                raise RuntimeError(f"Failed to parse {schema.__name__}: {error}") from error


def analyze_student_profile(profile):
    """Run all 5 career analysis tasks and return one complete CareerAnalysisReport."""
    llm = get_llm(temperature=0.3)
    data = format_profile_for_llm(profile)

    # 1. Plain-text profile summary
    student_summary = run_text_task(profile_prompt, llm, data)

    # 2. Technical skill analysis, strengths, gaps, and readiness score
    skill_result = run_structured_task(skill_prompt, llm, SkillAnalysisOutput, data)

    # 3. Suitable job role recommendations
    career_result = run_structured_task(career_prompt, llm, CareerRecommendationOutput, data)

    # 4. Personalized weekly learning roadmap
    roadmap_result = run_structured_task(roadmap_prompt, llm, RoadmapOutput, data)

    # 5. Interview preparation questions
    interview_result = run_structured_task(interview_prompt, llm, InterviewPrepOutput, data)

    # Combine all 5 results into the final Pydantic report
    report = CareerAnalysisReport(
        student_summary=student_summary,
        target_role=data["target_role"],
        strengths=skill_result.strengths,
        skill_gaps=skill_result.skill_gaps,
        recommended_roles=career_result.recommended_roles,
        readiness_score=skill_result.readiness_score,
        score_explanation=skill_result.score_explanation,
        learning_roadmap=roadmap_result.learning_roadmap,
        interview_questions=interview_result.interview_questions,
        limitations=skill_result.limitations,
    )
    return report