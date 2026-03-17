# model.py

from langchain.chat_models import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from config import MODELS

# -----------------------------
# Structured JSON response
# -----------------------------
class AIResponse(BaseModel):
    summary: str = Field(description="Summary of the user's message")
    sentiment: int = Field(description="Sentiment score 0-100")
    category: str = Field(description="Category of the inquiry (e.g., billing, technical)")
    action: str = Field(description="Recommended action")

json_parser = JsonOutputParser(pydantic_object=AIResponse)

# -----------------------------
# Initialize ChatOpenAI model
# -----------------------------
def initialize_model(model_key):
    cfg = MODELS[model_key]
    return ChatOpenAI(
        model_name=cfg["model_name"],
        temperature=cfg["temperature"],
        max_tokens=cfg["max_tokens"]
    )

# Initialize all models
gpt_4o_mini = initialize_model("gpt-4o-mini")
gpt_4o = initialize_model("gpt-4o")
gpt_4_1 = initialize_model("gpt-4.1")

# -----------------------------
# Prompt templates
# -----------------------------
gpt_4o_mini_template = PromptTemplate(
    template="""System: {system_prompt}
{format_prompt}
User: {user_prompt}
Assistant:""",
    input_variables=["system_prompt", "format_prompt", "user_prompt"]
)

gpt_4o_template = PromptTemplate(
    template="""[SYSTEM] {system_prompt}
{format_prompt}
[USER] {user_prompt}
[AI]""",
    input_variables=["system_prompt", "format_prompt", "user_prompt"]
)

gpt_4_1_template = PromptTemplate(
    template="""<s>[INST]{system_prompt}
{format_prompt}
{user_prompt}[/INST]""",
    input_variables=["system_prompt", "format_prompt", "user_prompt"]
)

# -----------------------------
# General function to get AI response
# -----------------------------
def get_ai_response(model, template, system_prompt, user_prompt):
    chain = template | model | json_parser
    return chain.invoke({
        "system_prompt": system_prompt,
        "user_prompt": user_prompt,
        "format_prompt": json_parser.get_format_instructions()
    })

# -----------------------------
# Model-specific functions
# -----------------------------
def gpt_4o_mini_response(system_prompt, user_prompt):
    return get_ai_response(gpt_4o_mini, gpt_4o_mini_template, system_prompt, user_prompt)

def gpt_4o_response(system_prompt, user_prompt):
    return get_ai_response(gpt_4o, gpt_4o_template, system_prompt, user_prompt)

def gpt_4_1_response(system_prompt, user_prompt):
    return get_ai_response(gpt_4_1, gpt_4_1_template, system_prompt, user_prompt)