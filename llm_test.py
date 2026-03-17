from config import MODELS
from openai import OpenAI

client = OpenAI()

# -----------------------------
# Single function to call model
# -----------------------------
def get_openai_response(model_key, system_prompt, user_prompt):
    cfg = MODELS[model_key]
    response = client.chat.completions.create(
        model=cfg["model_name"],
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        max_tokens=cfg["max_tokens"],
        temperature=cfg["temperature"]
    )
    
    return response.choices[0].message.content

# -----------------------------
# Call all models
# -----------------------------
def call_all_models(system_prompt, user_prompt):
      for model_key in MODELS:
        result = get_openai_response(model_key, system_prompt, user_prompt)
        print(f"\n{model_key} Response:\n", result)


# -----------------------------
# Example call
# -----------------------------
call_all_models(
    "You are a helpful assistant who provides concise and accurate answers",
    "What is the capital of Canada? Tell me a cool fact about it as well"
)