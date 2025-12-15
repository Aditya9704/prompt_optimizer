from prompt_generator import generate_prompt_variations
from llm_interface import generate_response
from response_evaluator import evaluate_response
from prompt_ranker import rank_prompts
from memory_store import save_prompt

def main():
    base_topic = "overfitting in machine learning"

    prompts = generate_prompt_variations(base_topic)
    prompt_scores = {}

    for prompt in prompts:
        response = generate_response(prompt)
        score = evaluate_response(prompt, response)

        prompt_scores[prompt] = score
        save_prompt(prompt, score)

        print("\nPROMPT:", prompt)
        print("SCORE:", score)

    ranked = rank_prompts(prompt_scores)

    print("\n🏆 BEST PROMPT:")
    print(ranked[0][0])
    print("SCORE:", ranked[0][1])

if __name__ == "__main__":
    main()
