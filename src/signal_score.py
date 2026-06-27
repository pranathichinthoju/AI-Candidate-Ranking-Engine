def signal_score(candidate):

    signals = candidate["redrob_signals"]

    score = 0

    if signals["open_to_work_flag"]:
        score += 0.4

    score += (
        signals["recruiter_response_rate"] * 0.4
    )

    score += (
        signals["profile_completeness_score"] / 100
    ) * 0.2

    return score