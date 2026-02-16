def final_match_score(semantic_score, user_age, candidate_age, user_loc, candidate_loc, user_looking, candidate_looking):
    score = semantic_score

    # Age difference bonus/penalty
    age_diff = abs(user_age - candidate_age)
    if age_diff <= 2:
        score += 10
    elif age_diff <= 5:
        score += 5
    else:
        score -= 5

    # Location bonus
    if user_loc.lower() == candidate_loc.lower():
        score += 10

    # Intent match
    if user_looking.lower() == candidate_looking.lower():
        score += 10
    else:
        score -= 10

    return max(0, min(100, score))
