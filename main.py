from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


class SubmitData(BaseModel):
    user_id: int
    topic: str
    time_spent: int
    quiz_score: int
    preference: str
    feedback: str
    rating: int

@app.post("/submit")
async def submit_learning_data(data: SubmitData):
    print("✅ Received learning data:")
    print(data.model_dump_json(indent=2))

    # Optionally save to file:
    with open("learning_data_log.txt", "a") as f:
        f.write(data.model_dump_json() + "\n")
    return {"Message": "Form submitted successfully"}


class FeedbackInput(BaseModel):
    feedback: str


@app.post("/feedback")
async def analyze_feedback(feedback: FeedbackInput):
    fb = feedback.feedback.lower().strip()
    if not fb:
        return {"Feedback": {"label": "NEUTRAL", "score": 0.0}}

    if any(word in fb for word in ["good", "great", "excellent", "helpful", "awesome"]):
        return {"Feedback": {"label": "POSITIVE", "score": 0.95}}
    elif any(word in fb for word in ["bad", "boring", "confusing", "useless"]):
        return {"Feedback": {"label": "NEGATIVE", "score": 0.90}}
    else:
        return {"Feedback": {"label": "NEUTRAL", "score": 0.50}}


@app.get("/get_recommend/{user_id}")
async def get_recommendations(user_id: int):
    
    default_recommendations = ["Algebra", "Trigonometry", "Limits"]
    user_recommend = {
        1: ["Algebra", "Trigonometry"],
        2: ["Probability", "Statistics"],
        3: ["Calculus", "Functions"]
    }
    return {
        "recommend": user_recommend.get(user_id, default_recommendations)
    }
