import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# -----------------------------
# Step 1: Load Environment Variables
# -----------------------------
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# -----------------------------
# Step 2: Simulate Documents in File
# -----------------------------
documents = [
    {
        "title": "kalkidan",
        "content": "kalkidan is IS student "
                   " at AAU learning js and AI skills."
    },
    {
        "title": "PATH",
        "content": "js->python->AI automation"
                   "course and AI style"
    }
]

# -----------------------------
# Step 3: Simple Retriever
# -----------------------------
def retrieve_doc(query):
    for doc in documents:
        if query.lower() in doc["title"].lower():
            return doc["content"]
    return "No document found."

# -----------------------------
# Step 4: Initialize Groq LLM
# -----------------------------
llm = ChatGroq(
    model_name="llama-3.1-8b-instant",
    temperature=0,
    groq_api_key=groq_api_key
)

# -----------------------------
# Step 5: Prompt Engineering Demo
# -----------------------------
query = "kalkidan"
retrieved_content = retrieve_doc(query)

prompt = f"Based on the following information: {retrieved_content}, answer the question: What is kalkidan's background?"

response = llm.invoke(prompt)
print(response.content)