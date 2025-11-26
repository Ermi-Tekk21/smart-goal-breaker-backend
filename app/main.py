from fastapi import FastAPI
from .schemas import GoalRequest, GoalResponse
from .ai import generate_goal_breakdown
from .database import engine, Base
from .models import Goal, Step
from sqlalchemy.orm import Session

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/generate", response_model=GoalResponse)
def generate_goal(data: GoalRequest):
    result = generate_goal_breakdown(data.goal)

    # Save to DB
    db = Session(bind=engine)

    goal_entry = Goal(title=result["goal"])
    db.add(goal_entry)
    db.commit()
    db.refresh(goal_entry)

    for step in result["steps"]:
        s = Step(
            goal_id=goal_entry.id,
            description=step["step"],
            complexity=step["complexity"]
        )
        db.add(s)

    db.commit()

    # Return final structured JSON
    return {
        "goal": goal_entry.title,
        "steps": result["steps"]
    }
