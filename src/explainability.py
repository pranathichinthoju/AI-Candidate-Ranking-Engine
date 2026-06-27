def generate_reason(candidate, scores):

    reasons = []

    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})

    # Experience
    years = profile.get("years_of_experience", 0)

    if 5 <= years <= 9:
        reasons.append(
            f"{years} years of experience matches JD requirement"
        )
    elif years > 9:
        reasons.append(
            f"{years} years of senior experience"
        )

    # Skills
    skills = [
        skill.get("name", "")
        for skill in candidate.get("skills", [])
    ]

    important_skills = [
        "Python",
        "NLP",
        "Fine-tuning LLMs",
        "Milvus",
        "FAISS",
        "LoRA"
    ]

    matched_skills = []

    for skill in important_skills:
        if skill in skills:
            matched_skills.append(skill)

    if matched_skills:
        reasons.append(
            "Relevant skills: " +
            ", ".join(matched_skills)
        )

    # Open to work
    if signals.get("open_to_work_flag", False):
        reasons.append(
            "Candidate is open to work"
        )

    # Recruiter response rate
    if signals.get("recruiter_response_rate", 0) > 0.30:
        reasons.append(
            "Good recruiter response rate"
        )

    # GitHub activity
    if signals.get("github_activity_score", 0) > 50:
        reasons.append(
            "Strong GitHub activity"
        )

    return {
        "candidate_id": candidate.get("candidate_id"),
        "final_score": round(
            scores.get("final_score", 0),
            4
        ),
        "reasons": reasons
    }