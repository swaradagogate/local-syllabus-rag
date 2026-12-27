import csv, time
from rag import build_index, ask, CHUNK_SIZE

build_index()
rows = list(csv.DictReader(open("questions.csv", encoding="utf-8-sig")))
out = []
for r in rows:
    t = time.time()
    answer, pages = ask(r["Question"])
    out.append({"id": r["ID"], "level": r["Level"], "question": r["Question"],
                "answer": answer, "pages": pages,
                "seconds": round(time.time() - t, 1), "correct": "", "made_up": ""})
    print(r["ID"], "done in", round(time.time() - t, 1), "s")

with open(f"results_chunk{CHUNK_SIZE}.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)
print("Saved")