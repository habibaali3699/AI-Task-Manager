
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List, Dict
from storage import load_tasks, search_tasks
import re
import json


model = ChatGroq(
    groq_api_key="your api", 
    model_name="llama-3.3-70b-versatile",
    temperature=0
)


prompt = ChatPromptTemplate.from_messages([
    ("system",
     """
You are an AI Task Manager.

Analyze the user's tasks and return a valid JSON with EXACTLY the following structure:

{{
  "urgent": [],
  "normal": [],
  "optional": [],
  "estimated_time": "",
  "difficulty": "",
  "suggested_priority": "",
  "tips": [],
  "day_plan": {{
      "morning": "",
      "afternoon": "",
      "evening": ""
  }},
  "summary": "",
  "similar_tasks": []
}}

Rules:
- Fill all fields with actual generated content.
- Do not include placeholders.
- Use task names, descriptions, and tags for analysis.
- Suggest priority and estimated time for new tasks.
- Group similar tasks in "similar_tasks".
- Provide a daily plan and summary based on task priorities.
"""),
    ("user", "{tasks}")
])


class DayPlan(BaseModel):
    morning: str
    afternoon: str
    evening: str

class TaskAnalysis(BaseModel):
    urgent: List[str]
    normal: List[str]
    optional: List[str]
    estimated_time: str
    difficulty: str
    suggested_priority: str
    tips: List[str]
    day_plan: DayPlan
    summary: str
    similar_tasks: List[str]


def clean_model_output(output_text: str) -> str:
    """
    Remove ```json or ``` or other extra formatting from model output.
    """
    cleaned = re.sub(r"^```(?:json)?", "", output_text)
    cleaned = re.sub(r"```$", "", cleaned)
    return cleaned.strip()


def analyze_tasks():
    tasks = load_tasks()

    
    for t in tasks:
        query_text = f"{t['name']} {t.get('description','')}"
        similar = search_tasks(tasks, query_text, top_k=5)
        t['similar_tasks'] = [s['name'] for s in similar if s['name'] != t['name']]

    user_input = {"tasks": tasks}

    
    model_output = (prompt | model).invoke(user_input)

    
    if hasattr(model_output, "content"):
        model_output_text = model_output.content
    else:
        model_output_text = str(model_output)

    
    cleaned_output = clean_model_output(model_output_text)

    
    try:
        parsed_json = json.loads(cleaned_output)
    except json.JSONDecodeError:
        raise ValueError(f"Failed to parse JSON:\n{cleaned_output}")

    
    result = TaskAnalysis(**parsed_json)
    return result.dict()



chain = analyze_tasks
