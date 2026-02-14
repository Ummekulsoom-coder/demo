def calculate_score(original_text, mistakes):
    """
    Placeholder scoring:
    - 100 if no mistakes
    - subtract 10 per mistake
    """
    score = 100 - (len(mistakes) * 10)
    if score < 0:
        score = 0
    return score
