def build_candidate_text(candidate):

    profile = candidate["profile"]

    headline = profile.get("headline", "")
    summary = profile.get("summary", "")
    current_title = profile.get("current_title", "")

    skills = ", ".join(
        skill["name"]
        for skill in candidate.get("skills", [])
    )

    experience = " ".join(
        job.get("description", "")
        for job in candidate.get("career_history", [])
    )

    education = " ".join(
        edu.get("field_of_study", "")
        for edu in candidate.get("education", [])
    )

    text = f"""
    {headline}
    {current_title}
    {summary}

    Skills:
    {skills}

    Experience:
    {experience}

    Education:
    {education}
    """

    return text