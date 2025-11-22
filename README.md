# AI Smart Task Manager – Pro Version

AI Smart Task Manager is a comprehensive task management system with AI-powered analysis, semantic search, and visualization features. It helps you organize daily tasks, prioritize effectively, and get actionable insights.

---

## Features

* Add, edit, and delete tasks.
* Assign priority, tags, status, and due dates.
* AI analysis to categorize tasks into urgent, normal, and optional.
* Suggested daily plan with estimated time and difficulty.
* Semantic similarity search for related tasks using FAISS.
* Export tasks to JSON, Excel, or PDF.
* Visualize task priority, status distribution, tags, and completion trends.
* Daily and weekly task tracker for performance insights.

---

## Configuration

### Groq API Key

Edit `chains.py` and set your API key:

```python
model = ChatGroq(
    groq_api_key="YOUR_API_KEY",
    model_name="llama-3.3-70b-versatile",
    temperature=0
)
```

---

### FAISS and Embeddings

* Uses `all-MiniLM-L6-v2` SentenceTransformer for embeddings.
* Builds a FAISS index automatically whenever tasks are saved.
* Supports semantic similarity search for identifying similar tasks.

---

### How AI Analysis Works

1. Load tasks from `tasks.json`.
2. Add similar task suggestions using FAISS.
3. Pass tasks to the Groq LLM with a structured JSON prompt.
4. Clean and parse the model output.
5. Return validated JSON using Pydantic.

**Output structure:**

```json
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
```

---

## Dataset and Storage

* Tasks are stored in `tasks.json`.
* FAISS vector index is stored in `tasks.index`.
* Every day has its own section inside the JSON file.

---

## Customization

You can modify the following:

* Task icons
* Priority scoring system
* Sorting rules
* Embedding model
* LLM model
* Prompt instructions for AI analysis

---

## Requirements

Include in `requirements.txt`:

```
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
```

---

## Usage

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Set your Groq API key in `chains.py`.
3. Run the Streamlit app:

```bash
streamlit run app.py
```

4. Open the app in your browser to manage tasks, run AI analysis, and visualize insights.

---

## Future Enhancements

* User authentication and multi-user support.
* Multi-day and recurring task planning.
* Google Calendar and Outlook integration.
* Voice-based task input.
* Advanced AI scheduling agent for optimal task allocation.
