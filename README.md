# Local syllabus Q&A assistant (on-device RAG)

Answers questions about a public document and shows the page it used.
Runs fully on a laptop: no cloud model, no paid API.

## What it does
1. Reads a PDF and splits each page into chunks (CHUNK_SIZE characters, 100 overlap).
2. Turns chunks into embeddings with nomic-embed-text and stores them in ChromaDB.
3. For a question, finds the 4 closest chunks and gives them to llama3.2:3b.
4. Prints the answer and the page numbers used.

## Document
Cochin University M.Sc. Computer Science with Specialisation in Data Science, syllabus 2026 [add the source URL] (129 pages).

## Setup (about 10 minutes)
1. Install Python 3.11 or newer and Ollama (ollama.com).
2. ollama pull llama3.2:3b
3. ollama pull nomic-embed-text
4. python -m venv .venv
5. .venv\Scripts\Activate.ps1
6. pip install pypdf chromadb ollama
7. Put the PDF in this folder and set PDF_FILE in rag.py to its name.

## Run
python rag.py          (ask questions interactively)
python run_eval.py     (runs the 25 test questions in questions.csv)

## Results
[paste your before/after table: accuracy, average time, made-up rate]

## Known limits
Table pages are retrieved poorly. See the worst failures in the evaluation sheet.
