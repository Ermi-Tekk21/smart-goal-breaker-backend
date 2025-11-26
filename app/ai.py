import google.generativeai as genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-1.5-flash"

SYSTEM_PROMPT = """
You are an AI that breaks down vague goals into 5 actionable steps.
You MUST return valid JSON in this exact format:

{
  "goal": "string",
  "steps": [
    { "step": "string", "complexity": number (1-10) },
    ...
  ]
}

Rules:
- Always produce exactly 5 steps.
- Complexity must be an integer between 1 and 10.
- Steps must be actionable and clear.
- Do not include commentary, only JSON.
"""

def generate_goal_breakdown(goal: str):
    model = genai.GenerativeModel(
        model_name=MODEL_NAME,
        system_instruction=SYSTEM_PROMPT
    )

    response = model.generate_content(f"Goal: {goal}")

    # Parse JSON safely
    try:
        data = json.loads(response.text)
        return data
    except json.JSONDecodeError:
        print("AI returned non-JSON response:", response.text)
        raise ValueError("Invalid JSON from AI")
