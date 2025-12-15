def rank_prompts(prompt_scores):
    """
    prompt_scores: dict {prompt: score}
    returns: list of tuples sorted by score (desc)
    """
    ranked = sorted(
        prompt_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )
    return ranked
