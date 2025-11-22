# AI Task Manager

AI Task Manager is a smart productivity system built with **Streamlit**, **FAISS**, **Sentence Transformers**, and **Groq LLMs (LLaMA-3.3-70B)**.  
It allows users to manage tasks, track progress, visualize insights, and generate AI-powered analysis of their daily tasks.

The application supports task creation, Kanban workflow, calendar view, advanced filtering, semantic search, embedded vector similarity, and generative task analysis.

## Features

### 1. Task Management
- Add tasks with name, description, tags, priority, status, due date, and estimated time  
- Automatic daily storage in JSON  
- Semantic search using FAISS and MiniLM embeddings  
- Auto-tag icons  
- Intelligent sorting and filtering  

### 2. Kanban Board
- Move tasks across: To Do, In Progress, Done  
- Delete and update status  

### 3. Calendar View
- Shows all tasks with due dates  
- Sortable and filterable task table  

### 4. AI Analysis
- Groups tasks into: urgent, normal, optional  
- Suggests estimated time and difficulty  
- Generates a day plan (morning, afternoon, evening)  
- Produces a summary and personalized tips  
- Detects similar tasks using embeddings  
- Outputs structured JSON  

### 5. Tracker and Insights
- Task analytics for any date range  
- Status distribution  
- Tag distribution  
- Completed tasks over time  
- Automated feedback  

## Project Structure
project/
│
├── app.py # Main Streamlit UI
├── chains.py # AI analysis logic (Groq + LLaMA prompt)
├── storage.py # FAISS search, embeddings, data loading/saving
├── tasks.json # Saved tasks per day
├── tasks.index # FAISS vector index
└── README.md # Documentation

## Configuration
Groq API Key

Edit chains.py:

model = ChatGroq(
    groq_api_key="YOUR_API_KEY",
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

FAISS and Embeddings

Uses all-MiniLM-L6-v2 SentenceTransformer

Builds a FAISS index automatically whenever tasks are saved

Supports semantic similarity search

How AI Analysis Works

Loads tasks

Adds similar task suggestions using FAISS

Passes tasks to Groq LLM with a structured JSON prompt

Cleans and parses model output

Returns validated JSON using Pydantic

The output contains:

{
  "urgent": [],
  "normal": [],
  "optional": [],
  "estimated_time": "",
  "difficulty": "",
  "suggested_priority": "",
  "tips": [],
  "day_plan": {
      "morning": "",
      "afternoon": "",
      "evening": ""
  },
  "summary": "",
  "similar_tasks": []
}

Dataset and Storage

Tasks are stored in tasks.json

FAISS vector index is stored in tasks.index

Every day has its own section inside the JSON file

Customization

You can modify:

Icons

Priority scoring

Sorting rules

Embedding model

LLM model

Prompt instructions

Requirements

Include in requirements.txt:

streamlit
sentence-transformers
faiss-cpu
numpy
pandas
matplotlib
seaborn
langchain
langchain-groq
groq
pydantic

Future Enhancements

User authentication

Multi-day task planning

Google Calendar integration

Voice task input

Advanced AI scheduling agent
## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-task-manager.git
cd ai-task-manager

2. Create a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

3. Install dependencies
pip install -r requirements.txt

If you do not have a requirements.txt, use:
pip install streamlit sentence-transformers faiss-cpu langchain langchain-groq groq numpy pandas matplotlib seaborn pydantic

###Running the App
streamlit run app.py
The app will open at:
http://localhost:8501

2. Create a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
3. Install dependencies
pip install -r requirements.txt
you do not have a requirements.txt, use:

Running the App
streamlit run app.py


The app will open at:
http://localhost:8501
pip install streamlit sentence-transformers faiss-cpu langchain langchain-groq groq numpy pandas matplotlib seaborn pydantic
