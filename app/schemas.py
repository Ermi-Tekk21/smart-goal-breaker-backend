from pydantic import BaseModel
from typing import List

# Input schema (Frontend → API)
class GoalRequest(BaseModel):
    goal: str


# Step (Output)
class StepResponse(BaseModel):
    step: str
    complexity: int


# Output schema (API → Frontend)
class GoalResponse(BaseModel):
    goal: str
    steps: List[StepResponse]

    class Config:
        from_attributes = True
