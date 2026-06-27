def calculate_score(candidate):
    """
    Calculate candidate ranking score based on:
    - Skills
    - Experience
    - Redrob signals
    """

    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})

    years = profile.get("years_of_experience", 0)

    # Candidate skills
    skills = [
        skill.get("name", "").lower()
        for skill in candidate.get("skills", [])
    ]

    # Required skills
    required_skills = [
        "nlp",
        "fine-tuning llms",
        "faiss",
        "milvus",
        "lora"
    ]

    matched = sum(
        1 for skill in required_skills if skill in skills
    )

    skill_score = matched / len(required_skills)

    # Experience score
    if 5 <= years <= 9:
        experience_score = 1.0
    elif years >= 3:
        experience_score = 0.8
    else:
        experience_score = 0.5

    # Redrob signal score
    signal_score = 0

    if signals.get("open_to_work_flag", False):
        signal_score += 0.5

    signal_score += signals.get("recruiter_response_rate", 0)

    # Normalize signal score
    signal_score = min(signal_score, 1.0)

    # Final weighted score
    final_score = (
        0.5 * skill_score +
        0.3 * experience_score +
        0.2 * signal_score
    )

    return {
        "final_score": round(final_score, 4),
        "skill_score": round(skill_score, 4),
        "experience_score": round(experience_score, 4),
        "signal_score": round(signal_score, 4)
    }