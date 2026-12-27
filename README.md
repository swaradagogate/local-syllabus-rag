# Local syllabus Q&A assistant (on-device RAG)

Answers questions about a public document and shows the pages it used.
Runs on a laptop with no cloud model and no paid API.

## What it does
1. Reads a PDF and splits each page into chunks (800 characters, 100 overlap).
2. Creates embeddings with nomic-embed-text and stores them in ChromaDB.
3. Finds the 4 closest chunks and gives them to llama3.2:3b.
4. Prints the answer and the page numbers used.

## Document
Cochin University M.Sc. Computer Science (Data Science) syllabus, 2026, 129 pages.

## Setup (about 10 minutes, depending on download speed)
1. Install Python 3.11 or newer and Ollama (ollama.com).
2. Open PowerShell in this folder and run:

```
ollama pull llama3.2:3b
ollama pull nomic-embed-text
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pypdf chromadb ollama
```

3. Put the PDF in this folder and set PDF_FILE in rag.py to its name.

## Run
```
python rag.py        # ask questions
python run_eval.py   # run the 25 test questions in questions.csv
```

## Results (25 questions)
| Metric | Chunk 800 | Chunk 400 |
|---|---|---|
| Overall accuracy | 68% | 52% |
| Easy accuracy | 60% | 60% |
| Hard accuracy | 60% | 20% |
| Not-in-document accuracy | 100% | 100% |
| Made-up rate | 20% | 12% |
| Average time (s) | 18.6 | 13.0 |

Chunk 800 is kept: 400 was faster but less accurate.

## Known limits
- Tables are often retrieved or read wrongly.
- Content from different courses can get mixed.
- Answers can vary between runs.
