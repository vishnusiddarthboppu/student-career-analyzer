def validate_profile(profile):
    """Check student inputs and return a list of error messages (empty if valid)."""
    errors = []

    # 1. Check required text fields
    if not profile.get("student_name", "").strip():
        errors.append("Student Name is required.")

    if not profile.get("qualification", "").strip():
        errors.append("Qualification is required.")

    if not profile.get("branch", "").strip():
        errors.append("Branch is required.")

    if not profile.get("target_role", "").strip():
        errors.append("Target Job Role is required.")

    # 2. Check optional email format (only if the user typed one)
    email = profile.get("email", "").strip()
    if email and ("@" not in email or "." not in email):
        errors.append("Please enter a valid email address.")

    # 3. Check graduation year range
    year = profile.get("graduation_year")
    if year is None or year < 2000 or year > 2035:
        errors.append("Graduation Year must be between 2000 and 2035.")

    # 4. Check academic score based on the chosen scale
    score = profile.get("academic_score_value")
    scale = profile.get("academic_scale", "CGPA (out of 10)")

    if score is None or score < 0:
        errors.append("Academic Score cannot be negative.")
    elif scale == "Percentage (%)" and score > 100:
        errors.append("Percentage must be between 0 and 100.")
    elif scale == "CGPA (out of 10)" and score > 10:
        errors.append("CGPA must be between 0 and 10.")
    elif scale == "GPA (out of 4)" and score > 4:
        errors.append("GPA must be between 0 and 4.")

    return errors


def format_profile_for_llm(profile):
    """Clean profile fields and fill empty optional fields with 'Not provided'."""

    def clean_list(items):
        if isinstance(items, list):
            cleaned = [item.strip() for item in items if item.strip()]
            return ", ".join(cleaned) if cleaned else "Not provided"
        text = str(items).strip()
        return text if text else "Not provided"

    def clean_text(text):
        text = str(text or "").strip()
        return text if text else "Not provided"

    score_value = profile.get("academic_score_value")
    scale = profile.get("academic_scale", "CGPA (out of 10)")
    academic_score = f"{score_value} ({scale})" if score_value is not None else "Not provided"

    return {
        "student_name": clean_text(profile.get("student_name")),
        "qualification": clean_text(profile.get("qualification")),
        "branch": clean_text(profile.get("branch")),
        "graduation_year": str(profile.get("graduation_year", "Not provided")),
        "academic_score": academic_score,
        "programming_skills": clean_list(profile.get("programming_skills", [])),
        "technical_skills": clean_list(profile.get("technical_skills", [])),
        "projects": clean_text(profile.get("projects")),
        "internships": clean_text(profile.get("internships")),
        "certifications": clean_text(profile.get("certifications")),
        "career_interest": clean_text(profile.get("career_interest")),
        "target_role": clean_text(profile.get("target_role")),
    }