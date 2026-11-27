from pathlib import Path
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.core.config import settings

def chunk_text(text, chunk_size=900, overlap=120):
    clean = re.sub(r"\s+", " ", text).strip()
    chunks, start = [], 0
    while start < len(clean):
        end = min(start + chunk_size, len(clean))
        chunks.append(clean[start:end])
        if end == len(clean):
            break
        start = max(end - overlap, start + 1)
    return chunks

def load_documents():
    base = Path(settings.knowledge_dir)
    base.mkdir(parents=True, exist_ok=True)
    docs = []
    for path in base.glob("*"):
        if path.suffix.lower() not in {".txt", ".md"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for i, chunk in enumerate(chunk_text(content)):
            docs.append({"source": path.name, "chunk": i, "text": chunk})
    return docs

def retrieve(question, top_k=4):
    docs = load_documents()
    if not docs:
        return []
    corpus = [d["text"] for d in docs]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=12000)
    matrix = vectorizer.fit_transform(corpus + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).ravel()
    indices = scores.argsort()[::-1][:top_k]
    return [{**docs[i], "score": float(scores[i])} for i in indices if scores[i] > 0.01]
