import json
import datetime
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os

FILE_NAME = "tasks.json"
FAISS_INDEX_FILE = "tasks.index"
EMBED_MODEL = SentenceTransformer('all-MiniLM-L6-v2')

def get_today_date():
    return str(datetime.date.today())

def load_tasks():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}
    today = get_today_date()
    if today not in data:
        data[today] = []
    return data[today]

def save_tasks(tasks):
    today = get_today_date()
    data = {}
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}
    data[today] = tasks
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    build_faiss_index(tasks)

def get_embedding(task):
    text = f"{task.get('name','')} {task.get('description','')} {' '.join(task.get('tags',[]))}"
    return EMBED_MODEL.encode(text).astype('float32')

def build_faiss_index(tasks):
    if not tasks:
        return
    dim = EMBED_MODEL.get_sentence_embedding_dimension()
    embeddings = np.array([get_embedding(t) for t in tasks], dtype='float32')
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    faiss.write_index(index, FAISS_INDEX_FILE)

def search_tasks(tasks, query, top_k=5):
    if not query.strip() or not os.path.exists(FAISS_INDEX_FILE):
        return tasks
    q_vec = EMBED_MODEL.encode(query).astype('float32')
    index = faiss.read_index(FAISS_INDEX_FILE)
    distances, indices = index.search(np.array([q_vec]), top_k)
    result = []
    for idx in indices[0]:
        if idx < len(tasks):
            result.append(tasks[idx])
    return result
