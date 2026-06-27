def experience_score(candidate):

    years = candidate["profile"].get(
        "years_of_experience",
        0
    )

    if 5 <= years <= 9:
        return 1.0

    if 3 <= years < 5:
        return 0.7

    if years > 9:
        return 0.8

    return 0.4