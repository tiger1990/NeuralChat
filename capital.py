from openai import OpenAI

# Initialize client (API key should be set in environment)
client = OpenAI()

# -----------------------------
# Parameters (converted)
# -----------------------------
params = {
    "max_tokens": 100,
    "temperature": 0.0  # equivalent to greedy
}

# -----------------------------
# Model (LLaMA → OpenAI)
# -----------------------------
model = "gpt-4o-mini"

# -----------------------------
# Prompts (clean format)
# -----------------------------
system_prompt = "You are an expert assistant who provides concise and accurate answers."
user_prompt = "What is the capital of Canada?"

# -----------------------------
# API Call
# -----------------------------
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ],
    max_tokens=params["max_tokens"],
    temperature=params["temperature"]
)

# -----------------------------
# Output
# -----------------------------
print(response.choices[0].message.content)