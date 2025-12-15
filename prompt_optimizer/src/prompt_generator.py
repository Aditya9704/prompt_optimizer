def generate_prompt_variations(base_prompt):
    variations = [
        base_prompt,
        f"Explain {base_prompt} in simple terms.",
        f"Explain {base_prompt} with an example.",
        f"Explain {base_prompt} for a beginner.",
        f"Explain {base_prompt} using an analogy."
    ]
    return variations
