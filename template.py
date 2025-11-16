import os

# Define the folder structure
folders = [
    "ai_research_team",
    "ai_research_team/agents",
    "ai_research_team/memory",
    "ai_research_team/utils",
    "ai_research_team/venv"
]

# Define the files to create (empty files)
files = [
    "ai_research_team/.env",
    "ai_research_team/.dockerignore",
    "ai_research_team/Dockerfile",
    "ai_research_team/requirements.txt",
    "ai_research_team/main.py",
    "ai_research_team/README.md",
    "ai_research_team/agents/reader_agent.py",
    "ai_research_team/agents/analyst_agent.py",
    "ai_research_team/agents/presenter_agent.py",
    "ai_research_team/memory/faiss_memory.py",
    "ai_research_team/utils/pdf_loader.py",
    "ai_research_team/utils/gemini_client.py",
    "ai_research_team/template.py"  # include the template script itself
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create empty files
for file in files:
    with open(file, "w", encoding="utf-8") as f:
        pass

print("✅ Project structure created successfully!")
