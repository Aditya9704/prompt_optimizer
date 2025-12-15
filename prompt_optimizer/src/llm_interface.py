from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="gpt2",
    max_new_tokens=80
)

def generate_response(prompt):
    output = generator(prompt)
    return output[0]["generated_text"]
