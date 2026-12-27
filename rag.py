import time
import chromadb
import ollama
from pypdf import PdfReader

PDF_FILE = "Cochin_University_MSc_DS_Syllabus_2026.pdf" 
CHUNK_SIZE = 800            
OVERLAP = 100
TOP_K = 4
LLM = "llama3.2:3b"
EMBED = "nomic-embed-text"

def load_pages():
    reader = PdfReader(PDF_FILE)
    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text and text.strip():
            pages.append({"page": i + 1, "text": text})
    return pages

def make_chunks(pages):
    chunks = []
    for p in pages:
        start = 0
        while start < len(p["text"]):
            chunks.append({"page": p["page"], "text": p["text"][start:start + CHUNK_SIZE]})
            start += CHUNK_SIZE - OVERLAP
    return chunks

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(f"syllabus_{CHUNK_SIZE}")

def build_index():
    if collection.count() > 0:
        return
    chunks = make_chunks(load_pages())
    print("Chunks:", len(chunks))
    for i in range(0, len(chunks), 32):
        batch = chunks[i:i + 32]
        emb = ollama.embed(model=EMBED, input=[c["text"] for c in batch])["embeddings"]
        collection.add(
            ids=[str(i + j) for j in range(len(batch))],
            documents=[c["text"] for c in batch],
            embeddings=emb,
            metadatas=[{"page": c["page"]} for c in batch],
        )
    print("Index built")

def ask(question):
    q_emb = ollama.embed(model=EMBED, input=[question])["embeddings"][0]
    res = collection.query(query_embeddings=[q_emb], n_results=TOP_K)
    docs, metas = res["documents"][0], res["metadatas"][0]
    pages = sorted({m["page"] for m in metas})
    context = "\n\n".join(f"[Page {m['page']}]\n{d}" for d, m in zip(docs, metas))
    prompt = (
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, reply exactly: Not found in the document.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    )
    reply = ollama.chat(model=LLM, messages=[{"role": "user", "content": prompt}])
    return reply["message"]["content"], pages

if __name__ == "__main__":
    build_index()
    while True:
        q = input("\nQuestion (or quit): ")
        if q.lower() == "quit":
            break
        t = time.time()
        answer, pages = ask(q)
        print(answer)
        print("Pages used:", pages)
        print(f"Time: {time.time() - t:.1f}s")